## 2026-04-08 - Flask Security Hardening
**Vulnerability:** Information leakage through raw exception messages and lack of Content Security Policy.
**Learning:** Returning `str(e)` in Flask JSON responses can expose internal application logic or stack traces to clients.
**Prevention:** Always use generic error messages for client-facing responses and implement CSP via `@app.after_request` to enforce resource loading policies.

## 2026-06-25 - DOM-based XSS via localStorage
**Vulnerability:** User-controlled values stored in `localStorage` (like `buyIn`, `chipCount`, and `chipValues`) were injected into HTML `value` attributes using unescaped template literals.
**Learning:** Even fields expected to be numeric can be manipulated in `localStorage` to contain XSS payloads. Browser auto-decoding of data attributes can also lead to issues if not carefully handled.
**Prevention:** Always wrap any data retrieved from `localStorage` or other client-side storage in an escaping function (like `escapeHTML()`) before injecting it into the DOM, regardless of its expected type.
