from __future__ import annotations

"""Pinned, non-executing replication of Linear-A morphology diagnostics.

The upstream JavaScript file is parsed as a JSON-like data literal. No JS is
executed. This module reproduces the length x vowel-group fixed-margin M2
ending test described in emollick/linear-A/scripts/phase5.py and audits A301.
"""
import argparse
from collections import Counter, defaultdict
import hashlib
import json
import math
from pathlib import Path
import re
import sys
from typing import Any

SOURCE_COMMIT = "43fe7cf1abc8e6bb1ea3228c3a1bd5938709620a"
SOURCE_URL = "https://raw.githubusercontent.com/mwenge/lineara.xyz/" + SOURCE_COMMIT + "/LinearAInscriptions.js"
SOURCE_SHA256 = "4da8e1f9693d30880ee505e56541fc189add70605bad88436c44a8e11a57764c"
SOURCE_GIT_BLOB = "ef41c58802a3135f295072ba60fc0df39450a10c"
LOSS_MARK = chr(0x1076B)
SIGN_RE = re.compile(r"^(?:[A-Z]{1,2}[2-4]?|\*\d{1,3}[MFab]?)$")
JS_MAP_RE = re.compile(r"\bvar\s+inscriptions\s*=\s*new\s+Map\(")
TRAILING_COMMA_RE = re.compile(r'("(?:\\.|[^"\\])*")|(,\s*[}\]])', re.DOTALL)
BRACED_ESCAPE_RE = re.compile(r"\\u\{([0-9a-fA-F]+)\}")


def verify_source(data: bytes) -> dict[str, Any]:
    sha256 = hashlib.sha256(data).hexdigest()
    blob = hashlib.sha1(b"blob " + str(len(data)).encode("ascii") + b"\0" + data).hexdigest()
    if sha256 != SOURCE_SHA256 or blob != SOURCE_GIT_BLOB:
        raise ValueError("Pinned source checksum mismatch; review the source version explicitly.")
    return {"url": SOURCE_URL, "commit": SOURCE_COMMIT, "sha256": sha256,
            "git_blob_sha": blob, "bytes": len(data)}


def _convert_braced_escapes(text: str) -> str:
    def convert(match: re.Match[str]) -> str:
        return BRACED_ESCAPE_RE.sub(
            lambda m: json.dumps(chr(int(m.group(1), 16)), ensure_ascii=True)[1:-1],
            match.group(0))
    return re.sub(r'"(?:\\.|[^"\\])*"', convert, text, flags=re.DOTALL)


def parse_inscriptions_map(text: str) -> tuple[dict[str, dict], list[dict]]:
    """Parse Map data without evaluating JavaScript."""
    match = JS_MAP_RE.search(text)
    if match is None:
        raise ValueError("Expected inscriptions Map not found.")
    body = text[match.end():].lstrip()
    body = TRAILING_COMMA_RE.sub(
        lambda m: m.group(1) if m.group(1) is not None else m.group(2)[1:], body)
    body = _convert_braced_escapes(body)

    depth = 0
    in_string = False
    escaped = False
    end = -1
    for i, char in enumerate(body):
        if in_string:
            if escaped:
                escaped = False
            elif char == "\\":
                escaped = True
            elif char == '"':
                in_string = False
            continue
        if char == '"':
            in_string = True
        elif char == "[":
            depth += 1
        elif char == "]":
            depth -= 1
            if depth == 0:
                end = i + 1
                break
            if depth < 0:
                raise ValueError("Unexpected closing bracket.")
    if end < 0:
        raise ValueError("Could not locate end of inscriptions array.")

    pairs = json.loads(body[:end])
    if not isinstance(pairs, list):
        raise ValueError("Expected list of [record_id, record] pairs.")
    docs: dict[str, dict] = {}
    duplicates: list[dict] = []
    for pair in pairs:
        if not isinstance(pair, list) or len(pair) != 2:
            raise ValueError(f"Malformed Map entry: {pair!r}")
        key, value = pair
        if not isinstance(key, str) or not isinstance(value, dict):
            raise ValueError(f"Malformed document record: {key!r}")
        for field in ("words", "transliteratedWords"):
            if not isinstance(value.get(field), list) or not all(isinstance(x, str) for x in value[field]):
                raise ValueError(f"Malformed {field} in {key}")
        if key in docs:
            duplicates.append({"document": key, "identical": docs[key] == value,
                               "policy": "last entry wins, matching JavaScript Map semantics"})
        docs[key] = value
    return docs, duplicates


def normalize_label(label: str) -> str:
    return label.translate(str.maketrans({"₂": "2", "₃": "3", "₄": "4"}))


def is_lexical(label: str) -> bool:
    parts = normalize_label(label).split("-")
    return len(parts) >= 2 and all(SIGN_RE.fullmatch(part) for part in parts)


def word_flags(label: str, raw: str, excluded: bool = False) -> list[str]:
    flags = []
    if LOSS_MARK in raw or LOSS_MARK in label:
        flags.append("loss_marker")
    if any(char in label for char in "[]?"):
        flags.append("editorial_uncertainty")
    if not raw or any(not 0x10600 <= ord(char) <= 0x10736 for char in raw):
        flags.append("raw_not_only_linear_a_signs")
    if excluded:
        flags.append("editorial_not_independent_word")
    return flags


def object_id(record_id: str) -> str:
    return re.sub(r"(?<=\d)[a-z]$", "", record_id)


def load_exclusions(*paths: Path, docs: dict[str, dict]) -> set[tuple[str, int]]:
    excluded: set[tuple[str, int]] = set()
    for path in paths:
        payload = json.loads(path.read_text(encoding="utf-8"))
        if payload.get("upstream_commit") != SOURCE_COMMIT:
            raise ValueError(f"Review source-version mismatch in {path}")
        for row in payload.get("exclude_as_independent_words", []):
            doc_id, index, expected = row["document"], row["token_index"], row["form"]
            if doc_id not in docs or not 0 <= index < len(docs[doc_id]["transliteratedWords"]):
                raise ValueError(f"Review target missing or invalid: {row}")
            actual = normalize_label(docs[doc_id]["transliteratedWords"][index])
            if actual != normalize_label(expected):
                raise ValueError(f"Review target mismatch: {row}; found {actual}")
            excluded.add((doc_id, index))
    return excluded


def morphology_types(docs: dict[str, dict], exclusions: set[tuple[str, int]]):
    unflagged: dict[str, list[dict]] = defaultdict(list)
    flagged: dict[str, list[dict]] = defaultdict(list)
    mismatches = []
    for doc_id, doc in docs.items():
        labels, raws = doc["transliteratedWords"], doc["words"]
        if len(labels) != len(raws) or any((a == "\n") != (b == "\n") for a, b in zip(labels, raws)):
            mismatches.append({"document": doc_id, "raw_tokens": len(raws),
                               "transliterated_tokens": len(labels)})
            continue
        for index, (raw_label, raw) in enumerate(zip(labels, raws)):
            label = normalize_label(raw_label)
            if label == "\n" or not is_lexical(label):
                continue
            flags = word_flags(label, raw, (doc_id, index) in exclusions)
            row = {"document": doc_id, "object": object_id(doc_id), "site": doc.get("site"),
                   "support": doc.get("support"), "scribe": doc.get("scribe"),
                   "token_index": index, "form": label, "raw": raw, "flags": flags}
            (flagged if flags else unflagged)[label].append(row)
    return dict(unflagged), dict(flagged), mismatches


def vowel_group(sign: str) -> str:
    if re.fullmatch(r"[A-Z]{1,2}", sign) and sign[-1] in "AEIOU":
        return sign[-1]
    return "unassigned:" + sign


def hypergeom_distribution(population: int, successes: int, draws: int) -> list[float]:
    if not 0 <= successes <= population or not 0 <= draws <= population:
        raise ValueError("Invalid hypergeometric parameters.")
    denominator = math.comb(population, draws)
    return [
        math.comb(successes, k) * math.comb(population - successes, draws - k) / denominator
        if 0 <= draws - k <= population - successes else 0.0
        for k in range(min(draws, successes) + 1)
    ]


def convolve(left: list[float], right: list[float]) -> list[float]:
    result = [0.0] * (len(left) + len(right) - 1)
    for i, x in enumerate(left):
        if x:
            for j, y in enumerate(right):
                result[i + j] += x * y
    return result


def holm_adjust(rows: list[dict]) -> None:
    ordered = sorted(rows, key=lambda row: (row["p"], row["sign"]))
    running = 0.0
    for rank, row in enumerate(ordered):
        running = max(running, min(1.0, (len(ordered) - rank) * row["p"]))
        row["holm_p"] = running


def m2_ending_test(forms: list[str]) -> dict[str, Any]:
    words = [form.split("-") for form in sorted(set(forms))]
    if any(len(word) < 2 for word in words):
        raise ValueError("M2 requires multi-sign types.")
    strata: dict[tuple[int, str], dict[str, Counter]] = {}
    for word in words:
        for sign in word[1:]:
            key = (len(word), vowel_group(sign))
            strata.setdefault(key, {"pool": Counter(), "final": Counter()})
            strata[key]["pool"][sign] += 1
        final = word[-1]
        key = (len(word), vowel_group(final))
        strata.setdefault(key, {"pool": Counter(), "final": Counter()})
        strata[key]["final"][final] += 1

    tests = []
    signs = sorted({sign for word in words for sign in word})
    for sign in signs:
        distribution = [1.0]
        expected = 0.0
        observed = sum(word[-1] == sign for word in words)
        for key in sorted(strata):
            if key[1] != vowel_group(sign):
                continue
            values = strata[key]
            population = sum(values["pool"].values())
            successes = sum(values["final"].values())
            draws = values["pool"][sign]
            if draws:
                distribution = convolve(
                    distribution, hypergeom_distribution(population, successes, draws))
                expected += draws * successes / population
        p_value = min(1.0, max(0.0, math.fsum(distribution[observed:])))
        tests.append({"sign": sign, "observed_final_types": observed,
                      "expected_final_types": expected, "p": p_value})
    holm_adjust(tests)
    tests.sort(key=lambda row: (row["p"], -row["observed_final_types"], row["sign"]))
    return {"types": len(words), "tested_signs": len(signs), "tests": tests}


def build_scopes(unflagged: dict[str, list[dict]]) -> dict[str, list[str]]:
    return {
        "all": sorted(unflagged),
        "tablets": sorted(form for form, rows in unflagged.items()
                          if any(row["support"] == "Tablet" for row in rows)),
        "tablets_without_HT104": sorted(form for form, rows in unflagged.items()
                          if any(row["support"] == "Tablet" and row["object"] != "HT104" for row in rows)),
        "Haghia_Triada": sorted(form for form, rows in unflagged.items()
                          if any(row["site"] == "Haghia Triada" for row in rows)),
        "non_Haghia_Triada": sorted(form for form, rows in unflagged.items()
                          if any(row["site"] != "Haghia Triada" for row in rows)),
        "Haghia_Triada_tablets": sorted(form for form, rows in unflagged.items()
                          if any(row["site"] == "Haghia Triada" and row["support"] == "Tablet" for row in rows)),
        "non_Haghia_Triada_tablets": sorted(form for form, rows in unflagged.items()
                          if any(row["site"] != "Haghia Triada" and row["support"] == "Tablet" for row in rows)),
        "stone_and_clay_vessels": sorted(form for form, rows in unflagged.items()
                          if any(row["support"] in ("Stone vessel", "Clay vessel") for row in rows)),
        "nodules": sorted(form for form, rows in unflagged.items()
                          if any(row["support"] == "Nodule" for row in rows)),
    }



def candidate_suffix_pairs(unflagged: dict[str, list[dict]]) -> dict[str, Any]:
    """List attested base/extended type pairs; this is a candidate queue, not morphology."""
    forms = set(unflagged)
    pairs = []
    for longer in sorted(forms):
        parts = longer.split("-")
        for width in (1, 2):
            if len(parts) < width + 2:
                continue
            base = "-".join(parts[:-width])
            edge = "-".join(parts[-width:])
            if base not in forms:
                continue
            left, right = unflagged[base], unflagged[longer]
            left_objects = {row["object"] for row in left}
            right_objects = {row["object"] for row in right}
            left_scribes = {row["scribe"] for row in left if row.get("scribe")}
            right_scribes = {row["scribe"] for row in right if row.get("scribe")}
            pairs.append({
                "edge": edge,
                "base": base,
                "extended": longer,
                "base_documents": sorted({row["document"] for row in left}),
                "extended_documents": sorted({row["document"] for row in right}),
                "same_objects": sorted(left_objects & right_objects),
                "same_scribes": sorted(left_scribes & right_scribes),
            })
    counts = Counter(row["edge"] for row in pairs)
    return {
        "candidate_pair_count": len(pairs),
        "counts_by_edge": dict(sorted(counts.items())),
        "pairs": pairs,
        "interpretive_caution": (
            "These are exact string-containment pairs only. They do not prove "
            "a morpheme, derivation, grammatical function or semantic relation."
        ),
    }


def audit_a301(docs: dict[str, dict]) -> dict[str, Any]:
    occurrences = []
    nodule_single_signs: Counter[str] = Counter()
    single_sign_support: dict[str, Counter] = defaultdict(Counter)
    for doc_id, doc in docs.items():
        labels, raws = doc["transliteratedWords"], doc["words"]
        support = doc.get("support") or "[unknown]"
        for raw_label, raw in zip(labels, raws):
            label = normalize_label(raw_label)
            if label == "\n":
                continue
            if SIGN_RE.fullmatch(label):
                single_sign_support[support][label] += 1
                if support == "Nodule":
                    nodule_single_signs[label] += 1
            if "*301" not in label:
                continue
            parts = label.split("-")
            position = ("standalone" if label == "*301" else "initial" if parts[0] == "*301"
                        else "final" if parts[-1] == "*301" else "medial")
            flags = word_flags(label, raw)
            occurrences.append({
                "document": doc_id, "object": object_id(doc_id), "site": doc.get("site"),
                "support": support, "scribe": doc.get("scribe"), "form": label,
                "position": position, "loss_marker": "loss_marker" in flags,
                "editorial_uncertainty": "editorial_uncertainty" in flags,
                "raw_not_only_linear_a_signs": "raw_not_only_linear_a_signs" in flags,
                "raw": raw,
            })

    standalone = [row for row in occurrences if row["position"] == "standalone"]
    embedded = [row for row in occurrences if row["position"] != "standalone"]

    def grouped(rows: list[dict], field: str) -> dict:
        result = {}
        for value in sorted({row.get(field) or "[unknown]" for row in rows}):
            selected = [row for row in rows if (row.get(field) or "[unknown]") == value]
            result[value] = {"tokens": len(selected),
                             "documents": len({row["document"] for row in selected}),
                             "objects": len({row["object"] for row in selected})}
        return result

    return {
        "all": {"tokens": len(occurrences),
                "documents": len({row["document"] for row in occurrences}),
                "objects": len({row["object"] for row in occurrences})},
        "standalone": {"tokens": len(standalone),
                       "documents": len({row["document"] for row in standalone}),
                       "objects": len({row["object"] for row in standalone}),
                       "by_support": grouped(standalone, "support"),
                       "by_site": grouped(standalone, "site")},
        "embedded": {"tokens": len(embedded),
                     "documents": len({row["document"] for row in embedded}),
                     "objects": len({row["object"] for row in embedded}),
                     "by_support": grouped(embedded, "support"),
                     "by_site": grouped(embedded, "site"),
                     "by_position": grouped(embedded, "position")},
        "quality": {
            "loss_marked_tokens": sum(row["loss_marker"] for row in occurrences),
            "editorially_uncertain_tokens": sum(row["editorial_uncertainty"] for row in occurrences),
            "raw_not_only_linear_a_signs": sum(row["raw_not_only_linear_a_signs"] for row in occurrences),
        },
        "single_sign_nodule_labels_ranked": [
            {"label": sign, "tokens": count}
            for sign, count in nodule_single_signs.most_common()
        ],
        "single_sign_total": {
            "tokens": sum(sum(counts.values()) for counts in single_sign_support.values()),
            "distinct_labels": len({sign for counts in single_sign_support.values() for sign in counts}),
            "by_support": {
                support: {"tokens": sum(counts.values()), "distinct_labels": len(counts)}
                for support, counts in sorted(single_sign_support.items())
            },
        },
        "interpretive_caution": (
            "A301 distribution supports testing context-sensitive notation, but does not "
            "distinguish a logogram, abbreviation, syllabogram, classifier or polyvalent use."
        ),
    }


def run_replication(source_data: bytes, editorial_reviews: Path, phase5_reviews: Path) -> dict[str, Any]:
    provenance = verify_source(source_data)
    docs, duplicates = parse_inscriptions_map(source_data.decode("utf-8"))
    exclusions = load_exclusions(editorial_reviews, phase5_reviews, docs=docs)
    unflagged, flagged, mismatches = morphology_types(docs, exclusions)
    scopes = build_scopes(unflagged)
    m2 = {name: m2_ending_test(forms) for name, forms in scopes.items()}
    return {
        "schema_version": 1,
        "analysis_id": "LA-LAB-FULL-CORPUS-M2-A301-2026-12-28-001",
        "source": provenance,
        "corpus": {"map_pairs": len(docs) + len(duplicates),
                   "document_records_after_duplicate_policy": len(docs),
                   "duplicate_records": duplicates, "alignment_mismatches": mismatches,
                   "editorial_exclusions_applied": len(exclusions)},
        "morphology_sample": {
            "unflagged_types": len(unflagged),
            "unflagged_occurrences": sum(map(len, unflagged.values())),
            "flagged_types": len(flagged),
            "flagged_occurrences": sum(map(len, flagged.values())),
            "scope_sizes": {name: len(forms) for name, forms in scopes.items()},
            "test": "M2 length x vowel-group fixed-margin hypergeometric ending test",
            "results": m2,
            "selected_signs": {
                scope: [row for row in result["tests"] if row["sign"] in ("JA", "TI", "TE", "NA", "RO", "ME")]
                for scope, result in m2.items()},
        },
        "a301": audit_a301(docs),
        "candidate_suffix_pairs": candidate_suffix_pairs(unflagged),
        "method_limits": [
            "Linear B-derived vowel groups are an assumption, not a deciphered Linear A phonology.",
            "The test uses unique transliteration types; lexical, genre, site and scribal dependence are not fully controlled.",
            "Holm correction is applied within each scope and model, not across all scopes and analytic choices.",
            "A statistically unusual ending does not establish a morpheme, its function or a translation.",
            "The source derives from published editions; it does not replace inspection of facsimiles and apparatus.",
            "A301 sign-role statistics do not establish its phonetic value or meaning.",
        ],
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", type=Path, required=True)
    parser.add_argument("--editorial-reviews", type=Path, required=True)
    parser.add_argument("--phase5-reviews", type=Path, required=True)
    parser.add_argument("--output", type=Path, default=Path("results/full-corpus-replication.json"))
    args = parser.parse_args(argv)
    result = run_replication(args.source.read_bytes(), args.editorial_reviews, args.phase5_reviews)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"documents": result["corpus"]["document_records_after_duplicate_policy"],
                      "types": result["morphology_sample"]["unflagged_types"],
                      "output": str(args.output)}))
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except (OSError, ValueError, KeyError, json.JSONDecodeError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        raise SystemExit(1)
