## 2026-04-08 - Flask Security Hardening
**Vulnerability:** Information leakage through raw exception messages and lack of Content Security Policy.
**Learning:** Returning `str(e)` in Flask JSON responses can expose internal application logic or stack traces to clients.
**Prevention:** Always use generic error messages for client-facing responses and implement CSP via `@app.after_request` to enforce resource loading policies.

## 2026-06-19 - Incomplete XSS Protection in Templates
**Vulnerability:** XSS via unescaped values from `localStorage` in dynamic HTML templates.
**Learning:** Even if some fields (like names) are escaped, other fields (like buy-in amounts or chip counts) can be vectors for XSS if they are injected into `innerHTML` without escaping. Users can easily manipulate `localStorage` to inject malicious payloads into these fields.
**Prevention:** Every dynamic value injected into a template literal for `innerHTML` or attribute values must be passed through `escapeHTML()`, regardless of its expected type (e.g., number).
