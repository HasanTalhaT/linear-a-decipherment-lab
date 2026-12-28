"""Sensitivity analysis for competing HT 123 KI-RO accounting readings.

All calculations use exact Fractions. The output distinguishes:
(1) the literal GORILA/Explorer quantity sequence;
(2) the Cash & Cash (2012) differential model, which requires alternative
    readings in the KI-RO column and a correction of the final total 6 -> 5.
Neither scenario is treated as a decipherment.
"""
from __future__ import annotations

from fractions import Fraction
from typing import Any


def cash_cash_ht123_model() -> dict[str, Any]:
    """Reproduce Cash & Cash's Table 8 differential arithmetic exactly."""
    rows = [
        {
            "record": "HT123+124a.1",
            "olives": Fraction(31),
            "olives_expected": Fraction(30),
            "other": Fraction(33, 4),      # 8.25
            "other_expected": Fraction(7),
            "published_kiro": Fraction(29, 20),
        },
        {
            "record": "HT123+124a.2",
            "olives": Fraction(63, 2),     # 31.5
            "olives_expected": Fraction(30),
            "other": Fraction(35, 4),      # 8.75
            "other_expected": Fraction(7),
            "published_kiro": Fraction(41, 20),
        },
        {
            "record": "HT123+124a.3",
            "olives": Fraction(16),
            "olives_expected": Fraction(15),
            "other": Fraction(81, 20),     # 4.05
            "other_expected": Fraction(7, 2),
            "published_kiro": Fraction(3, 4),
        },
        {
            "record": "HT123+124a.4",
            "olives": Fraction(15),
            "olives_expected": Fraction(15),
            "other": Fraction(17, 4),      # 4.25
            "other_expected": Fraction(7, 2),
            "published_kiro": Fraction(3, 4),
        },
    ]
    checked = []
    for row in rows:
        # K = (O - V)/5 + (T - W), as proposed by Cash & Cash.
        calculated = (
            (row["olives"] - row["olives_expected"]) / 5
            + row["other"] - row["other_expected"]
        )
        checked.append({
            "record": row["record"],
            "calculated_kiro": calculated,
            "published_kiro": row["published_kiro"],
            "exact_match": calculated == row["published_kiro"],
            "positive_difference": calculated > 0,
        })

    olive_total = sum(row["olives"] for row in rows)
    other_total = sum(row["other"] for row in rows)
    calculated_total = (
        (olive_total - 90) / 5 + other_total - 21
    )
    return {
        "formula": "K = (O - V)/5 + (T - W)",
        "baseline_olives_by_rows": ["30", "30", "15", "15"],
        "baseline_other_by_rows": ["7", "7", "7/2", "7/2"],
        "rows": checked,
        "row_sum": sum(row["calculated_kiro"] for row in checked),
        "olive_total": olive_total,
        "other_total": other_total,
        "calculated_total": calculated_total,
        "reported_final_kiro_total": Fraction(5),
        "all_rows_match": all(row["exact_match"] for row in checked),
        "total_matches": calculated_total == 5,
        "assumptions": [
            "The second KI-RO entry is read as 2 + A (A = 1/20), not as X alone.",
            "The final HT123a KI-RO total is corrected from the visible GORILA reading 6[ to 5.",
            "The expected baselines 30/7 and half-baselines 15/3.5 are inferred by the model.",
            "The fraction values J=1/2, E=1/4, A=1/20, H=3/10 and X=9/20 are model choices.",
        ],
        "interpretation": (
            "Arithmetic reproduction of a published model. Positive residuals "
            "can be interpreted as surpluses under its chosen sign convention; "
            "the arithmetic does not prove that this is the ancient meaning."
        ),
    }


def literal_kiro_column_sensitivity() -> dict[str, Any]:
    """Solve the KI-RO sum under explicit alternative readings."""
    three_quarters = Fraction(3, 4)
    literal_total_six = (Fraction(6) - (1 + three_quarters + three_quarters)) / 2
    literal_total_five = (Fraction(5) - (1 + three_quarters + three_quarters)) / 2
    second_entry_two_plus_x = (
        Fraction(6) - (1 + 2 + three_quarters + three_quarters)
    ) / 2
    return {
        "literal_rows": ["1 + X", "X", "3/4", "3/4"],
        "literal_visible_total": "6[",
        "solved_X_if_total_is_6": literal_total_six,
        "solved_X_if_total_is_5": literal_total_five,
        "solved_X_if_second_entry_is_2_plus_X_and_total_6": second_entry_two_plus_x,
        "caution": (
            "A value greater than 1 conflicts with treating X as a simple "
            "proper fraction, so at least one reading/value/total assumption "
            "must be revised. The damaged tablet does not identify which one."
        ),
    }


def audit_ht123_scenarios() -> dict[str, Any]:
    cash = cash_cash_ht123_model()
    literal = literal_kiro_column_sensitivity()
    return {
        "cash_cash_differential_model": cash,
        "literal_sum_model": literal,
        "comparison": {
            "cash_model_requires_final_total_5": True,
            "literal_export_shows_final_total_6_followed_by_break": True,
            "both_models_depend_on_disputed_readings": True,
            "established_translation": None,
        },
    }
