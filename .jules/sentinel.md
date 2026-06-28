## 2026-04-08 - Flask Security Hardening
**Vulnerability:** Information leakage through raw exception messages and lack of Content Security Policy.
**Learning:** Returning `str(e)` in Flask JSON responses can expose internal application logic or stack traces to clients.
**Prevention:** Always use generic error messages for client-facing responses and implement CSP via `@app.after_request` to enforce resource loading policies.

## 2026-06-28 - DOM-based XSS via localStorage
**Vulnerability:** Malicious payloads in `localStorage` were injected into HTML `value` attributes without escaping.
**Learning:** `localStorage` is an untrusted source of data. Data retrieved from it must be treated as user input and escaped before being rendered into the DOM, even for fields expected to be numeric.
**Prevention:** Always wrap data from `localStorage` in `escapeHTML()` before injecting it into `innerHTML` or attribute values.
