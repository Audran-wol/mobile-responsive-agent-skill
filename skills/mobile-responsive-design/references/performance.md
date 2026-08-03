# Mobile responsive performance

## Performance is part of usability

A layout that technically fits but responds slowly or shifts during interaction is not a good mobile experience.

## Images

- deliver sizes appropriate to the rendered width;
- set width/height or aspect ratio;
- prioritize only the actual above-the-fold image;
- lazy-load offscreen media without lazy-loading the primary content;
- avoid heavy desktop art hidden at compact widths.

## JavaScript

- keep static layout and content server-rendered or HTML-first where possible;
- split heavy editors, charts, maps, and optional panels;
- avoid client-side viewport checks when CSS can express the behavior;
- do not render separate full desktop and mobile trees and hide one;
- debounce or avoid resize work; prefer ResizeObserver where component measurement is truly required.

## Interaction

Measure Interaction to Next Paint for filters, menus, typing, drag/scroll, and table actions. Long main-thread tasks are especially visible on mid-range phones.

## Layout stability

Reserve media, ads, banners, skeletons, and async content space. Responsive changes should not cause unexpected shifts while the user is about to tap.

## Network and data

Test slow and intermittent conditions. Preserve entered content and offer retry paths. Do not block the whole interface while loading secondary mobile content.
