"""Optional full-corpus regression test.

CI downloads the pinned upstream source into RUNNER_TEMP. Local runs can opt in
by setting LINEAR_A_SOURCE_PATH to the same source file.
"""
from __future__ import annotations

import os
from pathlib import Path

import pytest


def test_pinned_full_corpus_candidate_counts_and_embedded_sequences():
    source_path = os.environ.get("LINEAR_A_SOURCE_PATH")
    if not source_path:
        pytest.skip("Set LINEAR_A_SOURCE_PATH to the pinned upstream corpus to run full-corpus regression.")

    from linear_a_lab.lexical_candidates import audit_source

    result = audit_source(Path(source_path).read_bytes())
    assert result["document_records"] == 1721

    expected = {
        "KU-RO": (37, 34, 29),
        "KI-RO": (16, 12, 11),
        "PO-TO-KU-RO": (2, 2, 2),
        "PA-I-TO": (2, 2, 2),
        "KU-KU-DA-RA": (1, 1, 1),
        "MA-KA-RI-TE": (2, 2, 2),
        "KA-TI": (1, 1, 1),
        "KA-DI": (2, 2, 2),
        "QA-PA3": (0, 0, 0),
        "A-JA": (3, 3, 3),
        "KU-TA": (1, 1, 1),
        "KI-RI-SI": (1, 1, 1),
        "KI-RI-TA2": (2, 2, 2),
        "SA-RA2": (20, 20, 19),
    }
    for form, counts in expected.items():
        item = result["forms"][form]
        observed = (
            item["token_occurrences"],
            item["document_records"],
            item["physical_objects_after_face_join"],
        )
        assert observed == counts, f"{form}: expected {counts}, got {observed}"

    embedded = {
        "KU-RO": 2,
        "KI-RO": 1,
        "QA-PA3": 1,
        "A-JA": 2,
        "KU-TA": 1,
        "SA-RA2": 1,
    }
    for form, count in embedded.items():
        assert result["forms"][form]["embedded_component_occurrences"] == count

    qa = result["forms"]["QA-PA3"]["embedded_in_composite_tokens"]
    assert [(item["document"], item["composite_token"]) for item in qa] == [
        ("HT31", "*815-QA-PA3")
    ]
    assert qa[0]["row"] == ["*815-QA-PA3", "10"]
    kuro_parts = result["forms"]["KU-RO"]["embedded_in_composite_tokens"]
    assert {item["document"] for item in kuro_parts} == {"HT122b", "HT131b"}
    assert {item["composite_token"] for item in kuro_parts} == {"PO-TO-KU-RO"}
