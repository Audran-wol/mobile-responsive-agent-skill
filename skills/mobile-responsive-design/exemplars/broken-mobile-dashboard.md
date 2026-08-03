# Exemplar: desktop dashboard broken on mobile

## Symptoms

- global navigation is clipped;
- two-column KPI cards fit only because text is small;
- a record table extends beyond the viewport;
- a desktop history popover begins outside the screen;
- a calendar dialog covers the whole page without compact interaction logic.

## Wrong response

- add `overflow-x-hidden` to the page;
- reduce font size;
- hide the last navigation item;
- make the table horizontally scroll without preserving identifiers;
- change popover width to `calc(100vw - 16px)` while keeping desktop anchoring.

## Correct decision process

1. Define the mobile job: scan opportunities, filter quickly, and start a scrape.
2. Prioritize: current section, scrape action/status, filters, top records, secondary history.
3. Transform:
   - global destinations → stable compact navigation;
   - KPI grid → prioritized one/two-column summary based on content;
   - scanning table → compact record list with detail path;
   - history popover → full-width sheet or route;
   - date popover → filter sheet with presets and calendar.
4. Preserve active filter, scroll position, and record detail return state.
5. Verify 320–430px, long titles, overlay open, keyboard, and dense data.
