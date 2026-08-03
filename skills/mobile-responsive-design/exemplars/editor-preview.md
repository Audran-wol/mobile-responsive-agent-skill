# Editor and preview

**Desktop:** side-by-side editor and live preview.  
**Failure:** two narrow columns are unusable on a phone.

**Decision:** use an Edit/Preview segmented switch at compact widths, preserve scroll and draft state between modes, and keep validation accessible from Edit. Enable split view only when the container has enough width.

**Verification:** unsaved changes, keyboard open, preview refresh, back navigation, and intermediate tablet widths.
