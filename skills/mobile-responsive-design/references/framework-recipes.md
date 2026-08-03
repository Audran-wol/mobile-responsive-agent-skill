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
