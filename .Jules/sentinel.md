## 2026-06-16 - [DOM-based XSS via localStorage]
**Vulnerability:** Data retrieved from `localStorage` (like player buy-ins and chip counts) was being injected directly into HTML input `value` attributes via string concatenation in JavaScript without being passed through `escapeHTML()`.
**Learning:** Even data that is expected to be numeric (like buy-in amounts) can be manipulated in `localStorage` to contain XSS payloads (e.g., `10" onfocus="alert(1)" autofocus="`).
**Prevention:** Always use `escapeHTML()` when injecting dynamic data from ANY source (including `localStorage`) into template literals that are used for `innerHTML` or attribute values.
