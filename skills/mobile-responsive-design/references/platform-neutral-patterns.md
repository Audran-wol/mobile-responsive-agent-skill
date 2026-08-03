# Platform-neutral pattern synthesis

This skill does not make web products look like Apple, Android, Microsoft, IBM, Atlassian, Salesforce, or government sites. It synthesizes durable principles from their public design systems.

## Shared principles across mature systems

- adapt layout to available space and user behavior;
- maintain equal access to information across sizes;
- preserve familiar navigation and component behavior;
- use lists for hierarchy and record scanning;
- use tables when tabular comparison is the task;
- reduce columns or provide alternate views when compact space cannot preserve usability;
- keep primary actions clear and secondary actions subordinate;
- use sheets/drawers/routes for scoped secondary tasks;
- use responsive grids, flexible sizing, and progressive disclosure;
- treat accessibility and testing as part of component quality.

## How to use platform guidance

1. Identify the underlying product principle.
2. Check whether it applies to the web task and users.
3. Adapt it to the project's design system and semantics.
4. Verify it on multiple browsers and input modes.
5. Do not copy visual tokens or platform-specific controls without a reason.

## Examples

- Apple lists/tables support hierarchy and navigation; the web implementation may use semantic lists and routes rather than an iOS table view.
- Material adaptive layouts use compact/medium/expanded configurations; the web implementation should select breakpoints based on content and container behavior.
- Fluent emphasizes equal information access across sizes; the mobile layout must not silently remove required capability.
- USWDS responsive tables show that stacked data can work for simple records, but comparison tables may still need contained scrolling.
- Salesforce notes that data tables are not automatically optimized for mobile; responsive CSS alone does not solve task design.
