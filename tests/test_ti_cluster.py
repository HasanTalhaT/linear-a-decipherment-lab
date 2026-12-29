from linear_a_lab.ti_cluster import audit_ti_final_tokens


def test_final_ti_scan_counts_forms_without_claiming_morphemes():
    documents = {
        "HT104": {
            "site": "Haghia Triada",
            "support": "Tablet",
            "scribe": "HT Scribe 5",
            "transliteratedWords": [
                "DA-KU-SE-NE-TI", "45", "\\n", "I-DU-TI", "20", "\\n",
                "PA-DA-SU-TI", "29",
            ],
            "words": ["a", "b", "\\n", "c", "d", "\\n", "e", "f"],
        },
        "HT103": {
            "site": "Haghia Triada",
            "support": "Tablet",
            "transliteratedWords": ["DA-KU-SE-NE", "1"],
            "words": ["a", "b"],
        },
    }
    result = audit_ti_final_tokens(documents)
    assert result["summary"]["final_ti_token_occurrences"] == 3
    assert result["summary"]["distinct_final_ti_forms"] == 3
    assert result["summary"]["HT104_forms"] == [
        "DA-KU-SE-NE-TI", "I-DU-TI", "PA-DA-SU-TI"
    ]
    assert result["summary"]["HT103_occurrences"] == 0
    assert result["analysis_policy"]["morphological_segmentation_assumed"] is False
