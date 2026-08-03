# Verification

## Responsive proof requires behavior

Inspect the rendered product, not only source code or generated screenshots.

## Test dimensions

Use the viewport matrix as fixtures, not as breakpoint targets. Resize continuously between them to find intermediate failures.

## Required scenario matrix

For each important route test:

- default populated state;
- maximum realistic density;
- long identity, translated labels, large values, and missing data;
- loading, empty, filtered-empty, and error states;
- overlay open;
- keyboard open for input flows;
- selected/edit mode if applicable;
- portrait and landscape;
- 200% zoom or equivalent 320-CSS-pixel reflow;
- keyboard-only and touch/pointer interaction;
- reduced motion and text-spacing overrides when applicable.

## Product checks

Verify:

- first viewport orientation, state, and primary action;
- information order matches the mobile task;
- P0 content remains available;
- navigation location and back behavior;
- table/list representation matches the task;
- active sort/filter state;
- destructive and secondary action hierarchy;
- scroll position and state restoration after detail;
- every overlay's close, focus, and scroll behavior.

## Technical checks

- `scrollWidth <= clientWidth + tolerance` for the page;
- intentional horizontal regions are contained;
- visible interactive targets meet size rules;
- focused elements remain visible;
- sticky UI reserves space;
- image/chart dimensions do not shift layout;
- no duplicate interactive DOM creates focus or state conflicts;
- semantic landmarks, headings, labels, and names remain correct.

## Real browser testing

Emulation is repeatable but does not fully reproduce mobile browser chrome, keyboards, performance, assistive technology, safe areas, or touch. Test at least one real iOS Safari or Android Chrome device/browser for high-risk input, overlay, sticky, and viewport changes when available.

## Evidence report

Name:

- route and build;
- browser/device or emulation;
- dimensions and zoom;
- states exercised;
- screenshots/recordings;
- passed and failed hard gates;
- quality score;
- limitations and unresolved assumptions.
