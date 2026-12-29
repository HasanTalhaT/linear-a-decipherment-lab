"""Full-corpus scan of token strings ending in -TI.

This is a descriptive scan of the pinned transliteratedWords layer. It does not
assert that -TI is a morpheme, classifier, logogram, or phonological suffix.
"""
from __future__ import annotations

import argparse
from collections import Counter, defaultdict
import json
from pathlib import Path
import sys
from typing import Any

from .replication import normalize_label, parse_inscriptions_map, verify_source


def audit_ti_final_tokens(documents: dict[str, dict[str, Any]]) -> dict[str, Any]:
    occurrences: list[dict[str, Any]] = []
    by_document: dict[str, list[str]] = defaultdict(list)
    form_counts: Counter[str] = Counter()

    for document_id, document in documents.items():
        labels = [normalize_label(str(value)) for value in document.get("transliteratedWords", [])]
        for index, label in enumerate(labels):
            if label == "\\n" or not label.endswith("-TI"):
                continue
            start = index
            while start > 0 and labels[start - 1] != "\\n":
                start -= 1
            end = index + 1
            while end < len(labels) and labels[end] != "\\n":
                end += 1
            raw_words = document.get("words", [])
            row = {
                "document": document_id,
                "site": document.get("site"),
                "support": document.get("support"),
                "scribe": document.get("scribe"),
                "token_index": index,
                "token": label,
                "base_if_cut_before_ti": label[:-3],
                "row": labels[start:end],
                "raw_token_codepoints": [f"U+{ord(char):04X}" for char in (raw_words[index] if index < len(raw_words) else "")],
            }
            occurrences.append(row)
            by_document[document_id].append(label)
            form_counts[label] += 1

    summary = {
        "document_records": len(documents),
        "final_ti_token_occurrences": len(occurrences),
        "distinct_final_ti_forms": len(form_counts),
        "document_records_with_final_ti": len(by_document),
        "HT104_occurrences": len(by_document.get("HT104", [])),
        "HT104_forms": by_document.get("HT104", []),
        "HT103_occurrences": len(by_document.get("HT103", [])),
        "forms_occurring_more_than_once": {
            form: count for form, count in sorted(form_counts.items()) if count > 1
        },
    }
    return {
        "schema_version": 1,
        "analysis_policy": {
            "source_field": "transliteratedWords",
            "normalization": "subscript numerals normalized by replication.normalize_label",
            "selection": "literal token string ends with -TI",
            "glosses_and_translations_used": False,
            "morphological_segmentation_assumed": False,
        },
        "summary": summary,
        "by_document": dict(sorted(by_document.items())),
        "form_counts": dict(sorted(form_counts.items())),
        "occurrences": occurrences,
        "limitations": [
            "A token string ending in -TI is not thereby a suffix, classifier, or independent word.",
            "Occurrences on one tablet are not independent observations.",
            "The scan inherits the source word layer's editorial segmentation.",
            "This is not a sign-by-sign paleographic audit.",
        ],
    }


def audit_source(source_data: bytes) -> dict[str, Any]:
    provenance = verify_source(source_data)
    documents, duplicates = parse_inscriptions_map(source_data.decode("utf-8"))
    result = audit_ti_final_tokens(documents)
    result["source"] = provenance
    result["duplicate_record_keys"] = duplicates
    return result


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", type=Path, required=True)
    parser.add_argument("--output", type=Path, default=Path("results/ti-final-token-scan.json"))
    parser.add_argument("--assert-expected", action="store_true")
    args = parser.parse_args(argv)
    try:
        result = audit_source(args.source.read_bytes())
        if args.assert_expected:
            expected = {
                "document_records": 1721,
                "final_ti_token_occurrences": 49,
                "distinct_final_ti_forms": 42,
                "document_records_with_final_ti": 40,
                "HT104_occurrences": 3,
                "HT103_occurrences": 0,
            }
            observed = result["summary"]
            mismatches = {
                key: {"expected": value, "observed": observed.get(key)}
                for key, value in expected.items() if observed.get(key) != value
            }
            if mismatches:
                raise ValueError(f"Pinned -TI counts changed: {mismatches}")
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\\n", encoding="utf-8")
    except (OSError, ValueError, KeyError, UnicodeDecodeError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1
    print(json.dumps({"summary": result["summary"], "output": str(args.output)}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
