## 2026-04-08 - Flask Security Hardening
**Vulnerability:** Information leakage through raw exception messages and lack of Content Security Policy.
**Learning:** Returning `str(e)` in Flask JSON responses can expose internal application logic or stack traces to clients.
**Prevention:** Always use generic error messages for client-facing responses and implement CSP via `@app.after_request` to enforce resource loading policies.

## 2026-06-22 - XSS via localStorage Manipulation
**Vulnerability:** XSS in client-side templates when injecting data from `localStorage` into HTML attributes/content via unescaped template literals.
**Learning:** Even fields expected to be numeric (like buy-ins or chip counts) can be manipulated in `localStorage` to contain malicious payloads. `innerHTML` injection of these values without escaping creates an XSS vector.
**Prevention:** Always wrap variables injected into HTML template literals with `escapeHTML()`, even if they are expected to be numeric or non-string types.
