# Mobile Responsive Design Agent Skill v2

An installable Agent Skill that teaches coding agents to design and verify high-quality mobile web products—not merely add breakpoints.

## What v2 adds

- platform-neutral mobile product strategy;
- explicit P0/P1/P2 information hierarchy;
- task-based content and record ordering;
- full table decision system for scanning, lookup, comparison, editing, and monitoring;
- navigation-level and action-hierarchy rules;
- dashboard, KPI, list, card, filter, calendar, overlay, and state guidance;
- visual-craft rules for alignment, spacing, type, density, surfaces, color, and icons;
- hard completion gates and a 100-point quality scorecard;
- expanded Playwright checks and an evidence-backed scoring script;
- exemplars for clipped navigation, opportunity lists, comparison tables, history sheets, and date filters.

The skill uses Apple HIG, Material 3, Fluent 2, Carbon, Atlassian, USWDS, Salesforce Lightning, WCAG, WAI-ARIA, web.dev, and MDN as public evidence. It does not copy any one platform's visual style.

## Install locally

```bash
npx skills add ./audranlab-mobile-responsive-agent-skill-v2.0.0 \
  --skill mobile-responsive-design
```

## Install after GitHub publishing

```bash
npx skills add audrantechlab/mobile-responsive-agent-skill \
  --skill mobile-responsive-design
```

## Recommended request

```text
Use the mobile-responsive-design skill. First identify the mobile user job,
information priority, scanning key, and surface types. Then transform every
major region deliberately, implement the compact experience, test all material
states, run the hard gates and quality scorecard, and provide rendered evidence.
Do not shrink desktop UI, mask overflow, or convert every table to cards.
```

## Validate

```bash
python skills/mobile-responsive-design/scripts/validate_skill.py
python skills/mobile-responsive-design/scripts/audit_responsive.py ./src
python skills/mobile-responsive-design/scripts/score_mobile_review.py \
  skills/mobile-responsive-design/assets/mobile-review.json
```

## License

MIT. See `SOURCES.md` for public references and attribution boundaries.
