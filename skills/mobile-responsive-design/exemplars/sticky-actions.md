# Sticky mobile action bar

**Context:** checkout review has a primary Pay action.  
**Risk:** a fixed bar overlaps content, home indicator, errors, and focused controls.

**Decision:** use a safe-area-aware sticky action only after confirming the primary action benefits from persistence. Reserve matching content space, include total/consequence, avoid covering errors, and fall back to in-flow behavior when the virtual keyboard opens.

**Verification:** safe area, keyboard, landscape, 200% zoom, error state, and double-submit prevention.
