from __future__ import annotations

import argparse
import json
from pathlib import Path


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate and score a mobile product review JSON")
    parser.add_argument("review", help="Path to review JSON based on assets/mobile-review.json")
    args = parser.parse_args()

    skill_root = Path(__file__).resolve().parents[1]
    scorecard = json.loads((skill_root / "assets/mobile-product-quality-scorecard.json").read_text(encoding="utf-8"))
    review = json.loads(Path(args.review).read_text(encoding="utf-8"))

    errors: list[str] = []
    hard = review.get("hard_gates", {})
    failed = [gate for gate in scorecard["hard_gates"] if hard.get(gate) is not True]

    categories = {item["id"]: item for item in scorecard["categories"]}
    scores = review.get("scores", {})
    total = 0
    weak: list[str] = []
    for category_id, category in categories.items():
        value = scores.get(category_id)
        if not isinstance(value, (int, float)):
            errors.append(f"Missing numeric score: {category_id}")
            continue
        if value < 0 or value > category["points"]:
            errors.append(f"Score out of range for {category_id}: {value}")
            continue
        total += value
        if value < category["points"] * scorecard["minimum_category_ratio"]:
            weak.append(category_id)

    if not review.get("evidence"):
        errors.append("Evidence list is empty")

    effective = min(total, scorecard["hard_gate_failure_caps_score_at"]) if failed else total
    print(f"Raw score: {total}/100")
    print(f"Effective score: {effective}/100")
    print(f"Target: {scorecard['target_score']}/100")
    print(f"Failed hard gates: {', '.join(failed) if failed else 'none'}")
    print(f"Weak categories: {', '.join(weak) if weak else 'none'}")

    if errors:
        print("Validation errors:")
        for error in errors:
            print(f"- {error}")
        return 2

    if failed or weak or effective < scorecard["target_score"]:
        print("Result: not ready")
        return 1

    print("Result: quality target met")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
