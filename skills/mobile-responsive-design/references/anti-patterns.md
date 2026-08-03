# Mobile design anti-patterns

## Product and hierarchy

- desktop source order treated as mobile priority;
- everything marked as equally important;
- “fit above the fold” used to justify tiny content;
- primary action hidden inside overflow;
- destructive action beside a frequent action;
- critical status shown only after opening detail;
- all metadata displayed before the decision-driving value.

## Layout

- global `overflow-x: hidden` masking defects;
- large fixed widths and heights for variable content;
- absolute positioning for primary layout;
- device-name breakpoints instead of content behavior;
- duplicate full mobile and desktop trees;
- CSS reordering that breaks semantics/focus;
- blind `100vh` mobile shells.

## Navigation

- half-visible tabs or destinations;
- hamburger menu as the automatic answer;
- global navigation mixed with current-record actions;
- icon-only destinations with ambiguous meaning;
- back behavior that loses filters, scroll, or draft state.

## Data

- every table converted to cards;
- every desktop column preserved with tiny type;
- table horizontal scroll on the whole page;
- list rows that omit the field users scan by;
- cards for values that need aligned comparison;
- ellipsis hiding the only distinguishing part of a name.

## Cards and visual craft

- card inside card inside card;
- every section using elevation and rounded borders;
- excessive whitespace in high-frequency operational workflows;
- every button using the brand accent;
- inconsistent gutters and unaligned edges;
- tiny gray metadata with insufficient contrast;
- animation used to imply quality without improving understanding.

## Interaction

- hover-only controls;
- swipe/drag-only required actions;
- tiny icons as primary actions;
- fixed bottom controls covering content or keyboard;
- popovers positioned outside the compact viewport;
- nested modals;
- disabled zoom;
- toast as the only error recovery path.

## Verification

- one screenshot at 390px;
- no long-content or state tests;
- source-code inspection presented as responsive proof;
- “looks good on my phone” without browser/device details;
- automated accessibility score treated as complete accessibility testing.
