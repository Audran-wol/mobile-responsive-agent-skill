# Intrinsic layout and overflow

## Default layout strategy

1. Start with a single-column normal-flow baseline.
2. Give containers flexible inline sizes and sensible `max-inline-size` values.
3. Use `gap` rather than child margins for layout rhythm.
4. Add columns only when content has enough room.
5. Let components respond to their container when reused in sidebars, grids, and panels.

## Reliable grid patterns

```css
.card-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(min(100%, 18rem), 1fr));
  gap: 1rem;
}
```

The `min(100%, 18rem)` guard prevents the minimum track from exceeding a narrow container.

For a main region and optional rail:

```css
.page-layout {
  display: grid;
  grid-template-columns: minmax(0, 1fr);
  gap: 1.5rem;
}

@media (min-width: 64rem) {
  .page-layout {
    grid-template-columns: minmax(0, 1fr) minmax(16rem, 22rem);
  }
}
```

## Reliable flex patterns

```css
.toolbar {
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  gap: .75rem;
}

.toolbar__title {
  min-width: 0;
  flex: 1 1 16rem;
}
```

Flex and grid children may preserve a min-content width that causes overflow. Apply `min-inline-size: 0` or `min-width: 0` to the child that should shrink.

## Text and token resilience

Use wrapping for user-generated content, URLs, hashes, filenames, and identifiers:

```css
.breakable {
  overflow-wrap: anywhere;
}
```

Do not combine `white-space: nowrap`, fixed widths, and hidden overflow for essential labels.

## Replaced content

```css
img,
video,
svg,
canvas {
  max-inline-size: 100%;
}
```

Set dimensions or aspect ratio where possible to reserve space.

## Overflow debugging sequence

In the browser console, inspect elements whose right edge exceeds the document:

```js
[...document.querySelectorAll('*')].filter(
  (el) => el.getBoundingClientRect().right > document.documentElement.clientWidth + 1
)
```

Then inspect fixed widths, min-width, transforms, negative margins, absolute positioning, no-wrap content, and oversized children.

Do not keep the console snippet in production code.

## Intentional horizontal regions

For tables, code, timelines, and canvases:

- keep scrolling local to the region;
- provide a visible boundary or affordance;
- preserve keyboard scrolling;
- keep row/column identifiers available where practical;
- avoid nested horizontal scroll regions;
- do not make the whole page scroll sideways.
