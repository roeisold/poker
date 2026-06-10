## 2026-04-08 - Flask Security Hardening
**Vulnerability:** Information leakage through raw exception messages and lack of Content Security Policy.
**Learning:** Returning `str(e)` in Flask JSON responses can expose internal application logic or stack traces to clients.
**Prevention:** Always use generic error messages for client-facing responses and implement CSP via `@app.after_request` to enforce resource loading policies.

## 2026-06-10 - XSS via localStorage Tampering
**Vulnerability:** DOM-based XSS when injecting data from `localStorage` into HTML attribute values without escaping.
**Learning:** Even if data is primarily handled client-side, any persistent state (like `localStorage`) should be treated as untrusted input. Injecting it into template literals for `innerHTML` or attribute values (e.g., `value="${val}"`) creates XSS vectors if not properly escaped.
**Prevention:** Always wrap variables in `escapeHTML()` when using them in template literals that are assigned to `innerHTML` or inserted into attribute values.
