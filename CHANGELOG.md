# Changelog

## 2.0.1 — 2026-08-04

- Cut audit false positives: `max-w-*` caps no longer flagged as fixed width; `overflow-x-hidden` flagged only on the root/full-height shell; card-nesting requires 3+ real background+border+padding levels.
- Audit P3 findings are now opt-in via `--verbose` (default shows P1-P2).
- Added `audit_responsive.py --fix` for deterministic swaps (`h-screen`→`h-[100dvh]`, `100vh`→`100dvh`) with `--dry-run`.
- Added `audit_responsive.py --emit-review` to seed the scorer's JSON directly from an audit.
- Added `verify_responsive.py`: a runnable Playwright entrypoint that renders the viewport matrix, asserts no page-level horizontal scroll, reports tap-target sizes, and dumps screenshots + pass/fail JSON — with an honest no-browser degraded mode (exit 3).
- Led `SKILL.md` with a 6-step decision loop; added a concrete Tailwind/React recipe card to `references/framework-recipes.md`.
- Closed spec-coverage gaps with 4 new enforced rules (122 → 126): `mr.action.thumb-zone` (primary action in the reachable zone), `mr.input.target-spacing` (~8px between targets), `mr.forms.inline-validation` (validate at the field, not only at submit), `mr.forms.no-focus-zoom` (16px inputs to prevent iOS auto-zoom without disabling zoom).

## 2.0.0 — 2026-08-02

- Expanded from responsive engineering to platform-neutral mobile product design.
- Added user-perspective, information-hierarchy, record-ordering, table-decision, dashboard, filter, action, navigation, state, and visual-craft references.
- Added P0/P1/P2 content and column priority.
- Added hard gates and a 100-point mobile product quality scorecard.
- Added evidence-backed score validator.
- Expanded Playwright checks and application evaluations.
- Added common broken-dashboard, table, navigation, popover, and calendar exemplars.

## 1.0.0 — 2026-08-02

- Initial mobile responsive design skill.
