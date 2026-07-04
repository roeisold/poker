## 2026-04-08 - Flask Security Hardening
**Vulnerability:** Information leakage through raw exception messages and lack of Content Security Policy.
**Learning:** Returning `str(e)` in Flask JSON responses can expose internal application logic or stack traces to clients.
**Prevention:** Always use generic error messages for client-facing responses and implement CSP via `@app.after_request` to enforce resource loading policies.

## 2026-07-04 - DOM-based XSS via localStorage
**Vulnerability:** Malicious data in `localStorage` injected into HTML attributes without escaping.
**Learning:** Even if the application doesn't explicitly accept user input for certain fields (like chip values), data loaded from client-side storage must be treated as untrusted and escaped before being rendered in the DOM.
**Prevention:** Always wrap variables from `localStorage` in `escapeHTML()` when using them to build dynamic HTML strings, especially for `value` attributes of input elements.
