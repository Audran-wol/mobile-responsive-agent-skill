# Charts and data visualization

## Preserve the analytical question

Before adapting a chart, state what the user needs to compare or detect. Mobile design may reduce visible series, labels, or controls, but must not change the conclusion or hide important context.

## Compact strategies

- reduce simultaneous series and allow selection;
- move legend items into a scrollable or wrapped control;
- shorten labels only with a way to access the full text;
- use direct labeling when it remains legible;
- offer a focused full-screen chart or landscape mode;
- pair the visual with a concise textual summary and key values;
- simplify grid lines and decoration before shrinking text;
- allow horizontal scrolling for time sequences only when the interaction is clear.

## Interaction

Hover tooltips need tap and keyboard equivalents. Selected data points must have visible state and accessible names. Do not require precision dragging to select a range without alternative controls.

## Canvas and SVG

Set a responsive container and explicit aspect ratio or minimum height. Check label clipping and viewBox behavior. Canvas content needs an accessible textual alternative.

## Performance

Large chart libraries and datasets can be expensive on mobile. Load only required series, aggregate when appropriate, and avoid re-rendering on every scroll or resize event.
