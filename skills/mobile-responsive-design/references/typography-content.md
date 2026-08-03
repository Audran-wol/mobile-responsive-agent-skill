# Responsive typography and content resilience

## Respect user-controlled sizing

Use `rem` or `em` for text and spacing tied to text. Do not size body text with viewport units alone; this can resist zoom and user preferences.

Fluid headings may use bounded `clamp()` values with a relative component:

```css
.hero-title {
  font-size: clamp(2rem, 1.5rem + 2vw, 4rem);
  line-height: 1.05;
}
```

Test at 200% zoom and with increased default font size.

## Reading width

Long-form prose usually benefits from a constrained line length. Application tables, editors, and dashboards may need wider regions. Do not apply one universal max-width to every surface.

```css
.prose {
  max-inline-size: 68ch;
}
```

## Long and translated content

Test:

- headings twice the expected length;
- long organization and person names;
- unbroken URLs, hashes, and filenames;
- badges with multi-word labels;
- error messages with recovery instructions;
- right-to-left and text expansion where localization is supported.

Avoid fixed heights on text containers. Avoid ellipsis when the hidden portion distinguishes two items or affects a decision.

## Hierarchy on compact screens

Reduce the number of simultaneous type sizes and muted metadata lines. Keep primary object, state, and action clear. Compact does not mean tiny.

## Text-spacing resilience

Check that content and controls remain usable when users override line height, paragraph spacing, letter spacing, and word spacing. Fixed-height buttons, chips, tabs, and cards commonly fail this test.
