## 2026-04-08 - Flask Security Hardening
**Vulnerability:** Information leakage through raw exception messages and lack of Content Security Policy.
**Learning:** Returning `str(e)` in Flask JSON responses can expose internal application logic or stack traces to clients.
**Prevention:** Always use generic error messages for client-facing responses and implement CSP via `@app.after_request` to enforce resource loading policies.

## 2026-06-11 - localStorage XSS in Template Literals
**Vulnerability:** XSS via data stored in `localStorage` injected directly into HTML attributes using template literals.
**Learning:** `localStorage` is not a trusted source and can be manipulated by attackers. Data retrieved from it must be escaped before being used in `innerHTML` or attribute injection, even if it was originally entered by the user.
**Prevention:** Always wrap variables from `localStorage` in `escapeHTML()` when using them in client-side template rendering.
