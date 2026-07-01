## 2026-04-08 - Flask Security Hardening
**Vulnerability:** Information leakage through raw exception messages and lack of Content Security Policy.
**Learning:** Returning `str(e)` in Flask JSON responses can expose internal application logic or stack traces to clients.
**Prevention:** Always use generic error messages for client-facing responses and implement CSP via `@app.after_request` to enforce resource loading policies.

## 2026-07-01 - DOM-based XSS via localStorage
**Vulnerability:** Malicious data stored in `localStorage` was injected directly into HTML `value` attributes using template literals without escaping.
**Learning:** Even when the backend is secure, frontend data persistence mechanisms like `localStorage` can be vectors for XSS if the data is treated as trusted when re-hydrating the UI.
**Prevention:** Always wrap dynamic values in an escaping function (like `escapeHTML`) when using `innerHTML` or building HTML strings, regardless of the data source.
