# Core responsive principles

## Responsive design is product design

A mobile experience succeeds when people can understand state, make decisions, and complete tasks under constrained space, changing input, interruptions, zoom, orientation, varied content, and imperfect connectivity. Responsive CSS is only one implementation layer.

## Preserve invariants, not desktop geometry

Preserve:

- user goal and task completion;
- content meaning and relationships;
- current state, urgency, and consequence;
- permissions and required actions;
- semantic and accessibility relationships;
- product identity and trusted conventions.

Allow the following to change:

- ordering;
- grouping;
- density;
- navigation pattern;
- component type;
- disclosure;
- persistence of controls;
- number of simultaneous panes.

## Use constrained space to reveal priority

Compact design forces explicit answers to “what matters first?” and “what can wait?” A mobile layout that merely follows desktop source order usually preserves implementation history rather than user priority.

## Adapt at three levels

1. **Product level:** task, priority, and information architecture.
2. **Component level:** list, table, card, sheet, toolbar, chart, or form behavior.
3. **CSS level:** intrinsic sizing, wrapping, queries, and viewport handling.

Skipping product and component decisions produces technically responsive but poor mobile experiences.

## Preserve relationships intentionally

Vertical stacking is appropriate only when sequence preserves meaning. Comparison, timelines, maps, editors, charts, and multi-object monitoring may require contained scrolling, focus modes, summaries, or alternate views.

## Use familiar patterns without surrendering product judgment

Apple HIG, Material Design, Fluent, Carbon, USWDS, Atlassian, and Salesforce provide tested conventions. Treat them as evidence and pattern libraries—not visual templates to copy blindly.

## Verification is part of design

A design is not responsive because the CSS compiles or a single screenshot looks acceptable. Verify behavior across continuous widths, states, input methods, content extremes, zoom, orientation, and mobile browser conditions.
