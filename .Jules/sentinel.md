## 2026-06-14 - DOM-based XSS via localStorage
**Vulnerability:** User-controlled data in `localStorage` (like `buyIn`, `chipCounts`, or `chipValues`) was being injected directly into the DOM using `innerHTML` or HTML attribute values without sanitization.
**Learning:** Even data that is "expected" to be numeric can be manipulated in `localStorage` to contain malicious payloads. `localStorage` should be treated as untrusted input.
**Prevention:** Always use `escapeHTML()` or similar sanitization functions when injecting any data from `localStorage` into template literals for `innerHTML` or attribute values.
