# Mobile responsive acceptance checklist

## Structure

- [ ] The first viewport communicates context, primary object/state, and next action.
- [ ] Each desktop region has a documented compact transformation.
- [ ] Semantic and focus order match the intended reading/action order.
- [ ] Essential content is not hidden solely because it does not fit.

## Layout

- [ ] No unintended page-level horizontal scrolling occurs.
- [ ] Intermediate widths were inspected, not only named breakpoints.
- [ ] Long strings, localization, zoom, and text spacing do not clip content.
- [ ] Fixed/sticky regions do not obscure content or focus.
- [ ] Safe-area and dynamic viewport behavior are correct.

## Interaction

- [ ] All tasks work with touch and keyboard.
- [ ] No required action depends on hover, drag, swipe, or long press alone.
- [ ] Targets meet minimum and comfortable size/spacing expectations.
- [ ] Overlays have correct focus, close, back, and scroll behavior.

## Forms

- [ ] Labels, input types, input modes, and autocomplete are appropriate.
- [ ] The virtual keyboard does not cover focused fields or submit actions.
- [ ] Values persist after recoverable errors.
- [ ] Validation and async states remain understandable.

## Data and media

- [ ] Tables preserve the actual comparison/lookup task.
- [ ] Charts remain legible and operable without hover.
- [ ] Images/media use responsive delivery and reserved dimensions.
- [ ] Intentional scroll regions are contained and discoverable.

## Evidence

- [ ] Required viewport matrix completed.
- [ ] 200% zoom/reflow tested.
- [ ] Portrait and landscape tested.
- [ ] Empty/loading/error/dense states tested.
- [ ] Automated and manual evidence recorded with limitations.
