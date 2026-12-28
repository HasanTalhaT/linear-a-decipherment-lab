import json

from linear_a_lab.pa3_audit import audit_pa3_tokens


def test_pa3_exact_tokens_are_separated_from_composites_and_pa_control():
    documents = {
        "HT1": {
            "site": "Haghia Triada",
            "support": "Tablet",
            "scribe": "S1",
            "transliteratedWords": [
                "PA₃", "\n", "PA₃-KA-RA-TI", "PA", "GRA-PA₃"
            ],
        },
        "ARKH1b": {
            "site": "Arkhalkhori",
            "support": "Tablet",
            "scribe": "S2",
            "transliteratedWords": ["PA3", "\n", "A-PA3-DI", "PA"],
        },
    }

    result = audit_pa3_tokens(documents)
    summary = result["summary"]

    assert summary["document_records"] == 2
    assert summary["pa3_containing_tokens"] == 5
    assert summary["pa3_exact_tokens"] == 2
    assert summary["pa3_composite_tokens"] == 3
    assert summary["pa3_composite_document_records"] == 2
    assert summary["pa_exact_control_tokens"] == 2
    assert summary["pa_exact_control_document_records"] == 2
    assert result["exact_pa3_occurrences"][0]["row"] == ["PA3"]
    assert all("PA" not in item["token"] or item["token"] == "PA"
               for item in result["pa_control_occurrences"])


def test_pa3_scan_does_not_use_gloss_fields():
    documents = {
        "DOC": {
            "site": "Test site",
            "transliteratedWords": ["PA₃", "PA₃-X"],
            "translatedWords": ["invented translation"],
            "gloss": "invented gloss",
        }
    }
    result = audit_pa3_tokens(documents)
    assert result["summary"]["pa3_exact_tokens"] == 1
    assert result["summary"]["pa3_composite_tokens"] == 1
    assert result["analysis_policy"]["glosses_and_translations_used"] is False
