# Touch, pointer, keyboard, and gesture interaction

## Input is independent of viewport

Do not use width as a proxy for touch capability. A laptop may have touch; a phone may have a hardware keyboard. Build the baseline for semantic click, keyboard, and touch operation.

## Target sizing

WCAG 2.2 AA defines a 24-by-24 CSS-pixel minimum with exceptions. For primary and frequent controls, use a more comfortable 44–48 CSS-pixel target. The visible icon can be smaller if the interactive hit area is large enough.

Check target spacing in dense headers, tables, pagination, chips, segmented controls, and icon toolbars. Keep at least ~8 CSS pixels of clear space between adjacent tap targets so a thumb cannot trigger the wrong one; widen this in dense clusters and for destructive controls.

## Hover

Hover can enrich but cannot be the only way to:

- discover an action;
- read essential information;
- open a menu;
- reveal a label;
- complete a task.

Pair hover with focus and tap/click. Tooltips must not contain required actions.

Use capability queries for optional enhancements:

```css
@media (hover: hover) and (pointer: fine) {
  .card:hover { /* enhancement only */ }
}
```

## Gestures

Required swipe, pinch, multi-finger, path-based, or dragging actions need a simple pointer alternative unless the gesture is essential. Provide buttons or menus for reordering, dismissing, navigating, and adjusting values.

## Pointer cancellation

Prefer activation on release/click rather than the initial pointer-down event, allowing users to move away and cancel accidental activation.

## Focus and overlays

- Keep a strong visible focus indicator.
- Move focus into modal interfaces and restore it on close.
- Do not let sticky headers, footers, or chat composers obscure focus.
- Preserve semantic DOM order; do not use CSS `order` to create a visual order that contradicts keyboard and reading order.

## One-handed use

Place frequent actions where they are reachable without making destructive or irreversible actions easy to trigger accidentally. The bottom-center of the screen is the easiest thumb zone for one-handed use; the top corners are the hardest. Put the primary, high-frequency action in the reachable zone (a bottom bar or bottom-anchored control), and keep rarely used or destructive actions out of the accidental-tap path. Do not use one-handed reach as a reason to duplicate controls without clear state synchronization.
