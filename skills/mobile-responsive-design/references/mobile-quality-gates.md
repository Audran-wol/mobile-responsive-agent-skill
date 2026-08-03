# Mobile product quality gates

## Hard gates

Any hard-gate failure blocks completion:

1. Primary task cannot be completed.
2. P0 content or controls are clipped, hidden, or unreachable.
3. Unintended page-level horizontal scrolling exists.
4. Navigation current location, destination, or back behavior is unclear.
5. Overlay lacks a reliable close/back path or appears outside the viewport.
6. Keyboard or sticky UI obscures required fields, errors, focus, or actions.
7. Reflow, zoom, focus, semantics, contrast, target size, or input independence fails.
8. Destructive action can be triggered accidentally without appropriate recovery.
9. Loading, empty, error, or long-content states break the primary flow.
10. No rendered verification evidence exists.

## Quality score

After hard gates pass, score:

- task clarity and hierarchy — 15;
- information ordering — 10;
- responsive composition — 15;
- navigation and action design — 10;
- surface-specific decisions — 10;
- interaction and accessibility — 15;
- states and resilience — 10;
- visual craft and consistency — 10;
- performance and stability — 5.

Target 85/100. No category may score below 60% of its available points. A score cannot replace usability testing.

## Completion evidence

Evidence should include:

- before/after behavior;
- tested URLs/routes;
- viewport and state matrix;
- screenshots;
- keyboard/touch interaction notes;
- overflow measurements;
- accessibility checks;
- known browser/device limitations;
- remaining product assumptions.

## Premium quality test

Ask:

- Does the first viewport communicate the page, state, and next action?
- Is there one clear hierarchy rather than many competing cards/buttons?
- Can the primary task be completed without precision tapping or horizontal hunting?
- Does every surface use a mobile-appropriate pattern for its real job?
- Are details available without overwhelming scanning?
- Does the interface feel consistent under long content, loading, errors, and keyboard use?
