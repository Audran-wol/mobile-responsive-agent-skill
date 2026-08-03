# Mobile-responsive accessibility

Use WCAG 2.2 Level A and AA as the baseline where applicable.

## Reflow

At a 320 CSS-pixel-wide equivalent, content should reflow without two-dimensional page scrolling, except for content that inherently requires two-dimensional layout such as data tables, maps, diagrams, and toolbars where preserving relationships is essential.

## Orientation

Support portrait and landscape unless a specific orientation is essential.

## Target size

Meet the WCAG 2.2 minimum target-size criterion and use comfortable 44–48 CSS-pixel targets for frequent controls. Account for spacing and inline exceptions correctly.

## Focus not obscured

Sticky headers, footers, cookie banners, chat composers, and virtual keyboards must not entirely hide a focused component. Use layout space, scroll padding, dismissal, or modal behavior as appropriate.

## Pointer and dragging

Provide simple pointer alternatives for multi-point/path gestures and required dragging. Do not rely on device motion alone.

## Zoom and text spacing

Do not disable zoom. Test browser zoom, increased text size, and text-spacing overrides. Controls must grow or wrap instead of clipping text.

## Semantics and order

Responsive visual reordering must preserve a meaningful DOM order. Keep visible labels aligned with accessible names. Use semantic regions, headings, buttons, links, lists, tables, and forms.

## Status changes

Loading, validation, saved state, errors, and asynchronous updates need programmatic status communication where they are not obvious from focus changes.

## Motion

Respect `prefers-reduced-motion`. Do not make critical comprehension depend on movement, parallax, or auto-advancing carousels.
