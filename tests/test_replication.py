import json

from linear_a_lab.replication import (
    audit_a301,
    hypergeom_distribution,
    m2_ending_test,
    parse_inscriptions_map,
    word_flags,
)


def test_parse_map_data_without_evaluating_javascript():
    source = '''var inscriptions = new Map([
      ["DOC1", {"words": ["𐘇", "\\u{10600}"], "transliteratedWords": ["A", "TA"]}],
      ["DOC2", {"words": ["𐘈"], "transliteratedWords": ["TE"]}],
    ]);'''
    docs, duplicates = parse_inscriptions_map(source)
    assert list(docs) == ["DOC1", "DOC2"]
    assert docs["DOC1"]["transliteratedWords"] == ["A", "TA"]
    assert duplicates == []


def test_duplicate_map_key_uses_last_value_and_records_duplicate():
    source = '''var inscriptions = new Map([
      ["DOC1", {"words": ["𐘇"], "transliteratedWords": ["A"]}],
      ["DOC1", {"words": ["𐘈"], "transliteratedWords": ["E"]}],
    ]);'''
    docs, duplicates = parse_inscriptions_map(source)
    assert docs["DOC1"]["transliteratedWords"] == ["E"]
    assert len(duplicates) == 1
    assert duplicates[0]["document"] == "DOC1"
    assert duplicates[0]["identical"] is False


def test_hypergeometric_distribution_matches_exact_small_case():
    values = hypergeom_distribution(population=4, successes=2, draws=2)
    assert values == [1 / 6, 4 / 6, 1 / 6]


def test_m2_returns_holm_adjusted_ending_rows():
    result = m2_ending_test(["A-TE", "KU-TE", "A-TA", "KU-TA", "JA-TI", "PA-TI"])
    assert result["types"] == 6
    assert result["tested_signs"] >= 4
    assert all(0 <= row["p"] <= 1 for row in result["tests"])
    assert all(0 <= row["holm_p"] <= 1 for row in result["tests"])


def test_a301_audit_separates_standalone_and_embedded():
    docs = {
        "N1": {
            "support": "Nodule",
            "site": "Haghia Triada",
            "words": ["𐙕"],
            "transliteratedWords": ["*301"],
        },
        "V1": {
            "support": "Stone vessel",
            "site": "Iouktas",
            "words": ["𐘇𐙕𐘮"],
            "transliteratedWords": ["A-*301-WA"],
        },
    }
    result = audit_a301(docs)
    assert result["all"]["tokens"] == 2
    assert result["standalone"]["tokens"] == 1
    assert result["embedded"]["tokens"] == 1
    assert result["standalone"]["by_support"]["Nodule"]["tokens"] == 1
    assert result["embedded"]["by_support"]["Stone vessel"]["tokens"] == 1


def test_flags_do_not_assign_a_phonetic_value():
    flags = word_flags("*301", "𐙕")
    assert flags == []
    assert "raw_not_only_linear_a_signs" in word_flags("*301", "𐝫𐙕")


def test_candidate_suffix_pairs_are_reported_without_claiming_morphology():
    from linear_a_lab.replication import candidate_suffix_pairs

    unflagged = {
        "DA-KU-SE-NE": [
            {"document": "HT103", "object": "HT103", "scribe": "Scribe 5"}
        ],
        "DA-KU-SE-NE-TI": [
            {"document": "HT104", "object": "HT104", "scribe": "Scribe 5"}
        ],
    }
    result = candidate_suffix_pairs(unflagged)
    assert result["candidate_pair_count"] == 1
    pair = result["pairs"][0]
    assert pair["base"] == "DA-KU-SE-NE"
    assert pair["extended"] == "DA-KU-SE-NE-TI"
    assert pair["same_objects"] == []
    assert pair["same_scribes"] == ["Scribe 5"]
    assert "do not prove" in result["interpretive_caution"]


def test_candidate_token_audit_normalizes_subscripts_and_joins_faces():
    from linear_a_lab.lexical_candidates import audit_candidate_tokens

    docs = {
        "HT30": {
            "site": "Haghia Triada",
            "support": "Tablet",
            "scribe": "S1",
            "transliteratedWords": ["SA-RA₂", "CYP", "8", "\\n", "KI-RO", "1", "\\n"],
        },
        "HT30b": {
            "site": "Haghia Triada",
            "support": "Tablet",
            "scribe": "S1",
            "transliteratedWords": ["KU-RO", "6", "\\n"],
        },
        "TY3b": {
            "site": "Tylissos",
            "support": "Tablet",
            "transliteratedWords": ["KI-RI-SI", "OLE+MI", "6", "\\n"],
        },
        "HT97a": {
            "site": "Haghia Triada",
            "support": "Tablet",
            "scribe": "HT Scribe 7",
            "transliteratedWords": ["PA-I-TO", "6", "\\n"],
        },
        "HT117a": {
            "site": "Haghia Triada",
            "support": "Tablet",
            "scribe": "HT Scribe 9",
            "transliteratedWords": ["KU-KU-DA-RA", "1", "\\n", "MA-KA-RI-TE", "\\n"],
        },
        "ZA15b": {
            "site": "Zakros",
            "support": "Tablet",
            "scribe": "ZA Scribe 5",
            "transliteratedWords": ["KA-DI", "𐄁", "VIN", "3", "\\n"],
        },
    }
    result = audit_candidate_tokens(docs)
    assert result["forms"]["SA-RA2"]["token_occurrences"] == 1
    assert result["forms"]["KI-RO"]["document_records"] == 1
    assert result["forms"]["KU-RO"]["physical_objects_after_face_join"] == 1
    assert result["forms"]["KI-RI-SI"]["sites"] == {"Tylissos": 1}
    assert result["forms"]["KI-RI-TA2"]["token_occurrences"] == 0
    assert result["forms"]["PA-I-TO"]["token_occurrences"] == 1
    assert result["forms"]["KU-KU-DA-RA"]["token_occurrences"] == 1
    assert result["forms"]["MA-KA-RI-TE"]["token_occurrences"] == 1
    assert result["forms"]["KA-DI"]["sites"] == {"Zakros": 1}
    assert result["forms"]["QA-PA3"]["token_occurrences"] == 0
    assert "Kvashilava_2021_extended_claims" in result["form_groups"]
    assert result["form_groups"]["Kvashilava_2021_extended_claims"] == [
        "PA-I-TO", "KU-KU-DA-RA", "MA-KA-RI-TE",
        "KA-TI", "KA-DI", "QA-PA3", "A-JA",
    ]
    assert result["form_groups"]["Kvashilava_2018_extended_claims"] == ["KU-TA"]


def test_candidate_audit_separates_exact_tokens_from_embedded_components():
    from linear_a_lab.lexical_candidates import audit_candidate_tokens

    docs = {
        "HT122b": {
            "site": "Haghia Triada",
            "support": "Tablet",
            "transliteratedWords": ["PO-TO-KU-RO", "97", "\\n"],
        },
        "HT31": {
            "site": "Haghia Triada",
            "support": "Tablet",
            "transliteratedWords": ["*815-QA-PA₃", "10", "\\n"],
        },
    }
    result = audit_candidate_tokens(docs)
    assert result["forms"]["KU-RO"]["token_occurrences"] == 0
    assert result["forms"]["KU-RO"]["embedded_component_occurrences"] == 1
    assert result["forms"]["KU-RO"]["embedded_in_composite_tokens"][0]["composite_token"] == "PO-TO-KU-RO"
    assert result["forms"]["QA-PA3"]["token_occurrences"] == 0
    assert result["forms"]["QA-PA3"]["embedded_component_occurrences"] == 1
    assert result["forms"]["QA-PA3"]["embedded_in_composite_tokens"][0]["composite_token"] == "*815-QA-PA3"
