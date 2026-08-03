# Actions, buttons, and toolbars

## Action hierarchy

Classify every action:

- **Primary:** best next action for the current scope.
- **Secondary:** common alternative or supporting action.
- **Tertiary:** low-frequency or low-priority action.
- **Destructive:** removes, cancels, revokes, or causes significant consequence.

A screen usually has at most one visually dominant action per scope. Nested scopes may have their own primary actions, but they must not compete visually.

## Mobile toolbar transformation

- Keep page identity and the highest-value action.
- Move infrequent actions into an overflow menu or sheet.
- Wrap only when grouping remains clear and height remains acceptable.
- Use labels for ambiguous icons.
- Do not clip actions offscreen.
- Do not rely on hover tooltips to explain icons.
- Preserve a discoverable path to every required action.

## Bottom actions

Use persistent bottom actions for high-value, repeated, or completion-critical actions. Requirements:

- reserve content space;
- account for safe-area inset;
- avoid covering errors and focused fields;
- react correctly to the virtual keyboard;
- keep secondary actions visually subordinate;
- avoid more actions than can be tapped comfortably;
- remain understandable in landscape and zoom.

## Destructive actions

- Separate from frequent actions.
- Use explicit verbs and object names.
- Explain irreversible consequences.
- Prefer undo for quickly reversible actions.
- Confirm when consequence, rarity, or irreversibility warrants it.
- Do not use red for non-destructive emphasis.

## Icon-only actions

Use icon-only controls only when the symbol is widely understood in context, target size is comfortable, accessible naming exists, and nearby actions cannot be confused. Otherwise show a label or use an overflow menu with text.
