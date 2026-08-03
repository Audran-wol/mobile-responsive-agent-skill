# Content ordering and record anatomy

## Order by user decision, not database schema

A record's field order should match how the user identifies, evaluates, and acts on it.

## Default record anatomy

1. **Identity:** title, person, company, item, event, or object.
2. **Status/urgency:** state, deadline, error, progress, or unread condition.
3. **Primary differentiator:** score, amount, date, owner, match, severity, or another decision-driving value.
4. **Supporting context:** one concise line explaining the record.
5. **Secondary metadata:** location, category, source, timestamps, tags, technical IDs.
6. **Actions:** row opening behavior, frequent secondary action, then overflow/destructive actions.

Do not force status second when identity is meaningless without another field; combine them into one accessible group.

## Mobile list row rules

- The row must be distinguishable from adjacent rows.
- The identity should not be clipped before meaningful differentiation.
- A status badge must have a text label and not rely on color alone.
- One or two high-value metadata items may remain inline; the rest move below, disclose, or enter detail.
- The entire row may open detail when that behavior is clear and does not conflict with nested controls.
- Secondary row actions should not dominate the identity.
- Destructive actions belong in an explicit secondary path unless they are the primary task.

## Jobs and opportunities example

A typical mobile order may be:

1. role/event title;
2. company or organizer and location;
3. match score, deadline, or status;
4. concise description;
5. key tags;
6. secondary metadata and actions.

The correct order depends on whether users scan by deadline, score, location, employer, or category. The skill must determine the scanning key before implementation.

## Notifications example

1. source or actor;
2. event or change;
3. urgency/unread state;
4. timestamp;
5. action or detail.

## Financial record example

1. merchant/account identity;
2. amount and direction;
3. status;
4. date;
5. category or reference;
6. detail/actions.

## Metadata treatment

- Use labels when values are ambiguous.
- Omit repeated labels when the pattern is obvious and accessible.
- Do not show raw technical identifiers in the primary row unless users actively use them.
- Use relative time only when exact time is available in detail and relative wording remains meaningful.
- Avoid long tag clouds; select the few tags that drive decisions.

## Truncation

Truncate only when:

- the leading text reliably differentiates records;
- full text is available through an obvious path;
- truncation does not hide a critical suffix, date, version, or identifier;
- similar records remain distinguishable.

Prefer two-line wrapping over one-line ellipsis for primary identities when space permits.
