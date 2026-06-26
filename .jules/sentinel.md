## 2026-04-08 - Flask Security Hardening
**Vulnerability:** Information leakage through raw exception messages and lack of Content Security Policy.
**Learning:** Returning `str(e)` in Flask JSON responses can expose internal application logic or stack traces to clients.
**Prevention:** Always use generic error messages for client-facing responses and implement CSP via `@app.after_request` to enforce resource loading policies.

## 2026-06-26 - DOM-based XSS via localStorage
**Vulnerability:** User-controlled data in `localStorage` (`buyIn`, `chipCount`, `chipValues`) was injected into HTML input `value` attributes without escaping.
**Learning:** Even data expected to be numeric can be manipulated in `localStorage` to contain XSS payloads. `localStorage` should be treated as an untrusted source.
**Prevention:** Always use `escapeHTML()` when injecting any data from `localStorage` into the DOM, particularly within template strings.
