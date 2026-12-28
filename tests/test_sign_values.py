from __future__ import annotations

import os
from pathlib import Path

import pytest

from linear_a_lab.sign_values import AB81_GLYPH, LOSS_MARK, audit_ab81


def test_ab81_audit_counts_glyph_shape_without_assigning_ku_sound():
    docs = {
        "HT10": {
            "site": "Haghia Triada",
            "support": "Tablet",
            "scribe": "Scribe A",
            "transcription": AB81_GLYPH + chr(0x10601) + " " + AB81_GLYPH + chr(0x10633),
            "words": [
                AB81_GLYPH,
                AB81_GLYPH + chr(0x10601),
                chr(0x10607) + AB81_GLYPH + chr(0x10633),
                AB81_GLYPH + LOSS_MARK,
                "\n",
            ],
            "transliteratedWords": [
                "KU",
                "KU-RO",
                "A-KU-TA",
                "KU",
                "\n",
            ],
        },
        "HTWa1": {
            "site": "Haghia Triada",
            "support": "Nodule",
            "scribe": "Wa Scribe 1",
            "words": [AB81_GLYPH, "\n"],
            "transliteratedWords": ["KU", "\n"],
        },
    }

    result = audit_ab81(docs)
    assert result["AB81_sign_occurrences"] == 5
    assert result["document_records_with_AB81"] == 2
    assert result["physical_objects_after_face_join"] == 2
    assert result["positions_after_ignoring_loss_mark"] == {
        "whole_token": 3,
        "initial": 1,
        "medial": 1,
    }
    assert result["transliteration_label_counts"]["KU"] == 3
    assert result["transliteration_label_counts"]["KU-RO"] == 1
    assert result["KU_RO_control"]["all_occurrences_use_AB81_plus_AB02_after_ignoring_loss_marks"] is True
    assert result["conventional_KU_label"]["raw_exact_single_glyph_token_count"] == 2
    assert result["conventional_KU_label"]["single_glyph_after_ignoring_loss_mark"] == 3
    assert result["conventional_KU_label"]["support_counts"] == {
        "Tablet": 2,
        "Nodule": 1,
    }
    assert result["conventional_KU_label"]["source_transcription_status_counts"] == {
        "empty": 1,
        "nonempty_without_superscript_markers": 2,
    }
    assert result["KU_RO_control"]["source_transcription_status_counts"] == {
        "nonempty_without_superscript_markers": 1,
    }


def test_pinned_full_corpus_ab81_sign_audit():
    source_path = os.environ.get("LINEAR_A_SOURCE_PATH")
    if not source_path:
        pytest.skip("Set LINEAR_A_SOURCE_PATH to the pinned upstream corpus for the AB81 full-corpus test.")

    from linear_a_lab.sign_values import audit_source

    result = audit_source(Path(source_path).read_bytes())
    assert result["document_records_in_source"] == 1721
    assert result["AB81_sign_occurrences"] == 308
    assert result["document_records_with_AB81"] == 265
    assert result["physical_objects_after_face_join"] == 248
    assert result["positions_after_ignoring_loss_mark"] == {
        "whole_token": 171,
        "initial": 89,
        "medial": 34,
        "final": 14,
    }
    assert result["conventional_KU_label"]["token_occurrences"] == 170
    assert result["conventional_KU_label"]["raw_exact_single_glyph_token_count"] == 158
    assert result["conventional_KU_label"]["single_glyph_after_ignoring_loss_mark"] == 171
    assert result["conventional_KU_label"]["support_counts"] == {
        "Tablet": 16,
        "Nodule": 152,
        "4-sided bar": 1,
        "Roundel": 1,
    }
    assert result["conventional_KU_label"]["source_transcription_status_counts"] == {
        "empty": 150,
        "nonempty_with_superscript_markers": 1,
        "nonempty_without_superscript_markers": 19,
    }
    assert result["conventional_KU_label"]["support_by_source_transcription_status"] == {
        "Tablet|nonempty_without_superscript_markers": 16,
        "Nodule|empty": 150,
        "Nodule|nonempty_with_superscript_markers": 1,
        "Nodule|nonempty_without_superscript_markers": 1,
        "4-sided bar|nonempty_without_superscript_markers": 1,
        "Roundel|nonempty_without_superscript_markers": 1,
    }
    assert result["source_transcription_status_counts_by_AB81_sign"] == {
        "empty": 150,
        "nonempty_with_superscript_markers": 1,
        "nonempty_without_superscript_markers": 157,
    }
    assert result["KU_RO_control"]["token_occurrences"] == 37
    assert result["KU_RO_control"]["source_transcription_status_counts"] == {
        "nonempty_without_superscript_markers": 37,
    }
    assert result["KU_RO_control"]["all_have_nonempty_source_transcription"] is True
    assert result["KU_RO_control"]["all_occurrences_use_AB81_plus_AB02_after_ignoring_loss_marks"] is True
    assert result["site_occurrence_counts"]["Haghia Triada"] == 262
    assert result["site_occurrence_counts"]["Zakros"] == 15
    assert result["site_occurrence_counts"]["Khania"] == 8


def test_ab81_audit_counts_raw_sign_without_transliteration_labels():
    result = audit_ab81({
        "KNZg57b": {
            "site": "Knossos",
            "support": "ivory object",
            "scribe": "",
            "words": [AB81_GLYPH],
            "transliteratedWords": [],
        }
    })
    assert result["AB81_sign_occurrences"] == 1
    assert result["document_records_with_AB81"] == 1
    assert result["conventional_KU_label"]["raw_exact_single_glyph_token_count"] == 1
    assert result["conventional_KU_label"]["single_glyph_after_ignoring_loss_mark"] == 1
    assert result["empty_transliteration_labels_with_AB81"] == 1
    assert result["transliteration_label_counts"][""] == 1


def test_ab81_source_transcription_status_is_separate_from_derived_ku_label():
    docs = {
        "HTtablet": {
            "site": "Haghia Triada",
            "support": "Tablet",
            "transcription": AB81_GLYPH,
            "words": [AB81_GLYPH],
            "transliteratedWords": ["KU"],
        },
        "HTWaEmpty": {
            "site": "Haghia Triada",
            "support": "Nodule",
            "transcription": "",
            "words": [AB81_GLYPH],
            "transliteratedWords": ["KU"],
        },
        "HTWaGroup": {
            "site": "Haghia Triada",
            "support": "Nodule",
            "transcription": AB81_GLYPH + "¹⁴⁹⁰",
            "words": [AB81_GLYPH],
            "transliteratedWords": ["KU"],
        },
    }
    result = audit_ab81(docs)
    assert result["conventional_KU_label"]["token_occurrences"] == 3
    assert result["conventional_KU_label"]["source_transcription_status_counts"] == {
        "nonempty_without_superscript_markers": 1,
        "empty": 1,
        "nonempty_with_superscript_markers": 1,
    }
