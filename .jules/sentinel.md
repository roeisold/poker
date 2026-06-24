## 2026-04-08 - Flask Security Hardening
**Vulnerability:** Information leakage through raw exception messages and lack of Content Security Policy.
**Learning:** Returning `str(e)` in Flask JSON responses can expose internal application logic or stack traces to clients.
**Prevention:** Always use generic error messages for client-facing responses and implement CSP via `@app.after_request` to enforce resource loading policies.

## 2026-06-24 - DOM-based XSS via localStorage
**Vulnerability:** User-controlled data from `localStorage` (buyIn, chipCount, chipValues) was injected into input `value` attributes without escaping.
**Learning:** Data from `localStorage` is mutable by the user and must be treated as untrusted, even if the application logic expects numeric values.
**Prevention:** Always wrap data from `localStorage` in `escapeHTML()` when injecting it into the DOM via template literals or `innerHTML`. Use automated audit scripts to detect unescaped injections of known sensitive data sources.
