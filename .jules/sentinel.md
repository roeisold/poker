## 2026-04-08 - Flask Security Hardening
**Vulnerability:** Information leakage through raw exception messages and lack of Content Security Policy.
**Learning:** Returning `str(e)` in Flask JSON responses can expose internal application logic or stack traces to clients.
**Prevention:** Always use generic error messages for client-facing responses and implement CSP via `@app.after_request` to enforce resource loading policies.

## 2026-04-09 - DOM-based XSS via localStorage
**Vulnerability:** Malicious data in `localStorage` could break out of HTML attributes during template rendering.
**Learning:** Client-side persistence mechanisms like `localStorage` are not inherently safe; data retrieved from them must be treated as untrusted and escaped.
**Prevention:** Always wrap data from `localStorage` in escaping functions (e.g., `escapeHTML()`) before injecting it into HTML strings or DOM attributes.
