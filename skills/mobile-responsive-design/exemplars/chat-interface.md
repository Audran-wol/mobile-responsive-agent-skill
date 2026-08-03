# Chat and composer transformation

**Desktop:** conversation, source rail, and fixed composer.  
**Failure:** fixed composer plus browser chrome leaves little reading area; source rail is squeezed beside messages.

**Decision:** move sources into a sheet connected to citations, use `min-height: 100dvh`, make the conversation the main scroll region, keep composer height content-driven, and pad for safe area. Ensure focused composer and send control stay visible with the keyboard.

**Verification:** multi-line composer, streaming response, citations, keyboard open, browser chrome changes, and orientation.
