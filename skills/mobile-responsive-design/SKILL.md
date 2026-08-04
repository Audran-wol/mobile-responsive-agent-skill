---
name: mobile-responsive-design
description: >-
  Use this skill whenever creating, implementing, reviewing, debugging, or
  hardening a web product that must deliver an excellent mobile experience.
  Trigger for mobile product design, responsive design, compact layouts,
  information hierarchy, content ordering, navigation, lists, cards, tables,
  dashboards, filters, forms, dialogs, sheets, touch interaction, virtual
  keyboards, safe areas, overflow, breakpoints, container queries, and requests
  to make a web app feel polished on phones or tablets—even when the user does
  not explicitly say “responsive.” Do not use for native-only iOS/Android work
  or backend-only tasks with no rendered interface.
license: MIT
compatibility: Works with repository-local coding agents. Optional validators require Python 3.10+. Playwright templates require a project Playwright installation.
metadata:
  author: Audran Tech Lab
  version: "2.0.1"
  homepage: audrantechlab.online
  methodology: task-first-platform-neutral-mobile-product-design
---

# Mobile Responsive Design

Create a deliberate mobile product experience. Do not shrink a desktop page, copy one platform's visual style, or judge quality from a single screenshot.

This skill combines product hierarchy, responsive architecture, interaction design, accessibility, data-display decisions, visual craft, and rendered verification.

## Decision loop (start here)

Run this on every surface. The sections below are the deep library behind each step.

1. **Classify the surface** — table, list, form, dashboard, nav, overlay, media, or chart.
2. **Name the mobile job** — the one outcome, plus the P0 fact and action it depends on.
3. **Pick a transformation verb** — reflow, stack, prioritize, collapse, defer, or convert. Never just shrink.
4. **Fix overflow at the source** — the offending child, not `overflow-x-hidden` on the shell.
5. **Preserve P0** — orientation, current state, primary action, and decision data stay visible and reachable.
6. **Verify rendered** — run `scripts/verify_responsive.py <url>` across the viewport matrix; screenshots plus no page-level horizontal scroll are the proof.

## 1. Resolve the task mode

State the mode, affected routes/components, and available evidence before acting.

| Mode | Required behavior |
| --- | --- |
| **Shape** | Define mobile user jobs, information priority, surface transformations, states, risks, and acceptance criteria. Do not edit unless asked. |
| **Implement** | Make the smallest coherent change across hierarchy, layout, interaction, states, and verification. |
| **Audit** | Inspect rendered behavior and report prioritized findings. Do not silently redesign. |
| **Harden** | Preserve product direction while fixing responsive, touch, keyboard, accessibility, resilience, performance, and craft defects. |
| **Verify** | Test an implementation against the matrix and quality gates. Do not assume source code or screenshots prove correctness. |

A screenshot identifies symptoms and scope. It does not reveal the complete user journey, DOM, all states, or intermediate widths.

## 2. Start from the user's mobile perspective

Before choosing components, establish:

1. **User:** who is using this screen and what knowledge do they already have?
2. **Job:** what outcome must they achieve on a phone?
3. **Decision:** what must they understand within roughly five seconds?
4. **Action:** what must they be able to do without hunting?
5. **Context:** are they moving, typing one-handed, under time pressure, on poor connectivity, or reviewing dense data?
6. **Frequency:** is the task repeated many times or performed rarely?
7. **Risk:** what happens if information is missed or an action is triggered accidentally?
8. **State:** what loading, empty, error, permission, offline, long-content, and keyboard-open states are reachable?

Read [references/mobile-product-strategy.md](references/mobile-product-strategy.md) and complete [assets/mobile-product-brief.md](assets/mobile-product-brief.md) for material work.

## 3. Build an explicit information-priority map

Do not order content by desktop coordinates. Order it by task value.

Use these default layers, then alter them when research or domain risk requires it:

1. **Orientation:** where am I and what object or task is this?
2. **Current state:** what is happening, what changed, and is anything urgent?
3. **Primary action:** what is the next most valuable action?
4. **Decision-critical information:** what facts determine the user's next decision?
5. **Supporting context:** what explains or qualifies those facts?
6. **Secondary actions and metadata:** useful but not needed for the first decision.
7. **Tertiary detail:** audit, technical, historical, or rarely used information.

For repeated records, use this default anatomy:

1. identity;
2. status or urgency;
3. primary metric or differentiator;
4. concise supporting context;
5. secondary metadata;
6. secondary and destructive actions.

This is a decision framework, not a rigid visual template. Read [references/information-hierarchy.md](references/information-hierarchy.md) and [references/content-ordering.md](references/content-ordering.md).

## 4. Classify every surface before transforming it

Identify each surface's actual job:

- navigation and wayfinding;
- dashboard and monitoring;
- list or record scanning;
- comparison table;
- lookup table;
- data editing grid;
- search, sort, and filters;
- form and data entry;
- detail and inspection;
- chart and analysis;
- dialog, sheet, drawer, or popover;
- feed, chat, calendar, upload, settings, onboarding, or checkout.

Do not apply one universal mobile pattern. Load the matching reference and exemplar.

## 5. Load references progressively

Always read:

- [references/core-principles.md](references/core-principles.md)
- [references/mobile-product-strategy.md](references/mobile-product-strategy.md)
- [references/information-hierarchy.md](references/information-hierarchy.md)
- [references/mobile-quality-gates.md](references/mobile-quality-gates.md)
- [references/verification.md](references/verification.md)
- [references/anti-patterns.md](references/anti-patterns.md)

Then load only what applies:

- Ordering and record anatomy: [references/content-ordering.md](references/content-ordering.md)
- Layout and overflow: [references/intrinsic-layout.md](references/intrinsic-layout.md)
- Breakpoints and containers: [references/breakpoint-strategy.md](references/breakpoint-strategy.md)
- Viewports and safe areas: [references/viewport-safe-area.md](references/viewport-safe-area.md)
- Typography and visual craft: [references/typography-content.md](references/typography-content.md), [references/visual-craft.md](references/visual-craft.md)
- Touch and gestures: [references/input-interaction.md](references/input-interaction.md)
- Forms and keyboards: [references/forms-mobile-keyboard.md](references/forms-mobile-keyboard.md)
- Navigation: [references/navigation.md](references/navigation.md)
- Actions and toolbars: [references/actions-toolbars.md](references/actions-toolbars.md)
- Overlays: [references/overlays.md](references/overlays.md)
- Lists, records, and cards: [references/lists-records-cards.md](references/lists-records-cards.md)
- Tables and dense data: [references/tables-dense-data.md](references/tables-dense-data.md)
- Dashboards and KPIs: [references/dashboards-kpis.md](references/dashboards-kpis.md)
- Search, sort, and filters: [references/filters-search-sort.md](references/filters-search-sort.md)
- Charts: [references/charts-visualization.md](references/charts-visualization.md)
- Calendars and date/time: [references/calendars-date-time.md](references/calendars-date-time.md)
- Feedback and states: [references/feedback-states.md](references/feedback-states.md)
- Media: [references/media.md](references/media.md)
- Accessibility: [references/accessibility.md](references/accessibility.md)
- Performance: [references/performance.md](references/performance.md)
- Framework recipes: [references/framework-recipes.md](references/framework-recipes.md)
- Transformation matrix: [references/component-transformations.md](references/component-transformations.md)
- Cross-system rationale: [references/platform-neutral-patterns.md](references/platform-neutral-patterns.md)

## 6. Transform, do not compress

For every material desktop region, choose and document one compact-width transformation:

- **Keep:** preserve the surface with minor adaptation.
- **Stack:** establish a deliberate vertical sequence.
- **Wrap:** preserve grouping while allowing multiple lines.
- **Move:** place secondary content after the primary task or in another region.
- **Collapse:** disclose lower-priority content on demand.
- **Scroll:** preserve meaningful horizontal or sequential relationships in a contained region.
- **Substitute:** use a different component or interaction model.
- **Remove:** remove only when the content is genuinely unnecessary and an equivalent path is not required.

Do not stack in source order without an information-priority decision.

## 7. Apply the mobile table decision system

First classify the task:

- **Scan records:** use a list or compact rows; identity and status lead.
- **Look up one fact:** show key columns and open a detail surface for the rest.
- **Compare across rows/columns:** preserve a semantic table with contained horizontal scroll, visible identifiers, and column priority.
- **Edit many cells:** use a focused editor, staged editing, or a deliberately scrollable grid; do not squeeze many inputs into phone columns.
- **Monitor status:** use a compact list, status rows, or summary cards only when comparison alignment is not essential.

Never convert a table to cards merely because the viewport is narrow. Never preserve all desktop columns merely because the source uses `<table>`.

For each column assign:

- **P0:** identifier or decision-critical; visible in compact view.
- **P1:** important context; visible when space permits or in row detail.
- **P2:** secondary metadata; deferred to detail, disclosure, or larger widths.

Read [references/tables-dense-data.md](references/tables-dense-data.md) and use [assets/mobile-table-decision.md](assets/mobile-table-decision.md).

## 8. Order actions by consequence and frequency

Within a screen or record:

1. keep one dominant primary action when a dominant action exists;
2. keep frequent, low-risk actions discoverable;
3. group secondary actions without hiding the only path to complete the task;
4. place destructive actions away from high-frequency controls;
5. require confirmation when consequence and reversibility justify it;
6. preserve labels for ambiguous icons;
7. avoid more persistent controls than the viewport can support comfortably.

Sticky actions must reserve content space, respect safe areas, remain reachable with the keyboard open, and never obscure focus or validation.

## 9. Build intrinsic layouts before breakpoint patches

Prefer:

- normal document flow;
- flexible widths with meaningful maximums;
- grid `minmax()` and auto-placement;
- flex wrapping and gap;
- `min-width: 0` on shrinkable flex/grid children;
- `max-width: 100%` for replaced content;
- safe wrapping for names, URLs, IDs, labels, and localization;
- container queries for reusable components that adapt to their actual container.

Use viewport breakpoints for page-level composition changes. Choose them where content or interaction stops working, not by phone model.

## 10. Prevent overflow at the source

When overflow appears:

1. identify the exact element;
2. inspect fixed sizing, min-content sizing, non-wrapping text, transforms, positioning, and intentional data width;
3. repair the responsible component;
4. verify all states and parent containers.

Do not use global `overflow-x: hidden` as a repair. Intentional horizontal scrolling must be local, meaningful, discoverable, and keyboard-operable.

## 11. Treat touch, keyboard, and mobile environment as first-class

- Use semantic controls.
- Meet WCAG 2.2's target-size requirement and prefer comfortable 44–48 CSS-pixel frequent targets.
- Never require hover, precise drag, swipe-only, long-press-only, or edge gestures.
- Keep focus visible and unobscured.
- Use appropriate input types, `inputmode`, autocomplete, and persistent labels.
- Preserve entered values after recoverable errors.
- Test with the virtual keyboard open.
- Do not disable zoom.
- Use dynamic viewport units and safe-area insets where appropriate.
- Test portrait, landscape, zoom, long content, and reduced motion.

## 12. Design all reachable states

Every material surface needs deliberate behavior for:

- loading and progressive loading;
- empty-first-use and empty-after-filtering;
- recoverable and blocking errors;
- offline or delayed connectivity where relevant;
- permission-restricted content;
- long names, large values, localization, and dense data;
- selected, focused, pressed, disabled, and destructive states;
- keyboard-open and orientation-change states.

An empty state must explain what happened and provide the next useful action when one exists. A loading state must preserve enough structure to prevent disorientation and layout shift.

## 13. Meet the mobile product quality gates

A result cannot be called complete when any hard gate fails:

- primary task cannot be completed;
- essential content or controls are clipped, hidden, or unreachable;
- unintended page-level horizontal scrolling exists;
- navigation destination or current location is unclear;
- focus, zoom, semantics, target size, or reflow requirements fail;
- an overlay traps or loses the user without a clear close/back path;
- keyboard or sticky UI obscures required fields, validation, or actions;
- the implementation was not tested in rendered form.

After hard gates pass, score the result using [assets/mobile-product-quality-scorecard.json](assets/mobile-product-quality-scorecard.json). Target at least **85/100**, with no category below its minimum. The score is evidence-guided, not a substitute for user research.

## 14. Verify the rendered experience

Use [assets/viewport-test-matrix.json](assets/viewport-test-matrix.json) and [assets/playwright-responsive.spec.ts](assets/playwright-responsive.spec.ts).

At minimum inspect:

- 320 × 568;
- 360 × 800;
- 390 × 844;
- 430 × 932;
- 768 × 1024;
- 1024 × 768;
- a wide desktop viewport;
- continuous resizing between classes;
- 200% zoom or equivalent 320-CSS-pixel reflow;
- portrait and landscape;
- touch and keyboard;
- default, dense, long-content, loading, empty, error, overlay-open, and keyboard-open states.

Use emulation for repeatability and a real mobile browser for high-risk changes when available. Name limitations honestly.

Run:

```bash
python skills/mobile-responsive-design/scripts/audit_responsive.py <source-path>
python skills/mobile-responsive-design/scripts/validate_skill.py
python skills/mobile-responsive-design/scripts/score_mobile_review.py <review.json>
```

## 15. Output contract

For implementation or review, report:

1. mobile user job and perspective;
2. information-priority decisions;
3. transformation chosen for each major region;
4. surface-specific decisions, especially tables/navigation/filters/overlays;
5. changed files or findings;
6. tested viewports, states, and input modes;
7. hard-gate result and quality score;
8. remaining uncertainty, browser/device limitations, and follow-up risks.

Do not claim “fully responsive,” “mobile optimized,” or “production ready” without rendered evidence.

## 16. Prohibited shortcuts

Do not:

- copy Apple, Material, or another system as a visual theme without product rationale;
- add only `sm`, `md`, and `lg` classes and declare success;
- shrink all text, spacing, and controls until desktop content fits;
- stack every region in DOM order;
- hide essential content or actions without an equivalent path;
- globally mask horizontal overflow;
- turn every table into cards;
- preserve every table column on compact widths;
- turn every navigation system into a hamburger;
- use icon-only actions when meaning is not obvious;
- create card-in-card layouts to simulate hierarchy;
- use sticky or fixed controls without content, keyboard, focus, and safe-area handling;
- duplicate complete desktop/mobile DOM trees without a strong reason;
- use CSS visual reordering that breaks reading or focus order;
- validate only one phone screenshot.
