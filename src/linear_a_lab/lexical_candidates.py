"""Corpus-wide audit of lexical forms used in comparative decipherment proposals.

The module counts exact normalized transliteration strings in the pinned source.
It does not infer language, morphemes, or meanings from the strings.
"""
from __future__ import annotations

from collections import Counter, defaultdict
from typing import Any

from .replication import normalize_label, object_id, parse_inscriptions_map, verify_source

FORM_GROUPS = {
    "core_accounting_pair_and_compound": (
        "KU-RO", "KI-RO", "PO-TO-KU-RO",
    ),
    "Kvashilava_2021_extended_claims": (
        "PA-I-TO", "KU-KU-DA-RA", "MA-KA-RI-TE",
        "KA-TI", "KA-DI", "QA-PA3", "A-JA",
    ),
    "Kvashilava_2018_extended_claims": (
        "KU-TA",
    ),
    "additional_unassigned_comparanda": (
        "KI-RI-SI", "KI-RI-TA2", "SA-RA2",
    ),
}
CANDIDATE_FORMS = tuple(
    form for group in FORM_GROUPS.values() for form in group
)


def audit_candidate_tokens(docs: dict[str, dict]) -> dict[str, Any]:
    """Count a fixed list of proposed Kartvelian/Semitic anchor forms."""
    result: dict[str, Any] = {}
    for form in CANDIDATE_FORMS:
        occurrences = []
        embedded_occurrences = []
        target_parts = form.split("-")
        for doc_id, doc in docs.items():
            labels = [normalize_label(token) for token in doc["transliteratedWords"]]
            for index, label in enumerate(labels):
                if label != form:
                    continue

                # Preserve the transcription row and adjacent tokens; do not
                # perform lexical segmentation or translate any neighbouring item.
                row_start = index
                while row_start > 0 and labels[row_start - 1] != "\n":
                    row_start -= 1
                row_end = index + 1
                while row_end < len(labels) and labels[row_end] != "\n":
                    row_end += 1

                previous = []
                for pos in range(index - 1, -1, -1):
                    if labels[pos] != "\n":
                        previous.append(labels[pos])
                        if len(previous) == 3:
                            break
                following = []
                for pos in range(index + 1, len(labels)):
                    if labels[pos] != "\n":
                        following.append(labels[pos])
                        if len(following) == 3:
                            break

                occurrences.append({
                    "document": doc_id,
                    "object": object_id(doc_id),
                    "site": doc.get("site"),
                    "support": doc.get("support"),
                    "scribe": doc.get("scribe"),
                    "token_index": index,
                    "row": labels[row_start:row_end],
                    "previous_tokens": list(reversed(previous)),
                    "following_tokens": following,
                })

            for index, label in enumerate(labels):
                if label == form:
                    continue
                parts = label.split("-")
                if len(parts) < len(target_parts):
                    continue
                if not any(
                    parts[start:start + len(target_parts)] == target_parts
                    for start in range(len(parts) - len(target_parts) + 1)
                ):
                    continue
                row_start = index
                while row_start > 0 and labels[row_start - 1] != "\n":
                    row_start -= 1
                row_end = index + 1
                while row_end < len(labels) and labels[row_end] != "\n":
                    row_end += 1
                previous = []
                for pos in range(index - 1, -1, -1):
                    if labels[pos] != "\n":
                        previous.append(labels[pos])
                        if len(previous) == 3:
                            break
                following = []
                for pos in range(index + 1, len(labels)):
                    if labels[pos] != "\n":
                        following.append(labels[pos])
                        if len(following) == 3:
                            break
                embedded_occurrences.append({
                    "document": doc_id,
                    "object": object_id(doc_id),
                    "site": doc.get("site"),
                    "support": doc.get("support"),
                    "scribe": doc.get("scribe"),
                    "token_index": index,
                    "composite_token": label,
                    "row": labels[row_start:row_end],
                    "previous_tokens": list(reversed(previous)),
                    "following_tokens": following,
                })

        result[form] = {
            "token_occurrences": len(occurrences),
            "document_records": len({item["document"] for item in occurrences}),
            "physical_objects_after_face_join": len({item["object"] for item in occurrences}),
            "sites": dict(Counter(item["site"] for item in occurrences)),
            "occurrences": occurrences,
            "embedded_component_occurrences": len(embedded_occurrences),
            "embedded_documents": len({item["document"] for item in embedded_occurrences}),
            "embedded_in_composite_tokens": embedded_occurrences,
        }

    return {
        "fixed_candidate_forms": list(CANDIDATE_FORMS),
        "form_groups": {name: list(forms) for name, forms in FORM_GROUPS.items()},
        "forms": result,
        "limits": [
            "Counts are exact normalized transliteration strings, not secure phonetic readings.",
            "Subscript numerals are normalized to ASCII digits for matching (e.g. SA-RA₂ -> SA-RA2).",
            "The source transcription is a digital edition, not a fresh facsimile re-edition.",
            "Counts and immediate context do not establish lexical meaning or language affiliation.",
            "The candidate list originates in published proposals and is not a blind or exhaustive lexicon.",
        ],
    }


def audit_source(source_data: bytes) -> dict[str, Any]:
    """Verify provenance, parse the pinned source data, and count candidate tokens."""
    provenance = verify_source(source_data)
    docs, duplicates = parse_inscriptions_map(source_data.decode("utf-8"))
    result = audit_candidate_tokens(docs)
    result["source"] = provenance
    result["duplicate_record_keys"] = duplicates
    result["document_records"] = len(docs)
    return result


def main(argv: list[str] | None = None) -> int:
    import argparse
    import json
    import sys
    from pathlib import Path

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", type=Path, required=True)
    parser.add_argument("--output", type=Path, default=Path("results/comparative-anchor-frequencies.json"))
    args = parser.parse_args(argv)
    try:
        result = audit_source(args.source.read_bytes())
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    except (OSError, ValueError, KeyError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1
    print(json.dumps({
        "documents": result["document_records"],
        "forms": {
            form: {
                "tokens": result["forms"][form]["token_occurrences"],
                "records": result["forms"][form]["document_records"],
            }
            for form in CANDIDATE_FORMS
        },
        "output": str(args.output),
        "form_groups": result["form_groups"],
    }, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
