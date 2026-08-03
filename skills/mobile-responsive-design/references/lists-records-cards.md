# Lists, records, and cards

## Choose the representation

### Use a list or compact rows when

- users scan many records;
- repeated alignment improves speed;
- one item leads to a detail view;
- density matters;
- status and identity are the main comparison points.

### Use cards when

- each item is a distinct object with several related attributes;
- images or visual previews are important;
- items need a clear contained action area;
- the number of visible items is moderate;
- the card boundary improves comprehension.

### Do not use cards when

- borders and padding are the only reason;
- users need rapid comparison across many rows;
- cards create large vertical repetition;
- cards are nested inside cards;
- every small metric becomes its own card.

## Row construction

A strong mobile record row has:

- one primary identity zone;
- one state or decision signal;
- concise supporting content;
- predictable action behavior;
- enough vertical separation for tapping and scanning;
- no accidental nested interactive conflicts.

## Selection

For multi-select lists:

- make selection mode explicit;
- show selected count;
- keep bulk actions reachable;
- provide a clear exit/cancel path;
- avoid tiny checkboxes as the only target;
- preserve selection through sorting/filtering only when users expect it.

## Swipe actions

Swipe may accelerate frequent actions but must never be the only path. Use clear reveal, undo for reversible actions, and avoid destructive actions that trigger immediately from an imprecise gesture.

## Infinite scroll versus pagination

Use infinite loading when people browse a feed and item position is not important. Use pagination or explicit loading when users need stable position, totals, repeatable navigation, or batch work. Preserve scroll position when returning from detail.

## Card actions

- One primary card action may be the card itself.
- Nested controls need separate targets and semantics.
- Do not place a full-width invisible link over buttons.
- Keep badges and chips informational unless they are visibly interactive.
