# Dialog transformation

**Desktop:** 720px settings dialog with tabs and a sticky footer.  
**Failure:** on mobile the body has two nested scroll regions and the keyboard covers Save.

**Decision:** use a full-screen dialog at compact widths, one body scroll container, safe-area-aware header, in-flow form action or correctly padded sticky footer, and a tab substitute if labels no longer fit.

**Verification:** escape/back, focus trap and restore, keyboard-open last field, landscape, and long validation.
