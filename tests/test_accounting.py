from fractions import Fraction

from linear_a_lab.accounting import (
    fraction_value,
    quantity_blocks,
    raw_integer,
    read_quantity,
    score_blocks,
)


def _aegean_integer(value: int) -> str:
    chars = []
    position = 0
    while value:
        digit = value % 10
        value //= 10
        if digit:
            chars.append(chr(0x10107 + (digit - 1) + 9 * position))
        position += 1
    return "".join(chars)


def test_aegean_integer_decoder_and_exact_fraction():
    assert raw_integer(_aegean_integer(45)) == 45
    assert fraction_value("¹⁄₂") == Fraction(1, 2)
    quantity = read_quantity([
        {"label": "45", "raw": _aegean_integer(45)},
        {"label": "¹⁄₂", "raw": chr(0x10740)},
    ])
    assert quantity == (Fraction(91, 2), True)


def test_fractional_ku_ro_sum_is_exact():
    docs = {
        "HT104": {
            "site": "Haghia Triada",
            "support": "Tablet",
            "scribe": "HT Scribe 5",
            "transliteratedWords": [
                "DA-KU-SE-NE-TI", "45", "¹⁄₂", "\n",
                "I-DU-TI", "20", "¹⁄₂", "\n",
                "PA-DA-SU-TI", "29", "\n",
                "KU-RO", "95", "\n",
            ],
            "words": [
                chr(0x10600), _aegean_integer(45), chr(0x10740), "\n",
                chr(0x10601), _aegean_integer(20), chr(0x10740), "\n",
                chr(0x10602), _aegean_integer(29), "\n",
                chr(0x10603), _aegean_integer(95), "\n",
            ],
        }
    }
    blocks, summary, _ = quantity_blocks(docs)
    assert summary["eligible_rows"] == 4
    assert summary["eligible_fractional_rows"] == 2
    observed, matches = score_blocks(blocks)
    assert observed == {"KU-RO": 1}
    assert matches[0]["terms"] == ["45+1/2", "20+1/2", "29"]
    assert matches[0]["total"] == "95"


def test_visible_number_followed_by_terminal_break_is_reported_separately():
    from linear_a_lab.accounting import terminal_break_quantity_positions

    loss = chr(0x1076B)
    kuro = chr(0x10642) + chr(0x10601)
    kiro = chr(0x10638) + chr(0x10601)
    ki = chr(0x10638)
    docs = {
        "HT123+124a": {
            "site": "Haghia Triada",
            "support": "Tablet",
            "scribe": "HT Scribe 6",
            "transliteratedWords": ["KI-RO", "6", "\n"],
            "words": [kiro, _aegean_integer(6) + loss, "\n"],
        },
        "HT123+124b": {
            "site": "Haghia Triada",
            "support": "Tablet",
            "scribe": "HT Scribe 6",
            "transliteratedWords": ["KU-RO", "20", "\n", "KI-RO", "5", "\n"],
            "words": [kuro, _aegean_integer(20), "\n", kiro, _aegean_integer(5) + loss, "\n"],
        },
        "HT118": {
            "site": "Haghia Triada",
            "support": "Tablet",
            "scribe": "HT Scribe 3",
            "transliteratedWords": ["KU-RO", "30", "\n", "KI", "15", "\n"],
            "words": [kuro, _aegean_integer(30), "\n", ki, _aegean_integer(15) + loss, "\n"],
        },
    }
    positions = terminal_break_quantity_positions(docs, "KI-RO")
    assert {row["document"] for row in positions} == {"HT123+124a", "HT123+124b"}
    assert {row["visible_quantity"] for row in positions} == {5, 6}
    assert "HT118" not in {row["document"] for row in positions}


def test_single_ki_usage_audit_distinguishes_direct_intervening_and_non_numeric_contexts():
    from linear_a_lab.accounting import audit_single_ki_usage

    ki = chr(0x10638)
    extra_sign = chr(0x10600)
    docs = {
        "D1": {
            "site": "Haghia Triada",
            "support": "Tablet",
            "transliteratedWords": ["KI", "3", "\n", "KI-RO", "5", "\n"],
            "words": [ki, _aegean_integer(3), "\n", ki + chr(0x10601), _aegean_integer(5), "\n"],
        },
        "D2": {
            "site": "Khania",
            "support": "Tablet",
            "transliteratedWords": ["KI", "*334", "4", "\n"],
            "words": [ki, extra_sign, _aegean_integer(4), "\n"],
        },
        "D3": {
            "site": "Zakros",
            "support": "Clay vessel",
            "transliteratedWords": ["KI", "\n"],
            "words": [ki, "\n"],
        },
    }
    result = audit_single_ki_usage(docs)
    assert result["single_KI_occurrences"] == 3
    assert result["counts_by_context"] == {
        "immediate_quantity": 1,
        "quantity_after_intervening_sign": 1,
        "no_quantity_in_same_row": 1,
    }
    first = next(row for row in result["occurrences"] if row["document"] == "D1")
    assert first["record_also_contains_full_KI_RO"] is True


def test_kiro_context_audit_separates_exact_te_from_final_te_words():
    from linear_a_lab.accounting import audit_kiro_document_contexts

    base = {
        "support": "Tablet",
        "site": "Haghia Triada",
        "words": [],
    }
    docs = {
        "HT1": {
            **base,
            "transliteratedWords": ["KI-RO", "197", "\n"],
            "words": [chr(0x10638) + chr(0x10601), _aegean_integer(197), "\n"],
        },
        "HT30": {
            **base,
            "transliteratedWords": ["SA-RA₂", "KI-RO", "CYP", "8", "\n"],
            "words": [chr(0x10600), chr(0x10638) + chr(0x10601), chr(0x10601), _aegean_integer(8), "\n"],
        },
        "HT94b": {
            **base,
            "transliteratedWords": ["KI-RO", "DE-ME-TE", "1", "KU-RO", "5", "\n"],
            "words": [chr(0x10638) + chr(0x10601), chr(0x10600), _aegean_integer(1),
                      chr(0x10642) + chr(0x10601), _aegean_integer(5), "\n"],
        },
    }
    result = audit_kiro_document_contexts(docs)
    assert result["raw_full_KI_RO_tokens"] == 3
    assert result["excluding_HT1"]["full_KI_RO_tokens"] == 2
    assert result["excluding_HT1"]["objects_after_face_join"] == 2
    assert result["cooccurrence"]["exact_TE_documents"] == []
    assert result["cooccurrence"]["final_TE_word_documents"] == ["HT94b"]
    assert result["cooccurrence"]["SA_RA2_documents"] == ["HT30"]
    assert result["cooccurrence"]["KU_RO_documents"] == ["HT94b"]


def test_kiro_unit_rosters_close_against_kuro_headcount():
    from linear_a_lab.accounting import audit_kiro_unit_rosters

    kiro = chr(0x10638) + chr(0x10601)
    kuro = chr(0x10642) + chr(0x10601)
    docs = {
        "HT88": {
            "site": "Haghia Triada",
            "scribe": "HT Scribe 7",
            "transliteratedWords": [
                "KI-RO", "\n",
                "KU-PA3-PA3", "1", "\n",
                "KA-JU", "1", "\n",
                "KU-PA3-NU", "1", "\n",
                "PA-JA-RE", "1", "\n",
                "SA-MA-RO", "1", "\n",
                "DA-TA-RE", "1", "\n",
                "KU-RO", "6", "\n",
            ],
            "words": [
                kiro, "\n",
                chr(0x10600), _aegean_integer(1), "\n",
                chr(0x10601), _aegean_integer(1), "\n",
                chr(0x10602), _aegean_integer(1), "\n",
                chr(0x10603), _aegean_integer(1), "\n",
                chr(0x10604), _aegean_integer(1), "\n",
                chr(0x10605), _aegean_integer(1), "\n",
                kuro, _aegean_integer(6), "\n",
            ],
        }
    }
    result = audit_kiro_unit_rosters(docs)
    assert len(result["exact_unit_roster_closures"]) == 1
    row = result["exact_unit_roster_closures"][0]
    assert row["entry_count"] == 6
    assert row["KU_RO_total"] == 6
    assert row["count_equals_total"] is True


def test_ht123_cash_cash_differential_model_reproduces_table_8_exactly():
    from fractions import Fraction
    from linear_a_lab.ht123 import cash_cash_ht123_model

    result = cash_cash_ht123_model()
    assert [row["calculated_kiro"] for row in result["rows"]] == [
        Fraction(29, 20), Fraction(41, 20), Fraction(3, 4), Fraction(3, 4)
    ]
    assert result["all_rows_match"] is True
    assert result["calculated_total"] == Fraction(5)
    assert result["total_matches"] is True
    assert all(row["positive_difference"] for row in result["rows"])


def test_ht123_literal_kiro_sum_exposes_reading_sensitivity():
    from fractions import Fraction
    from linear_a_lab.ht123 import literal_kiro_column_sensitivity

    result = literal_kiro_column_sensitivity()
    assert result["solved_X_if_total_is_6"] == Fraction(7, 4)
    assert result["solved_X_if_total_is_5"] == Fraction(5, 4)
    assert result["solved_X_if_second_entry_is_2_plus_X_and_total_6"] == Fraction(3, 4)
