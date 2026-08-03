# Mobile form and keyboard

**Desktop:** two-column account form with a fixed save bar.  
**Failure:** the virtual keyboard covers the last field and save button; error text clips inside fixed-height rows.

**Decision:** use one column, persistent labels, correct autocomplete/input modes, content-growing fields, in-flow submit on compact widths, and a summary that links to invalid fields. Preserve entered values after server errors.

**Verification:** focus every field with the keyboard open, password manager, long errors, landscape, and repeated submission.
