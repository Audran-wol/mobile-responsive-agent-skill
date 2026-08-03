# Breakpoint and container strategy

## Breakpoints come from content failure

Resize the component or page continuously. Add a breakpoint where the current arrangement becomes hard to read, causes overflow, weakens action priority, or creates unusable target spacing.

Do not begin with a list of phone model widths. Device distributions change; content constraints remain.

## Prefer few meaningful page breakpoints

Typical roles—not mandatory numbers—are:

- compact: one primary column, touch-first density;
- intermediate: more horizontal grouping, optional two-column regions;
- expanded: persistent rails, wide comparison, denser controls.

Use the project's existing tokens when they already express these roles.

## Media versus container queries

Use a media query when the page composition depends on the viewport: global navigation, overall rails, app shell, large page regions.

Use a container query when a reusable component should adapt to the space it receives, independent of viewport: cards, result panels, tool groups, widgets, embedded tables.

```css
.result-panel {
  container-type: inline-size;
}

.result-panel__body {
  display: grid;
  gap: 1rem;
}

@container (min-width: 36rem) {
  .result-panel__body {
    grid-template-columns: minmax(0, 1fr) auto;
  }
}
```

## Avoid breakpoint pileups

Many narrow max-width patches usually signal that the base component is not intrinsically flexible. Revisit sizing and content priority before adding another exception.

## Test between named breakpoints

Agents often test exactly 640, 768, and 1024 pixels and miss failures at 700 or 900. Test continuous resizing and at least one width between every major breakpoint.

## Embedded and split-screen contexts

A component may be narrow inside a wide viewport. Browser side panels, split-screen multitasking, CMS previews, dashboard grids, and resizable panes make viewport-only assumptions unreliable. Use container queries and flexible components.
