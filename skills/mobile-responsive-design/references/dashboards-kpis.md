# Dashboards and KPIs

## Start with the monitoring question

A dashboard is not a collection of equally important cards. Determine:

- what decision the user makes;
- what conditions require attention;
- which metric changes that decision;
- what timeframe and comparison baseline matter;
- what action follows an abnormal value.

## Mobile dashboard order

A common compact sequence is:

1. page context and timeframe;
2. critical alert or status;
3. one to three top KPIs;
4. primary action or investigation path;
5. trend or breakdown;
6. detailed records;
7. secondary metrics and configuration.

Do not force this sequence when the product task differs.

## KPI card rules

A KPI should include enough context to be meaningful:

- label;
- current value;
- unit;
- comparison or timeframe when needed;
- direction/trend only when meaningful;
- status or threshold if actionable;
- path to explanation or records.

Avoid decorative deltas with no baseline. Avoid showing every metric with equal size, color, and elevation.

## Grid behavior

- One column is safest for complex cards.
- Two columns can work for short, comparable KPIs with predictable content.
- Do not use two columns when labels, values, localization, or accessibility text will clip.
- Cards should grow with content.
- Keep aligned gutters and avoid tiny internal padding.

## Charts and records

Summaries should lead to investigation. Pair charts with textual summaries and a route to underlying records. Preserve timeframe, filters, and selected series when moving between summary and detail.

## Refresh and freshness

Show data freshness when stale information changes decisions. Do not use live animation as a substitute for a clear updated timestamp or status.
