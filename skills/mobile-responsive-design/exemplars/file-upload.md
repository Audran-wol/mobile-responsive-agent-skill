# File upload

**Desktop:** large drag-and-drop zone with file table.  
**Failure:** mobile assumes drag-and-drop and uses tiny file actions.

**Decision:** keep a prominent native file picker, treat drag-and-drop as enhancement, list uploads with clear status and large retry/remove actions, wrap filenames safely, and preserve progress during orientation changes.

**Verification:** long filenames, multiple files, failure/retry, cancellation, and screen-reader status announcements.
