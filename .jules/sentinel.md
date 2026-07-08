## 2026-04-08 - Flask Security Hardening
**Vulnerability:** Information leakage through raw exception messages and lack of Content Security Policy.
**Learning:** Returning `str(e)` in Flask JSON responses can expose internal application logic or stack traces to clients.
**Prevention:** Always use generic error messages for client-facing responses and implement CSP via `@app.after_request` to enforce resource loading policies.

## 2026-07-08 - DOM-based XSS via localStorage
**Vulnerability:** Malicious data in `localStorage` (e.g., `buyIn`, `chipCount`, `chipValues`) was injected into HTML attribute values without escaping.
**Learning:** Client-side persistence mechanisms like `localStorage` should be treated as untrusted input, especially when used to dynamically populate form fields or UI elements via `innerHTML`.
**Prevention:** Always wrap variables derived from `localStorage` in escaping functions (like `escapeHTML`) before injecting them into the DOM, even when they are expected to be numeric.
