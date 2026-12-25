"""Общие с Android контрольные примеры снимков КБЖУ (без личных данных)."""
import json
import math
from pathlib import Path

from app.nutrition import ZERO, item_nutrients


def test_shared_meal_snapshots():
    path = Path(__file__).resolve().parents[2] / "shared" / "meal-snapshot-cases.json"
    cases = json.loads(path.read_text(encoding="utf-8"))["cases"]
    assert cases
    for case in cases:
        total = ZERO
        for item in case["items"]:
            if not item["deleted"]:
                total += item_nutrients(item, {}, {}, {})
        for key, value in case["expected"].items():
            assert math.isclose(getattr(total, key), value, abs_tol=1e-9), (case["name"], key)
