# Calendars, date, and time

## Choose the simplest control

- Use presets for common ranges such as Today, Last 7 days, or All time.
- Use a native date input when it meets product and browser needs.
- Use a calendar when visual date selection or ranges are necessary.
- Use a dedicated scheduling flow for complex recurrence, timezone, or availability.

## Compact calendar rules

- Keep month and year context visible.
- Make previous/next controls comfortably tappable.
- Distinguish today, selected date, range start/end, unavailable dates, and focus.
- Do not rely on color alone.
- Keep weekday labels and dates aligned.
- Prevent the calendar from extending beyond the viewport.
- Use a sheet or full-screen mode when a popover cannot fit safely.
- Keep clear/cancel/done behavior explicit.

## Date range

Show the selected start/end in text. Clarify whether end dates are inclusive. Handle invalid ranges, timezone, locale, and unavailable dates. Do not make users remember the first date after navigating months.

## Time

Use local conventions, locale-aware formatting, and timezone labels when ambiguity matters. Avoid showing relative time without a path to the exact timestamp when exactness is important.
