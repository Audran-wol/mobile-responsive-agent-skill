# Feedback, status, and reachable states

## Immediate feedback

Every action needs an understandable response:

- pressed/selected state;
- progress for delayed work;
- success confirmation when not otherwise obvious;
- error with recovery path;
- undo for reversible destructive actions when appropriate.

## Loading

- Preserve layout structure to reduce shift.
- Prefer skeletons only when they resemble the eventual content.
- Show progress text for operations that may take time.
- Keep cancel/background behavior explicit.
- Avoid indefinite spinners with no context.

## Empty states

Differentiate:

- first use;
- no data yet;
- no search results;
- filters removed all results;
- permission-restricted content;
- offline/unavailable data.

Explain the condition and offer the next useful action. Do not use the same generic illustration and message for every empty state.

## Errors

- Place field errors near fields.
- Use an error summary when multiple fields or hidden sections are involved.
- Preserve user input.
- Explain what happened in plain language.
- Distinguish retryable, validation, permission, and destructive failures.
- Keep retry/action reachable on mobile.

## Status

- Use text plus color/icon where needed.
- Clarify freshness and source when stale data matters.
- Do not overload “success,” “active,” “done,” and “healthy” as interchangeable.
- Show priority or severity only when defined by product rules.

## Optimistic updates

Use optimistic feedback only when failure is unlikely and recovery is clear. Show pending state for consequential operations and reconcile failure without losing context.
