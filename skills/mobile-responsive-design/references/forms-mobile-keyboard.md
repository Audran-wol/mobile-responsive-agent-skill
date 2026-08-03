# Mobile forms and virtual keyboards

## Form structure

- Use one persistent label per control.
- Put help before the control when users need it to answer.
- Put errors near the control and connect them programmatically.
- Preserve values on validation and server errors.
- Keep a logical tab and reading order.

## Mobile input optimization

Choose the semantic type first. Add `inputmode` when it improves the keyboard without changing validation semantics.

Examples:

```html
<input type="email" autocomplete="email" inputmode="email" />
<input type="tel" autocomplete="tel" inputmode="tel" />
<input type="text" autocomplete="one-time-code" inputmode="numeric" />
```

Use `enterkeyhint` as an enhancement when the next action is clear.

## Layout

Default to a single vertical column. Keep coupled short fields side-by-side only when they remain comfortably tappable and readable at compact widths.

Do not place explanatory text in placeholders. Placeholder content disappears during entry and often has weak contrast.

## Keyboard-open behavior

Test on real or emulated mobile browsers:

- focusing the first, middle, and last field;
- scrolling to validation errors;
- reaching the submit action;
- fixed headers and bottom actions;
- dialogs and sheets containing forms;
- switching between text, numeric, email, and password keyboards;
- orientation changes while a field is focused.

The focused field must not be hidden by the keyboard or sticky content.

## Authentication

Allow password managers and paste. Do not require users to retype values unnecessarily. Show-password controls need clear names and adequate target size.

## Async submission

Keep the submitted values visible. Show pending state without disabling all navigation unless required. Prevent accidental duplicate submission while preserving a recovery path if the request fails.
