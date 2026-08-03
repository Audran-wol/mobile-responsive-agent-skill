# Mobile viewport, browser chrome, safe areas, and keyboards

## Viewport metadata

Use:

```html
<meta name="viewport" content="width=device-width, initial-scale=1" />
```

Do not disable zoom through `user-scalable=no`, `maximum-scale=1`, or similar restrictions.

## Choose viewport units intentionally

- `dvh`: follows the dynamic visible viewport as browser UI expands or retracts.
- `svh`: represents the smaller viewport and is useful when content must remain visible with browser UI expanded.
- `lvh`/classic `vh`: represents the larger viewport and can place content behind dynamic browser UI.

A common app-shell baseline:

```css
.app-shell {
  min-block-size: 100dvh;
}
```

Use `min-height`, not fixed `height`, when content can grow.

## Safe areas

When using `viewport-fit=cover` or edge-to-edge surfaces, add safe-area padding:

```css
.bottom-actions {
  padding-bottom: max(1rem, env(safe-area-inset-bottom));
  padding-left: max(1rem, env(safe-area-inset-left));
  padding-right: max(1rem, env(safe-area-inset-right));
}
```

Do not double-apply safe-area padding at nested levels.

## Fixed and sticky regions

Every fixed or sticky header, footer, cookie banner, chat composer, or action bar must be checked for:

- content occlusion;
- focused controls hidden behind it;
- reduced available height in landscape;
- overlap with browser UI and safe areas;
- virtual keyboard collisions;
- nested scroll containers;
- scroll restoration.

Use `scroll-padding-block-start/end` where sticky regions can obscure anchor or focus destinations.

## Virtual keyboard

The keyboard may resize the visual or layout viewport differently across browsers and configurations. Prefer normal document flow and scrollable content over manually calculating keyboard height.

For highly app-like experiences, the VirtualKeyboard API can enhance supported environments, but it must not be required for baseline usability.

## Orientation

Support portrait and landscape. Landscape can have very little vertical space, exposing problems in headers, dialogs, fixed action bars, and multi-step forms. Restrict orientation only when it is essential to the activity.
