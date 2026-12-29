import json
from pathlib import Path


def load_ab37_role_census():
    project_root = Path(__file__).resolve().parents[1]
    path = project_root / "results" / "ab37-sigla-role-census-2026-12-29.json"
    return json.loads(path.read_text(encoding="utf-8"))


def test_ab37_role_census_matches_frozen_sigla_counts():
    data = load_ab37_role_census()
    objects = data["objects"]

    assert len(objects) == 61
    assert sum(len(item["positions"]) for item in objects) == 81

    observed = {}
    for item in objects:
        observed[item["role"]] = observed.get(item["role"], 0) + len(item["positions"])

    assert observed == {"syllabogram": 78, "logogram": 3}
    assert all(item["certainty"] == "certain" for item in objects)


def test_za12_recto_verso_is_one_physical_object_cluster():
    data = load_ab37_role_census()
    za12 = [
        item for item in data["objects"]
        if item.get("physical_object_group") == "ZA12 recto/verso tablet"
    ]

    assert {(item["document"], item["surface"]) for item in za12} == {
        ("ZA12a", "recto"),
        ("ZA12b", "verso"),
    }
    assert all(item["role"] == "logogram" for item in za12)
    assert sum(len(item["positions"]) for item in za12) == 2


def test_ab37_census_does_not_claim_logogram_gloss():
    data = load_ab37_role_census()
    caution_text = " ".join(data["interpretations"]["cautions"]).lower()

    assert "not proof" in caution_text
    assert "candidate/speculative" in " ".join(data["interpretations"]["logogram_contexts"]).lower()
