from __future__ import annotations

import json
import re
import sys
from pathlib import Path

skill_root = Path(__file__).resolve().parents[1]
repo_root = skill_root.parents[1]
errors: list[str] = []

skill_file = skill_root / "SKILL.md"
text = skill_file.read_text(encoding="utf-8")

if not text.startswith("---\n"):
    errors.append("SKILL.md must start with YAML frontmatter")
parts = text.split("---", 2)
frontmatter = parts[1] if len(parts) > 2 else ""
name_match = re.search(r"^name:\s*(.+)$", frontmatter, re.MULTILINE)
description_match = re.search(r"^description:\s*>-\s*\n(?P<body>(?:\s{2,}.+\n?)+)", frontmatter, re.MULTILINE)
version_match = re.search(r"^\s*version:\s*[\"']?([^\"'\n]+)", frontmatter, re.MULTILINE)

if not name_match or name_match.group(1).strip() != skill_root.name:
    errors.append("frontmatter name must match the skill directory")
if not version_match or version_match.group(1).strip() != "2.0.1":
    errors.append("frontmatter metadata.version must be 2.0.1")
if len(text.splitlines()) > 500:
    errors.append("SKILL.md exceeds the recommended 500-line limit")
if description_match:
    description = " ".join(line.strip() for line in description_match.group("body").splitlines())
    if len(description) > 1024:
        errors.append("frontmatter description exceeds 1024 characters")
else:
    errors.append("could not parse folded description")

for rel in re.findall(r"\[[^\]]+\]\(([^)]+)\)", text):
    if rel.startswith(("http://", "https://", "#")):
        continue
    if not (skill_root / rel).exists():
        errors.append(f"missing SKILL.md reference: {rel}")

required = [
    "references/core-principles.md",
    "references/mobile-product-strategy.md",
    "references/information-hierarchy.md",
    "references/content-ordering.md",
    "references/tables-dense-data.md",
    "references/mobile-quality-gates.md",
    "references/visual-craft.md",
    "references/verification.md",
    "assets/viewport-test-matrix.json",
    "assets/playwright-responsive.spec.ts",
    "assets/mobile-product-quality-scorecard.json",
    "assets/mobile-product-brief.md",
    "assets/mobile-table-decision.md",
    "scripts/score_mobile_review.py",
]
for rel in required:
    if not (skill_root / rel).exists():
        errors.append(f"missing required file: {rel}")

registry_path = repo_root / "governance" / "rule-registry.json"
try:
    registry = json.loads(registry_path.read_text(encoding="utf-8"))
    rules = registry["rules"]
    ids = [rule["id"] for rule in rules]
    if len(ids) != len(set(ids)):
        errors.append("duplicate rule IDs")
    if registry.get("rule_count") != len(rules):
        errors.append("rule_count does not match rules array")
    if len(rules) < 110:
        errors.append("v2 requires at least 110 governed rules")
    for rule in rules:
        if not re.fullmatch(r"mr\.[a-z0-9.-]+", rule.get("id", "")):
            errors.append(f"invalid rule id: {rule.get('id')}")
        source = repo_root / rule.get("source", "")
        if not source.exists():
            errors.append(f"missing rule source: {rule.get('source')}")
        if rule.get("level") not in {"must", "must-not", "should"}:
            errors.append(f"invalid level for {rule.get('id')}")
        if len(rule.get("verification", "").strip()) < 20:
            errors.append(f"weak verification for {rule.get('id')}")
except Exception as exc:
    errors.append(f"invalid rule registry: {exc}")
    rules = []

try:
    scorecard = json.loads((skill_root / "assets/mobile-product-quality-scorecard.json").read_text(encoding="utf-8"))
    if sum(item["points"] for item in scorecard["categories"]) != 100:
        errors.append("quality scorecard must total 100 points")
    if len(scorecard.get("hard_gates", [])) < 8:
        errors.append("quality scorecard needs at least 8 hard gates")
except Exception as exc:
    errors.append(f"invalid quality scorecard: {exc}")

try:
    triggers = json.loads((repo_root / "tooling/evals/trigger-cases.json").read_text(encoding="utf-8"))
    positives = sum(1 for case in triggers if case.get("should_trigger") is True)
    negatives = sum(1 for case in triggers if case.get("should_trigger") is False)
    if positives < 8 or negatives < 8:
        errors.append("trigger cases need at least 8 positive and 8 negative examples")
except Exception as exc:
    errors.append(f"invalid trigger cases: {exc}")
    positives = negatives = 0

try:
    apps = json.loads((repo_root / "tooling/evals/application-cases.json").read_text(encoding="utf-8"))
    if len(apps) < 18:
        errors.append("v2 application cases need at least 18 scenarios")
    for case in apps:
        if not case.get("must_include") or not case.get("must_avoid"):
            errors.append(f"incomplete application case: {case.get('id')}")
except Exception as exc:
    errors.append(f"invalid application cases: {exc}")
    apps = []

for md in repo_root.rglob("*.md"):
    md_text = md.read_text(encoding="utf-8")
    for rel in re.findall(r"\[[^\]]+\]\(([^)]+)\)", md_text):
        if rel.startswith(("http://", "https://", "mailto:", "#")):
            continue
        target = (md.parent / rel.split("#", 1)[0]).resolve()
        if not target.exists():
            errors.append(f"broken markdown link in {md.relative_to(repo_root)}: {rel}")

if errors:
    print("Validation failed:")
    for error in errors:
        print(f"- {error}")
    sys.exit(1)

print("Validation passed")
print(f"Skill: {skill_root.name}")
print(f"Files: {sum(1 for p in repo_root.rglob('*') if p.is_file())}")
print(f"Rules: {len(rules)}")
print(f"Trigger cases: {positives} positive / {negatives} negative")
print(f"Application cases: {len(apps)}")
print("Quality scorecard: 100 points")
