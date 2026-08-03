# Search, sort, and filters

## Separate the jobs

- **Search** narrows by known terms.
- **Filter** constrains by attributes.
- **Sort** changes order.
- **View controls** change representation or density.

Do not place all of them in one undifferentiated toolbar.

## Mobile priority

1. keep search visible when it is the primary discovery method;
2. keep result count or scope understandable;
3. expose active sort;
4. summarize active filters;
5. move complex filters to a sheet or route;
6. keep clear/reset available.

## Filter sheet

A good compact filter surface:

- has a clear title and close/back action;
- shows logical groups and selected counts;
- supports one internal scroll region;
- keeps apply/result feedback understandable;
- offers clear/reset without accidental destructive styling;
- preserves draft selections if temporarily dismissed when appropriate;
- restores focus and scroll position;
- does not cover the keyboard or hide validation.

Choose instant apply versus explicit apply based on query cost, reversibility, and whether users need to combine several filters before results refresh.

## Filter chips

Use chips for a small number of concise, high-value filters or to summarize active selections. Do not turn dozens of options into a wrapping wall that pushes results far below the fold.

## Date filters

Offer common presets when they cover frequent needs. Use a calendar or date range control only when custom selection is needed. On compact widths, a sheet or dedicated screen is often more robust than a desktop popover.

## State and URL

When appropriate, persist search/filter/sort state in the URL or navigation state so users can return, share, and recover. Do not reset unexpectedly when opening a record and going back.
