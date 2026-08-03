# Mobile navigation

## Separate navigation levels

Identify:

- **global destinations:** major product areas;
- **local navigation:** peer views within an area;
- **hierarchical navigation:** parent/child drill-down;
- **contextual actions:** actions on the current object;
- **temporary modes:** selection, edit, search, or filter mode.

Do not place all levels in one horizontal bar.

## Choose the compact pattern

### Bottom navigation or stable tab bar

Use for a small set of frequent, peer global destinations. Keep destinations stable, current selection clear, and labels understandable. Do not place destructive or contextual actions in global navigation.

### Top tabs or segmented control

Use for peer views within the current context. Keep the active item visible. A scrollable tab strip must signal overflow and preserve focus/keyboard behavior.

### Drawer/menu

Use for a larger hierarchy, infrequent destinations, account/admin areas, or when stable destinations do not fit. The trigger needs an accessible label; open/close, focus, back, and scroll behavior must be clear.

### Priority-plus

Keep highest-value destinations visible and move lower-priority destinations under “More” when frequency and hierarchy support it.

### List-detail navigation

On compact widths, show one pane at a time and preserve selected item, filters, scroll position, and back behavior. On larger widths, two panes may appear.

## Rules

- Never allow a destination to be half-clipped without an intentional scroll affordance.
- Keep current location visible.
- Do not hide all navigation because space is tight; choose a compact pattern.
- Keep back behavior consistent with browser history and product hierarchy.
- Avoid duplicate top and bottom navigation for the same level.
- Do not use a hamburger automatically; justify it by hierarchy and frequency.
- Do not use icons without labels for unfamiliar destinations.
- Test long labels, localization, notification badges, and selected states.
