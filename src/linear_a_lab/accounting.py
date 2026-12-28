from __future__ import annotations

"""Fraction-aware accounting control for KU-RO and KI-RO.

This module reads the pinned Linear A Explorer source as data, not JavaScript.
It reproduces the exact arithmetic closure search described in the public
emollick/linear-A fraction_accounting.py script, but does not run permutations.
"""
import argparse
from collections import Counter, defaultdict
from fractions import Fraction
import json
from pathlib import Path
import sys
from typing import Any

from .replication import (
    LOSS_MARK, SIGN_RE, is_lexical, normalize_label, object_id, parse_inscriptions_map,
    verify_source, word_flags,
)

DIVIDER = chr(0x10101)
RULES = {"—", "–"}
SUPERSCRIPT = str.maketrans("⁰¹²³⁴⁵⁶⁷⁸⁹", "0123456789")
SUBSCRIPT = str.maketrans("₀₁₂₃₄₅₆₇₈₉", "0123456789")
VULGAR = {
    "½": Fraction(1, 2), "¼": Fraction(1, 4), "¾": Fraction(3, 4),
    "⅓": Fraction(1, 3), "⅔": Fraction(2, 3), "⅕": Fraction(1, 5),
    "⅙": Fraction(1, 6), "⅛": Fraction(1, 8), "⅜": Fraction(3, 8),
    "⅝": Fraction(5, 8), "⅞": Fraction(7, 8),
}


def raw_integer(raw: str) -> int | None:
    """Decode complete positive Aegean integers from the raw sign sequence."""
    if not raw or not all(0x10107 <= ord(char) <= 0x10133 for char in raw):
        return None
    return sum(
        ((ord(char) - 0x10107) % 9 + 1) * 10 ** ((ord(char) - 0x10107) // 9)
        for char in raw
    )


def has_quantity(raw: str, label: str) -> bool:
    return (
        any(0x10107 <= ord(char) <= 0x10133 or 0x10740 <= ord(char) <= 0x1075A
            for char in raw)
        or bool(__import__("re").fullmatch(r"\d+(?:\.\d+)?", label))
        or "⁄" in label
    )


def fraction_value(label: str) -> Fraction | None:
    if label in VULGAR:
        return VULGAR[label]
    text = label.translate(SUPERSCRIPT).translate(SUBSCRIPT).replace("⁄", "/")
    import re
    match = re.fullmatch(r"(\d+)/(\d+)", text)
    if match is None:
        return None
    numerator, denominator = int(match.group(1)), int(match.group(2))
    if not 0 < numerator < denominator:
        return None
    return Fraction(numerator, denominator)


def is_fraction_sign(raw: str) -> bool:
    return bool(raw) and all(0x10740 <= ord(char) <= 0x1075A for char in raw)


def read_quantity(tokens: list[dict]) -> tuple[Fraction, bool] | None:
    total = Fraction(0)
    fractional = False
    for position, token in enumerate(tokens):
        if is_fraction_sign(token["raw"]):
            value = fraction_value(token["label"])
            if value is None:
                return None
            total += value
            fractional = True
        else:
            integer = raw_integer(token["raw"])
            if position or integer is None or integer <= 0 or token["label"] != str(integer):
                return None
            total += integer
    return (total, fractional) if total > 0 else None


def aligned_rows(record: dict) -> list[list[dict]] | None:
    labels, raws = record["transliteratedWords"], record["words"]
    if len(labels) != len(raws) or any(
        (label == "\n") != (raw == "\n") for label, raw in zip(labels, raws)
    ):
        return None
    rows: list[list[dict]] = [[]]
    for index, (label, raw) in enumerate(zip(labels, raws)):
        if label == "\n":
            rows.append([])
        else:
            rows[-1].append({
                "label": normalize_label(label), "raw": raw, "token_index": index
            })
    return rows


def eligible_quantity_row(row: list[dict]) -> dict | None:
    tokens = [token for token in row if token["label"] != DIVIDER]
    if not tokens or any(
        LOSS_MARK in token["raw"] or any(char in token["label"] for char in "[]?")
        or token["label"] in RULES for token in tokens
    ):
        return None
    numeric = [i for i, token in enumerate(tokens) if has_quantity(token["raw"], token["label"])]
    if (not numeric or numeric != list(range(numeric[0], len(tokens)))
            or numeric[0] == 0):
        return None
    head, tail = tokens[:numeric[0]], tokens[numeric[0]:]
    if any(word_flags(token["label"], token["raw"]) for token in head):
        return None
    quantity = read_quantity(tail)
    if quantity is None:
        return None
    words = [token for token in head if is_lexical(token["label"])]
    target = words[0] if len(words) == 1 else None
    if target is not None and any(
        token is not target and len(token["raw"]) != 1 for token in head
    ):
        target = None
    return {
        "form": target["label"] if target is not None else None,
        "quantity": quantity[0],
        "fractional": quantity[1],
        "label_group": " ".join(token["label"] for token in head),
        "token_index": (target or head[0])["token_index"],
        "context": " ".join(token["label"] for token in row),
    }


def quantity_blocks(docs: dict[str, dict], max_terms: int = 12):
    blocks = []
    hidden = []
    eligible = Counter()
    for doc_id, doc in docs.items():
        if str(doc.get("support", "")).lower() != "tablet":
            continue
        rows = aligned_rows(doc)
        if rows is None:
            continue
        run = []
        for row_index, row in enumerate(rows + [[]]):
            entry = eligible_quantity_row(row)
            if entry is not None:
                entry["parsed_row"] = row_index + 1
                run.append(entry)
                eligible["fractional" if entry["fractional"] else "integer"] += 1
                continue
            if len(run) >= 3:
                blocks.append({
                    "document": doc_id, "object": object_id(doc_id),
                    "site": doc.get("site"), "scribe": doc.get("scribe"),
                    "entries": run,
                })
            run = []
    summary = {
        "eligible_rows": sum(eligible.values()),
        "eligible_integer_rows": eligible["integer"],
        "eligible_fractional_rows": eligible["fractional"],
        "blocks_of_at_least_three": len(blocks),
        "objects_with_blocks": len({block["object"] for block in blocks}),
    }
    return blocks, summary, hidden


def score_blocks(blocks: list[dict], max_terms: int = 12):
    objects: dict[str, set] = defaultdict(set)
    matches = []
    for block in blocks:
        entries = block["entries"]
        quantities = [entry["quantity"] for entry in entries]
        for end in range(2, len(quantities)):
            if entries[end]["form"] is None:
                continue
            subtotal = Fraction(0)
            for start in range(end - 1, max(-1, end - max_terms - 1), -1):
                subtotal += quantities[start]
                if end - start >= 2 and subtotal == quantities[end]:
                    form = entries[end]["form"]
                    objects[form].add(block["object"])
                    matches.append({
                        "form": form, "document": block["document"],
                        "object": block["object"], "start_row": entries[start]["parsed_row"],
                        "end_row": entries[end]["parsed_row"],
                        "terms": [format_quantity(x) for x in quantities[start:end]],
                        "total": format_quantity(quantities[end]),
                        "context": entries[end]["context"],
                    })
                if subtotal >= quantities[end]:
                    break
    return {key: len(value) for key, value in objects.items()}, matches


def format_quantity(value: Fraction) -> str:
    whole, part = divmod(value, 1)
    if part == 0:
        return str(int(whole))
    return (str(int(whole)) + "+" if whole else "") + f"{part.numerator}/{part.denominator}"


def audit_kiro_unit_rosters(docs: dict[str, dict]) -> dict[str, Any]:
    """Test KI-RO-headed name lists against a subsequent KU-RO headcount."""
    matches = []
    candidates = []
    for doc_id, doc in docs.items():
        rows = aligned_rows(doc)
        if rows is None:
            continue
        ki_positions = [
            i for i, row in enumerate(rows)
            if any(token["label"] == "KI-RO" for token in row)
        ]
        for ki_index in ki_positions:
            ku_index = next(
                (
                    i for i in range(ki_index + 1, len(rows))
                    if any(token["label"] == "KU-RO" for token in rows[i])
                ),
                None,
            )
            if ku_index is None:
                continue
            entries = []
            for row in rows[ki_index + 1:ku_index]:
                labels = [token["label"] for token in row]
                if len(row) != 2 or raw_integer(row[1]["raw"]) != 1:
                    continue
                if not is_lexical(labels[0]):
                    continue
                entries.append(labels[0])
            ku_row = rows[ku_index]
            ku_position = next(
                (i for i, token in enumerate(ku_row) if token["label"] == "KU-RO"),
                None,
            )
            total = None
            if ku_position is not None:
                for token in ku_row[ku_position + 1:]:
                    total = raw_integer(token["raw"])
                    if total is not None:
                        break
            row = {
                "document": doc_id,
                "object": object_id(doc_id),
                "site": doc.get("site"),
                "scribe": doc.get("scribe"),
                "KI_RO_row": [token["label"] for token in rows[ki_index]],
                "KU_RO_row": [token["label"] for token in rows[ku_index]],
                "one_unit_entries": entries,
                "entry_count": len(entries),
                "KU_RO_total": total,
                "count_equals_total": total is not None and len(entries) == total,
            }
            candidates.append(row)
            if row["count_equals_total"]:
                matches.append(row)
    return {
        "candidate_documents": candidates,
        "exact_unit_roster_closures": matches,
        "interpretive_caution": (
            "Exact agreement between one-unit entries and KU-RO is compatible "
            "with a headcount, but does not by itself prove that KI-RO means "
            "'missing personnel'. The interpretation also depends on headings, "
            "tablet layout and the broader administrative context."
        ),
    }


def audit_kiro_document_contexts(docs: dict[str, dict]) -> dict[str, Any]:
    """Cross-tab full KI-RO documents against KU-RO, exact TE and SA-RA2."""
    rows = []
    for doc_id, doc in docs.items():
        labels = [normalize_label(label) for label in doc["transliteratedWords"]]
        if any(label == "KI-RO" for label in labels):
            exact_counts = {
                form: labels.count(form)
                for form in ("KI-RO", "KU-RO", "TE", "SA-RA2")
            }
            te_final = sorted({
                label for label in labels
                if label.endswith("-TE") and is_lexical(label)
            })
            rows.append({
                "document": doc_id,
                "object": object_id(doc_id),
                "site": doc.get("site"),
                "support": doc.get("support"),
                "scribe": doc.get("scribe"),
                "exact_counts": exact_counts,
                "contains_exact_TE": exact_counts["TE"] > 0,
                "contains_final_TE_word": bool(te_final),
                "final_TE_words": te_final,
                "contains_SA_RA2": exact_counts["SA-RA2"] > 0,
                "contains_KU_RO": exact_counts["KU-RO"] > 0,
                "likely_name_error_flag": doc_id == "HT1",
            })
    def matching(field: str) -> list[str]:
        return sorted(row["document"] for row in rows if row[field])
    raw_tokens = sum(row["exact_counts"]["KI-RO"] for row in rows)
    clean_rows = [row for row in rows if not row["likely_name_error_flag"]]
    return {
        "raw_full_KI_RO_tokens": raw_tokens,
        "raw_KI_RO_document_records": len(rows),
        "raw_KI_RO_objects_after_face_join": len({row["object"] for row in rows}),
        "excluding_HT1": {
            "full_KI_RO_tokens": sum(row["exact_counts"]["KI-RO"] for row in clean_rows),
            "document_records": len(clean_rows),
            "objects_after_face_join": len({row["object"] for row in clean_rows}),
        },
        "cooccurrence": {
            "exact_TE_documents": matching("contains_exact_TE"),
            "final_TE_word_documents": matching("contains_final_TE_word"),
            "SA_RA2_documents": matching("contains_SA_RA2"),
            "KU_RO_documents": matching("contains_KU_RO"),
        },
        "claim_scope_note": (
            "The no-TE result concerns a standalone token exactly equal to TE. "
            "It does not mean KI-RO tablets lack words ending in -TE; those occur "
            "in HT34, HT94b and HT117a. Do not conflate a logogram token with a "
            "word-final transliteration syllable."
        ),
        "records": rows,
        "interpretive_caution": (
            "Exact standalone TE (possibly a logogram) is counted separately from "
            "a transliterated word ending in -TE. Co-occurrence on one tablet is "
            "not by itself proof that the labels are semantic opposites."
        ),
    }


def audit_single_ki_usage(docs: dict[str, dict]) -> dict[str, Any]:
    """Audit single-sign KI uses without assuming they abbreviate KI-RO."""
    occurrences = []
    for doc_id, doc in docs.items():
        rows = aligned_rows(doc)
        if rows is None:
            continue
        for row_index, row in enumerate(rows):
            for position, token in enumerate(row):
                if token["label"] != "KI":
                    continue
                later = row[position + 1:]
                quantities = [
                    item for item in later
                    if raw_integer(item["raw"]) is not None or is_fraction_sign(item["raw"])
                    or fraction_value(item["label"]) is not None
                ]
                immediate = bool(later) and later[0] in quantities
                category = (
                    "immediate_quantity" if immediate
                    else "quantity_after_intervening_sign" if quantities
                    else "no_quantity_in_same_row"
                )
                occurrences.append({
                    "document": doc_id,
                    "object": object_id(doc_id),
                    "site": doc.get("site"),
                    "support": doc.get("support"),
                    "scribe": doc.get("scribe"),
                    "row": row_index + 1,
                    "row_labels": [item["label"] for item in row],
                    "position": position,
                    "following_quantity_labels": [item["label"] for item in quantities],
                    "category": category,
                    "record_also_contains_full_KI_RO": any(
                        "KI-RO" in label for label in doc["transliteratedWords"]
                    ),
                })
    counts = Counter(item["category"] for item in occurrences)
    return {
        "single_KI_occurrences": len(occurrences),
        "documents": len({item["document"] for item in occurrences}),
        "counts_by_context": dict(counts),
        "documents_by_context": {
            key: sorted({item["document"] for item in occurrences if item["category"] == key})
            for key in sorted(counts)
        },
        "occurrences": occurrences,
        "interpretive_caution": (
            "A single KI sign before a number may be an abbreviation of KI-RO, "
            "a logogram/classifier, or another administrative marker. The "
            "data do not permit a universal substitution without context-specific testing."
        ),
    }


def terminal_break_quantity_positions(docs: dict[str, dict], form: str) -> list[dict]:
    """Find visible integer quantities followed by a terminal loss/break marker.

    These are not in the strict sample. A final break does not necessarily
    make the preceding numeral illegible, so the record is reported separately.
    """
    matches = []
    for doc_id, doc in docs.items():
        rows = aligned_rows(doc)
        if rows is None:
            continue
        for row_index, row in enumerate(rows):
            if form not in [token["label"] for token in row]:
                continue
            for token in row:
                raw = token["raw"]
                if not raw.endswith(LOSS_MARK):
                    continue
                value = raw_integer(raw[:-1])
                if value is None or token["label"] != str(value):
                    continue
                matches.append({
                    "document": doc_id, "object": object_id(doc_id),
                    "site": doc.get("site"), "scribe": doc.get("scribe"),
                    "parsed_row": row_index + 1, "label": form,
                    "visible_quantity": value,
                    "raw_quantity_followed_by_terminal_break": raw,
                    "context": " ".join(item["label"] for item in row),
                    "strict_filter_reason": "terminal break marker in raw quantity token",
                    "epigraphic_caution": (
                        "The numeral is visibly legible before the terminal break; "
                        "the row remains excluded from the strict automated sample."
                    ),
                })
    return matches


def audit_accounting(source_data: bytes) -> dict[str, Any]:
    provenance = verify_source(source_data)
    docs, duplicates = parse_inscriptions_map(source_data.decode("utf-8"))
    blocks, summary, _ = quantity_blocks(docs)
    observed, matches = score_blocks(blocks)
    tested_forms = sorted({
        entry["form"] for block in blocks for entry in block["entries"][2:]
        if entry["form"] is not None
    })

    def positions(form: str) -> list[dict]:
        return [
            {
                "document": block["document"], "object": block["object"],
                "site": block["site"], "scribe": block["scribe"],
                "row": entry["parsed_row"], "quantity": format_quantity(entry["quantity"]),
                "fractional": entry["fractional"], "context": entry["context"],
            }
            for block in blocks
            for index, entry in enumerate(block["entries"])
            if index >= 2 and entry["form"] == form
        ]

    ranking = sorted(
        [
            {
                "form": form, "matching_objects": count,
                "object_ids": sorted({match["object"] for match in matches if match["form"] == form}),
                "match_windows": sum(match["form"] == form for match in matches),
            }
            for form, count in observed.items()
        ],
        key=lambda row: (-row["matching_objects"], row["form"]),
    )
    for block in blocks:
        for entry in block["entries"]:
            entry["quantity"] = format_quantity(entry["quantity"])

    return {
        "schema_version": 1,
        "audit_id": "LA-LAB-ACCOUNTING-CONTROL-2026-12-28-001",
        "source": provenance,
        "corpus": {
            "document_records": len(docs), "duplicate_records": duplicates,
            "eligible_rows": summary["eligible_rows"],
            "eligible_integer_rows": summary["eligible_integer_rows"],
            "eligible_fractional_rows": summary["eligible_fractional_rows"],
            "blocks_of_at_least_three": summary["blocks_of_at_least_three"],
            "objects_with_blocks": summary["objects_with_blocks"],
        },
        "KU-RO": {
            "eligible_positions": positions("KU-RO"),
            "matching_objects": next((row for row in ranking if row["form"] == "KU-RO"), None),
            "matches": [row for row in matches if row["form"] == "KU-RO"],
        },
        "single_KI_usage": audit_single_ki_usage(docs),
        "KI_RO_document_contexts": audit_kiro_document_contexts(docs),
        "KI_RO_unit_rosters": audit_kiro_unit_rosters(docs),
        "KI-RO": {
            "eligible_positions": positions("KI-RO"),
            "terminal_break_positions_excluded_from_strict_sample": terminal_break_quantity_positions(docs, "KI-RO"),
            "matching_objects": next((row for row in ranking if row["form"] == "KI-RO"), None),
            "matches": [row for row in matches if row["form"] == "KI-RO"],
        },
        "other_matching_forms": [row for row in ranking if row["form"] not in ("KU-RO", "KI-RO")],
        "method_limits": [
            "This is retrospective exact arithmetic, conditional on the source's conventional fraction values.",
            "The method checks immediately preceding 2-12 eligible amounts within the same parsed block.",
            "Parsed rows are not guaranteed to equal original physical lines; the source's aligned_rows convention is inherited.",
            "Equality does not establish that unlike commodities share a unit or that the label has a particular translation.",
            "The permutation p-values in the external reference report were not recalculated by this module.",
        ],
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", type=Path, required=True)
    parser.add_argument("--output", type=Path, default=Path("results/accounting-control.json"))
    args = parser.parse_args(argv)
    result = audit_accounting(args.source.read_bytes())
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({
        "eligible_rows": result["corpus"]["eligible_rows"],
        "blocks": result["corpus"]["blocks_of_at_least_three"],
        "KU-RO_objects": result["KU-RO"]["matching_objects"],
        "KI-RO_objects": result["KI-RO"]["matching_objects"],
        "output": str(args.output),
    }, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except (OSError, ValueError, KeyError, json.JSONDecodeError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        raise SystemExit(1)
