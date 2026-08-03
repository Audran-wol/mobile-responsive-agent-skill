# Dialogs, sheets, drawers, and popovers

## Choose by task and available space

### Popover

Use for short, contextual content anchored to a trigger when it can remain fully visible and easy to dismiss. On compact widths, substitute a sheet or route when the popover would clip, cover the task, contain complex forms, or require substantial scrolling.

### Dialog

Use for focused decisions or short tasks that interrupt the current flow. Keep title, consequence, close path, and actions clear. Large form workflows usually deserve a full-screen mode or route on mobile.

### Sheet

Use for filters, options, secondary detail, or a scoped task that benefits from preserving context. A sheet can be bottom, side, or full-screen depending on content and viewport.

### Drawer

Use for navigation or supplemental content. An overlay drawer must make background content inert and restore focus when closed.

### Route

Use a route when the task is complex, needs deep linking/history, contains substantial content, or should survive refresh and interruption.

## Compact overlay contract

- fully inside the visual viewport;
- safe-area aware;
- labelled title;
- clear close/back action;
- one intentional content scroll region;
- persistent actions only when they do not obscure content;
- keyboard and focus containment where modal;
- focus restoration;
- background inertness for modal surfaces;
- escape/back behavior;
- no nested modal stack unless unavoidable.

## Date pickers and calendars

Desktop calendar popovers often fail on phones. Use presets, a compact sheet, or a dedicated range screen. Keep month navigation, selected range, clear/reset, and completion action reachable without clipping.

## History and activity panels

A desktop anchored history popover should often become a full-width sheet or route on mobile. Preserve chronology, status, filtering, and detail access rather than merely widening the popover.
