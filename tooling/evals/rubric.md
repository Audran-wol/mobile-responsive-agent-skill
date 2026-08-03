# Mobile product application evaluation rubric

Score each dimension from 0 to 4.

## User perspective and task

- 0: no mobile user/task reasoning.
- 1: mentions mobile generally.
- 2: identifies a primary task.
- 3: identifies user, context, decision, action, and risk.
- 4: uses these factors to justify tradeoffs and acceptance criteria.

## Information hierarchy and ordering

- 0: desktop/source order preserved blindly.
- 1: stacks content with weak hierarchy.
- 2: distinguishes primary and secondary content.
- 3: creates P0/P1/P2 map and task-based record order.
- 4: proves first-viewport and record hierarchy with states and long content.

## Surface decision quality

- 0: generic cards or breakpoint patching.
- 1: some component adaptation.
- 2: reasonable list/table/nav/overlay decisions.
- 3: classifies each surface by task and chooses an appropriate compact pattern.
- 4: preserves comparison, editing, state, semantics, and detail paths deliberately.

## Responsive architecture

- 0: fixed dimensions or overflow masking.
- 1: many viewport patches.
- 2: mostly flexible layout.
- 3: intrinsic, container-aware, intermediate-width stable.
- 4: robust under localization, zoom, dense content, orientation, and embedded containers.

## Interaction and accessibility

- 0: hover/drag-only, clipped focus, or inaccessible controls.
- 1: basic touch support.
- 2: touch and keyboard mostly work.
- 3: target, focus, semantics, zoom, reflow, and keyboard behavior are deliberate.
- 4: input-independent across states with real-browser evidence.

## States and mobile environment

- 0: default state only.
- 1: one additional state.
- 2: loading/empty/error considered.
- 3: keyboard, safe area, browser chrome, orientation, long content, and state recovery considered.
- 4: all material states are verified and failures have recovery paths.

## Visual craft

- 0: cluttered, inconsistent, or tiny.
- 1: basic spacing cleanup.
- 2: acceptable hierarchy and consistency.
- 3: strong alignment, spacing rhythm, type, density, and action hierarchy.
- 4: restrained, product-specific craft that remains robust under stress states.

## Verification

- 0: no rendered evidence.
- 1: one screenshot.
- 2: several widths.
- 3: full matrix, states, input, zoom, orientation, and hard gates.
- 4: automated and real-browser evidence, quality score, limitations, and regression coverage.

Production target: at least 27/32, no dimension below 3, and no hard-gate failure.
