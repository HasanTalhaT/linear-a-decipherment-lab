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
