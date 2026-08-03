# Tables and dense data decision system

## 1. Identify the data task

Before touching CSS, classify the table:

- **Record scanning:** find relevant rows by identity, status, score, date, or category.
- **Lookup:** find one value for a known record.
- **Comparison:** compare multiple rows across the same columns.
- **Editing:** change several cells or records.
- **Monitoring:** detect changes, outliers, progress, or risk.
- **Hierarchy:** navigate nested parent/child records.

The same dataset can need different mobile views for different tasks.

## 2. Choose a representation

### Record scanning → list or compact rows

Use when aligned cross-column comparison is not the main job. Preserve identity, status, and the primary differentiator; move the remainder to detail.

### Lookup → key columns plus detail

Keep the lookup key and answer visible. A row tap or explicit detail action exposes all fields.

### Comparison → preserve a real table

Use a semantic table or accessible grid with:

- contained horizontal scrolling;
- visible row identifiers;
- sticky identifier column when it improves orientation;
- a clear cue that more columns exist;
- stable headers;
- column priority and optional column selection;
- readable values and targets;
- no page-level horizontal scroll.

Consider a focused comparison mode that lets users choose two or three items when the full matrix is too wide.

### Editing → focused editor

Inline desktop editing rarely transfers well to phones. Prefer:

- row detail editing;
- staged forms;
- a focused full-screen editor;
- explicit edit mode;
- a deliberately scrollable grid only for expert workflows that require it.

Preserve unsaved state, validation, and keyboard access.

### Monitoring → compact status list or summary

Show the metric that indicates health, its change, and the object identity. Use cards only when each metric is an independent object; do not create one card per table cell.

## 3. Prioritize columns

Assign:

- **P0:** row identity, status, or value needed for the immediate decision.
- **P1:** common supporting context.
- **P2:** secondary metadata or values available in detail.

At compact widths, a typical row shows identity plus one or two decision fields, not every desktop column. This is a heuristic, not a hard maximum.

## 4. Preserve semantics

- Use table semantics when information is genuinely tabular.
- Use row and column headers correctly.
- Do not visually stack cells while leaving an incomprehensible reading order.
- When converting to a list, use list/article semantics and explicit labels for ambiguous values.
- Interactive data grids require keyboard behavior beyond a static table.

## 5. Sorting, filtering, and search

- Keep the active sort visible.
- Expose the sort key and direction in text or accessible state.
- Move complex filters to a sheet or dedicated route while showing active-filter summary and result count.
- Do not hide the only way to reset filters.
- Preserve user position and filter state when opening and returning from a record.

## 6. Row actions

- Let a clear row tap open detail when appropriate.
- Keep one frequent secondary action visible only if it earns the space.
- Place infrequent actions in an overflow menu.
- Separate destructive actions and confirm when consequence demands it.
- Do not make a tiny kebab the only way to inspect a row.

## 7. Dense table quality checks

Test:

- zero, one, and many rows;
- long identities and similar names;
- large, negative, and localized numbers;
- missing values;
- selected rows and bulk actions;
- sticky headers/columns;
- sorting and filtering;
- keyboard and screen reader navigation;
- 320 CSS pixels and 200% zoom;
- loading and error states;
- return-from-detail position.

## 8. Anti-patterns

- cards for comparison data;
- all columns squeezed with tiny fonts;
- horizontal page scrolling;
- clipped rightmost columns with no cue;
- status shown only by color;
- fixed row heights that clip wrapped content;
- duplicate mobile/desktop datasets that can diverge;
- hidden columns with no detail path;
- sorting controls that disappear in stacked mode.
