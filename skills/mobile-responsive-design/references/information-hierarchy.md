# Information hierarchy

## Hierarchy is a sequence of decisions

Mobile hierarchy determines what users notice, understand, and act on first. It must come from the task, not from desktop coordinates or component defaults.

## Default screen hierarchy

1. **Orientation** — page title, object identity, back relationship, and scope.
2. **Current state** — status, warning, progress, freshness, or blocking condition.
3. **Primary task/action** — the next valuable action when one exists.
4. **Decision-critical information** — facts needed to choose or proceed.
5. **Supporting context** — explanation, trend, category, or qualification.
6. **Secondary actions/metadata** — useful but not required immediately.
7. **Tertiary detail** — history, audit, technical identifiers, and rare controls.

Change this order only with a clear user or domain rationale. For example, a severe safety warning may precede identity; a payment amount may precede a secondary page title.

## Visual hierarchy signals

Use a small, consistent set:

- position;
- spacing and grouping;
- type size and weight;
- contrast;
- surface elevation or border;
- iconography;
- persistent placement;
- progressive disclosure.

Do not use all signals simultaneously. Excessive emphasis creates no hierarchy.

## First viewport

The first viewport should generally contain:

- orientation;
- current state;
- a clear path to the primary task;
- enough decision information to continue.

It does not need to contain every action or full record detail.

## Reading order and DOM order

Visual order, semantic reading order, and keyboard focus order should agree. Avoid CSS ordering that makes the visual mobile sequence different from the DOM unless semantics and focus remain correct.

## Priority tiers

Assign every material item:

- **P0:** necessary to identify, understand state, avoid harm, or complete the primary task.
- **P1:** useful for a common decision or frequent secondary task.
- **P2:** infrequent, explanatory, historical, administrative, or available in detail.

P0 must not disappear on mobile. P1 may move or disclose. P2 may defer, but must remain available when required.

## Competing priorities

When multiple items seem P0, ask:

- which item changes the next action?
- which omission creates the greatest error or risk?
- which can be inferred or retrieved later?
- which is repeated elsewhere?
- which is current versus historical?

## Density

High density is not automatically poor. Dense operational products may need compact rows and aligned values. The goal is controlled density with clear grouping, readable targets, and progressive detail—not decorative whitespace that doubles task time.
