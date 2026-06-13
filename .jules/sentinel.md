## 2026-04-08 - Flask Security Hardening
**Vulnerability:** Information leakage through raw exception messages and lack of Content Security Policy.
**Learning:** Returning `str(e)` in Flask JSON responses can expose internal application logic or stack traces to clients.
**Prevention:** Always use generic error messages for client-facing responses and implement CSP via `@app.after_request` to enforce resource loading policies.

## 2026-06-13 - LocalStorage XSS via Template Literals
**Vulnerability:** XSS through unsanitized data injected into HTML templates from localStorage.
**Learning:** Even fields expected to be numeric (buy-in, chip counts) must be escaped when injected into HTML templates (e.g., in `value` attributes) because localStorage data can be easily manipulated by users or malicious scripts.
**Prevention:** Always wrap dynamic data from localStorage in `escapeHTML()` before injecting into template literals used for `innerHTML`.
