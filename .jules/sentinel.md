## 2026-04-08 - Flask Security Hardening
**Vulnerability:** Information leakage through raw exception messages and lack of Content Security Policy.
**Learning:** Returning `str(e)` in Flask JSON responses can expose internal application logic or stack traces to clients.
**Prevention:** Always use generic error messages for client-facing responses and implement CSP via `@app.after_request` to enforce resource loading policies.

## 2026-06-23 - DOM-based XSS via localStorage
**Vulnerability:** XSS via `localStorage` values for `buyIn`, `chipCount`, and `chipValues` injected into templates.
**Learning:** Data stored in `localStorage` can be easily manipulated by users or malicious scripts. Even if the UI uses `type="number"`, the stored values are strings and can contain malicious payloads that break out of HTML attributes if not escaped.
**Prevention:** Always escape data from `localStorage` before injecting it into the DOM via `innerHTML` or template literals, regardless of the expected data type.
