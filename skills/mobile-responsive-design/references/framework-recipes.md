# React, Next.js, Tailwind, and CSS recipes

These are defaults, not substitutes for inspecting the project's versions and design system.

## React

Prefer one semantic component tree that adapts through CSS and small conditional compositions. Duplicate desktop/mobile trees only when the interaction model is genuinely different and state, semantics, and focus can remain synchronized.

Do not read `window.innerWidth` during render to choose basic layout. It causes server/client mismatch risk and misses container constraints. Use CSS. Use JavaScript measurement only when behavior cannot be expressed declaratively.

## Next.js images

Use `Image` with correct intrinsic dimensions or `fill`. When the rendered width is responsive, provide a truthful `sizes` expression. A `fill` image without useful `sizes` can cause unnecessarily large downloads.

## Tailwind mobile-first variants

Unprefixed utilities are the compact baseline; larger breakpoint variants enhance from there:

```tsx
<section className="grid gap-4 lg:grid-cols-[minmax(0,1fr)_20rem]">
```

Do not interpret `sm:` as “mobile.” It applies at the configured minimum width and above.

## Tailwind intrinsic grid

```tsx
<div className="grid grid-cols-[repeat(auto-fit,minmax(min(100%,18rem),1fr))] gap-4">
```

## Tailwind shrinkable children

Use `min-w-0` on flex/grid children that contain long text, tables, code, or nested layouts.

## Tailwind container queries

Current Tailwind supports container query utilities. Use `@container` and `@md:` variants for reusable components whose layout depends on available container space. Confirm the project's Tailwind version and conventions before use.

## Dynamic viewport and safe area

```tsx
<div className="min-h-dvh pb-[max(1rem,env(safe-area-inset-bottom))]">
```

Confirm arbitrary-value support and project linting rules.

## CSS logical properties

Prefer `inline-size`, `block-size`, `margin-inline`, and `padding-inline` in shared components when internationalization or multiple writing directions are relevant.

## Copy-paste recipe card (Tailwind + React)

Concrete starting points for the patterns you reach for most. Confirm the project's Tailwind version, arbitrary-value support, and design tokens before pasting.

### Dynamic-viewport shell with safe areas

```tsx
<div className="min-h-[100dvh] flex flex-col">
  <main className="flex-1 min-w-0 overflow-y-auto px-4 pt-[env(safe-area-inset-top)]" />
  <nav className="sticky bottom-0 pb-[max(0.75rem,env(safe-area-inset-bottom))] pt-2" />
</div>
```

Use `dvh`, not `vh`, so mobile browser chrome does not clip the shell. `min-w-0` lets the scroll region shrink instead of forcing page overflow.

### Column-priority table (keep identifiers, drop low-priority columns)

```tsx
<table className="w-full">
  <thead>
    <tr>
      <th className="text-left">Name</th>{/* P0 identifier — always shown */}
      <th className="text-right">Amount</th>{/* P0 decision data */}
      <th className="hidden sm:table-cell">Owner</th>{/* P1 */}
      <th className="hidden md:table-cell">Updated</th>{/* P2 */}
    </tr>
  </thead>
</table>
```

Hide by priority with `hidden sm:table-cell` / `hidden md:table-cell`. Never hide the identifier or the decision field.

### Table ⇄ cards toggle at a breakpoint

```tsx
{/* Cards below md: one scannable record per row */}
<ul className="md:hidden divide-y">
  {rows.map((r) => (
    <li key={r.id} className="py-3">
      <div className="flex items-baseline justify-between gap-2">
        <span className="font-medium truncate">{r.name}</span>
        <span className="tabular-nums">{r.amount}</span>
      </div>
      <p className="text-sm text-muted-foreground truncate">{r.owner}</p>
    </li>
  ))}
</ul>

{/* Real table from md up */}
<table className="hidden md:table w-full">{/* ...same data... */}</table>
```

Use this for scanning/lookup. For genuine comparison, keep one contained, horizontally scrollable table instead of splitting into cards.

### Container-query card (adapts to its slot, not the viewport)

```tsx
<div className="@container">
  <article className="grid gap-3 @sm:grid-cols-[6rem_1fr]">
    <img className="w-full @sm:w-24 rounded" />
    <div className="min-w-0" />
  </article>
</div>
```

Container queries let the same component reflow correctly in a sidebar, a grid cell, or a full-width row.

### Shrinkable flex row (the usual overflow culprit)

```tsx
<div className="flex items-center gap-2">
  <span className="min-w-0 truncate">{longTitle}</span>
  <button className="shrink-0">Action</button>
</div>
```

A flex child defaults to `min-width: auto` and refuses to shrink below its content, pushing the row past the viewport. `min-w-0` on the text child fixes overflow at the source; `shrink-0` protects the action.
