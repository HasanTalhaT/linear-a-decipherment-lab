"""Full-corpus string-level audit of PA₃ versus PA tokens.

This module analyzes the pinned lineara.xyz transliteratedWords field. It does
not identify sign functions or re-segment the original inscriptions.
"""
from __future__ import annotations

import argparse
from collections import Counter
import json
from pathlib import Path
import sys
from typing import Any

from .replication import object_id, normalize_label, parse_inscriptions_map, verify_source


def _token_context(
    document_id: str, document: dict[str, Any], labels: list[str], index: int
) -> dict[str, Any]:
    start = index
    while start > 0 and labels[start - 1] != "\n":
        start -= 1
    end = index + 1
    while end < len(labels) and labels[end] != "\n":
        end += 1
    return {
        "document": document_id,
        "object": object_id(document_id),
        "site": document.get("site"),
        "support": document.get("support"),
        "scribe": document.get("scribe"),
        "token_index": index,
        "token": labels[index],
        "row": labels[start:end],
        "previous_token": labels[index - 1] if index > 0 else None,
        "next_token": labels[index + 1] if index + 1 < len(labels) else None,
    }


def audit_pa3_tokens(documents: dict[str, dict[str, Any]]) -> dict[str, Any]:
    """Count exact PA3 tokens separately from composite strings and PA controls."""
    exact: list[dict[str, Any]] = []
    composite: list[dict[str, Any]] = []
    pa_control: list[dict[str, Any]] = []

    for document_id, document in documents.items():
        raw_labels = document.get("transliteratedWords") or []
        labels = [normalize_label(str(value)) for value in raw_labels]
        for index, label in enumerate(labels):
            if label == "PA3":
                exact.append(_token_context(document_id, document, labels, index))
            elif "PA3" in label:
                composite.append(_token_context(document_id, document, labels, index))
            if label == "PA":
                pa_control.append(_token_context(document_id, document, labels, index))

    exact_sites = Counter(item["site"] or "[unknown]" for item in exact)
    summary = {
        "document_records": len(documents),
        "pa3_containing_tokens": len(exact) + len(composite),
        "pa3_containing_document_records": len(
            {item["document"] for item in exact + composite}
        ),
        "pa3_exact_tokens": len(exact),
        "pa3_exact_document_records": len({item["document"] for item in exact}),
        "pa3_exact_physical_objects": len({item["object"] for item in exact}),
        "pa3_exact_site_counts": dict(sorted(exact_sites.items())),
        "pa3_composite_tokens": len(composite),
        "pa3_composite_document_records": len(
            {item["document"] for item in composite}
        ),
        "pa_exact_control_tokens": len(pa_control),
        "pa_exact_control_document_records": len(
            {item["document"] for item in pa_control}
        ),
    }

    return {
        "schema_version": 1,
        "analysis_policy": {
            "source_field": "transliteratedWords",
            "normalization": "subscript ₃ converted to ASCII 3; no other segmentation",
            "exact_pa3": "normalized token equals PA3",
            "composite_pa3": "normalized token contains PA3 but is not exactly PA3",
            "pa_control": "normalized token equals PA (kept distinct from PA3)",
            "glosses_and_translations_used": False,
            "interpretive_claims": "none; token-string distribution only",
        },
        "summary": summary,
        "exact_pa3_occurrences": exact,
        "composite_pa3_occurrences": composite,
        "pa_control_occurrences": pa_control,
        "limits": [
            "This is a scan of a derived word/token layer, not a fresh sign-by-sign facsimile audit.",
            "An exact PA3 token does not prove a transaction-sign function.",
            "A composite PA3 string may be a word, a complex logogram, or another editorial grouping.",
            "Line breaks are not treated as proof of word boundaries.",
            "PA (AB03) and PA3 (AB56) are separate labels and are never pooled.",
        ],
    }


def audit_source(source_data: bytes) -> dict[str, Any]:
    """Verify the pinned source, parse inscriptions without executing JS, and scan."""
    provenance = verify_source(source_data)
    documents, duplicates = parse_inscriptions_map(source_data.decode("utf-8"))
    result = audit_pa3_tokens(documents)
    result["source"] = provenance
    result["duplicate_record_keys"] = duplicates
    return result


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", type=Path, required=True)
    parser.add_argument(
        "--output",
        type=Path,
        default=Path("results/pa3-ab56-full-corpus-scan.json"),
    )
    parser.add_argument("--assert-expected", action="store_true")
    args = parser.parse_args(argv)

    try:
        result = audit_source(args.source.read_bytes())
        if args.assert_expected:
            expected = {
                "document_records": 1721,
                "pa3_containing_tokens": 46,
                "pa3_exact_tokens": 5,
                "pa3_composite_tokens": 41,
                "pa3_composite_document_records": 34,
                "pa_exact_control_tokens": 16,
                "pa_exact_control_document_records": 16,
            }
            observed = result["summary"]
            mismatches = {
                key: {"expected": value, "observed": observed.get(key)}
                for key, value in expected.items()
                if observed.get(key) != value
            }
            if mismatches:
                raise ValueError(f"Pinned PA3 counts changed: {mismatches}")

        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(
            json.dumps(result, ensure_ascii=False, indent=2) + "\n",
            encoding="utf-8",
        )
    except (OSError, ValueError, KeyError, UnicodeDecodeError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1

    print(json.dumps({"summary": result["summary"], "output": str(args.output)}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
