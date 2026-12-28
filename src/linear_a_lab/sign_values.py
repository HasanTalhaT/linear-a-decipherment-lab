"""Audit the Linear A AB81 glyph independently of its conventional KU value.

The codepoint U+10642 is counted as a sign form only. The module does not
assume that it is phonetically /ku/. It records how the pinned transcription
labels the glyph and where it occurs.
"""
from __future__ import annotations

import argparse
from collections import Counter
import json
from pathlib import Path
import sys
from typing import Any

from .replication import normalize_label, object_id, parse_inscriptions_map, verify_source

AB81_GLYPH = chr(0x10642)
LOSS_MARK = chr(0x1076B)


def _row_bounds(labels: list[str], index: int) -> tuple[int, int]:
    start = index
    while start > 0 and labels[start - 1] != "\n":
        start -= 1
    end = index + 1
    while end < len(labels) and labels[end] != "\n":
        end += 1
    return start, end


def audit_ab81(docs: dict[str, dict]) -> dict[str, Any]:
    """Count U+10642 occurrences without treating 'KU' as a proven sound."""
    occurrences: list[dict[str, Any]] = []
    label_counts: Counter[str] = Counter()
    site_counts: Counter[str] = Counter()
    support_counts: Counter[str] = Counter()
    position_counts: Counter[str] = Counter()
    ku_label_support: Counter[str] = Counter()
    ku_ro_sites: Counter[str] = Counter()
    ku_ro_scribes: Counter[str] = Counter()
    source_status_counts: Counter[str] = Counter()
    ku_source_status_counts: Counter[str] = Counter()
    ku_support_source_status_counts: Counter[str] = Counter()
    ku_ro_source_status_counts: Counter[str] = Counter()
    support_source_status_counts: Counter[str] = Counter()
    docs_with_glyph: set[str] = set()
    objects_with_glyph: set[str] = set()
    docs_by_support: dict[str, set[str]] = {}
    raw_exact_single_glyph = 0
    visible_single_glyph = 0
    empty_transliteration_labels = 0
    alignment_warnings: list[dict[str, Any]] = []

    for doc_id, doc in docs.items():
        raw_words = doc["words"]
        labels = [normalize_label(token) for token in doc["transliteratedWords"]]
        source_transcription = str(doc.get("transcription") or "")
        if not source_transcription.strip():
            source_transcription_status = "empty"
        elif any(char in source_transcription for char in "⁰¹²³⁴⁵⁶⁷⁸⁹"):
            source_transcription_status = "nonempty_with_superscript_markers"
        else:
            source_transcription_status = "nonempty_without_superscript_markers"
        if len(raw_words) != len(labels):
            alignment_warnings.append({
                "document": doc_id,
                "raw_word_items": len(raw_words),
                "transliteration_items": len(labels),
            })
        # Count every raw sign token, even when the source has no matching
        # transliteratedWords entry. Padding keeps positional context aligned.
        aligned_labels = labels + [""] * max(0, len(raw_words) - len(labels))
        limit = len(raw_words)
        for index in range(limit):
            raw = raw_words[index] or ""
            count = raw.count(AB81_GLYPH)
            if not count:
                continue

            label = aligned_labels[index]
            site = doc.get("site") or "(unknown)"
            support = doc.get("support") or "(unknown)"
            scribe = doc.get("scribe") or "(unspecified)"
            row_start, row_end = _row_bounds(aligned_labels, index)
            previous = [
                aligned_labels[pos] for pos in range(max(0, index - 12), index)
                if aligned_labels[pos] not in {"\n", ""}
            ][-3:]
            following = []
            for pos in range(index + 1, min(len(aligned_labels), index + 13)):
                if aligned_labels[pos] in {"\n", ""}:
                    continue
                following.append(aligned_labels[pos])
                if len(following) == 3:
                    break

            visible = [char for char in raw if char != LOSS_MARK]
            if raw == AB81_GLYPH:
                raw_exact_single_glyph += 1
            if visible == [AB81_GLYPH]:
                visible_single_glyph += 1
            glyph_positions = [
                pos for pos, char in enumerate(visible) if char == AB81_GLYPH
            ]
            for pos in glyph_positions:
                if len(visible) == 1:
                    position_counts["whole_token"] += 1
                elif pos == 0:
                    position_counts["initial"] += 1
                elif pos == len(visible) - 1:
                    position_counts["final"] += 1
                else:
                    position_counts["medial"] += 1

            docs_with_glyph.add(doc_id)
            objects_with_glyph.add(object_id(doc_id))
            docs_by_support.setdefault(support, set()).add(doc_id)
            label_counts[label] += count
            site_counts[site] += count
            support_counts[support] += count
            source_status_counts[source_transcription_status] += count
            support_source_status_counts[f"{support}|{source_transcription_status}"] += count
            if label == "KU":
                ku_label_support[support] += 1
                ku_source_status_counts[source_transcription_status] += 1
                ku_support_source_status_counts[f"{support}|{source_transcription_status}"] += 1
            elif label == "":
                empty_transliteration_labels += count
            if label == "KU-RO":
                ku_ro_sites[site] += 1
                ku_ro_scribes[scribe] += 1
                ku_ro_source_status_counts[source_transcription_status] += 1

            occurrences.append({
                "document": doc_id,
                "object": object_id(doc_id),
                "site": site,
                "support": support,
                "scribe": scribe,
                "source_transcription_status": source_transcription_status,
                "token_index": index,
                "transliteration_label": label,
                "raw_codepoints": [
                    f"U+{ord(char):04X}" for char in raw
                ],
                "AB81_count_in_token": count,
                "position_after_ignoring_loss_mark": (
                    "whole_token" if len(visible) == 1
                    else "initial" if glyph_positions and glyph_positions[0] == 0
                    else "final" if glyph_positions and glyph_positions[-1] == len(visible) - 1
                    else "medial"
                ),
                "row": (
                    aligned_labels[row_start:row_end]
                    if any(aligned_labels[row_start:row_end])
                    else ["[untransliterated record]"]
                ),
                "raw_row_codepoints": [
                    [f"U+{ord(char):04X}" for char in str(token or "")]
                    for token in raw_words[row_start:row_end]
                ],
                "previous_tokens": previous,
                "following_tokens": following,
            })

    return {
        "glyph": "U+10642",
        "conventional_catalogue_label": "AB81 / KU",
        "document_records_in_source": len(docs),
        "AB81_sign_occurrences": sum(site_counts.values()),
        "document_records_with_AB81": len(docs_with_glyph),
        "physical_objects_after_face_join": len(objects_with_glyph),
        "positions_after_ignoring_loss_mark": dict(position_counts),
        "transliteration_label_counts": dict(label_counts),
        "site_occurrence_counts": dict(site_counts),
        "support_occurrence_counts": dict(support_counts),
        "source_transcription_status_counts_by_AB81_sign": dict(source_status_counts),
        "support_by_source_transcription_status": dict(support_source_status_counts),
        "support_document_counts": {
            support: len(ids) for support, ids in docs_by_support.items()
        },
        "conventional_KU_label": {
            "token_occurrences": label_counts.get("KU", 0),
            "raw_exact_single_glyph_token_count": raw_exact_single_glyph,
            "single_glyph_after_ignoring_loss_mark": visible_single_glyph,
            "support_counts": dict(ku_label_support),
            "source_transcription_status_counts": dict(ku_source_status_counts),
            "support_by_source_transcription_status": dict(ku_support_source_status_counts),
        },
        "KU_RO_control": {
            "token_occurrences": label_counts.get("KU-RO", 0),
            "site_counts": dict(ku_ro_sites),
            "scribe_counts": dict(ku_ro_scribes),
            "source_transcription_status_counts": dict(ku_ro_source_status_counts),
            "all_have_nonempty_source_transcription": (
                ku_ro_source_status_counts.get("empty", 0) == 0
            ),
            "all_occurrences_use_AB81_plus_AB02_after_ignoring_loss_marks": all(
                [
                    code for code in item["raw_codepoints"]
                    if code != "U+1076B"
                ] == ["U+10642", "U+10601"]
                for item in occurrences if item["transliteration_label"] == "KU-RO"
            ),
        },
        "empty_transliteration_labels_with_AB81": empty_transliteration_labels,
        "alignment_warnings": alignment_warnings,
        "occurrences": occurrences,
        "interpretive_limits": [
            "U+10642 is counted as a written sign shape; no phonetic value is inferred by this scan.",
            "AB81 is conventionally transliterated KU because of its graphic comparison with Linear B, but Palmer 1995 and Del Freo, Nosch & Rougemont 2010 explicitly caution that its Linear A phonetic value is not established with confidence.",
            "A token labelled KU by the source is a transcription convention, not independent proof of the sound /ku/.",
            "The concentration of one-sign KU labels on nodules must not be converted automatically into a phonetic syllable or a word.",
            "Counts are based on the pinned digital transcription and are not a fresh facsimile collation."
        ],
    }


def audit_source(source_data: bytes) -> dict[str, Any]:
    """Verify the exact pinned source and audit AB81 glyph occurrences."""
    provenance = verify_source(source_data)
    docs, duplicates = parse_inscriptions_map(source_data.decode("utf-8"))
    result = audit_ab81(docs)
    result["source"] = provenance
    result["duplicate_record_keys"] = duplicates
    return result


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", type=Path, required=True)
    parser.add_argument("--output", type=Path, default=Path("results/ab81-phonetic-value-audit.json"))
    args = parser.parse_args(argv)
    try:
        result = audit_source(args.source.read_bytes())
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(
            json.dumps(result, ensure_ascii=False, indent=2) + "\n",
            encoding="utf-8",
        )
    except (OSError, ValueError, KeyError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1

    print(json.dumps({
        "documents": result["document_records_in_source"],
        "AB81_occurrences": result["AB81_sign_occurrences"],
        "documents_with_AB81": result["document_records_with_AB81"],
        "transliteration_KU": result["conventional_KU_label"]["token_occurrences"],
        "KU_RO": result["KU_RO_control"]["token_occurrences"],
        "output": str(args.output),
    }, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
