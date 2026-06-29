## 2026-04-08 - Flask Security Hardening
**Vulnerability:** Information leakage through raw exception messages and lack of Content Security Policy.
**Learning:** Returning `str(e)` in Flask JSON responses can expose internal application logic or stack traces to clients.
**Prevention:** Always use generic error messages for client-facing responses and implement CSP via `@app.after_request` to enforce resource loading policies.

## 2026-06-29 - DOM-based XSS via localStorage
**Vulnerability:** User-controlled data in `localStorage` was being directly injected into HTML `value` attributes in `index.html` and `chip_setup.html` using template literals, allowing attribute breakout and execution of arbitrary JavaScript.
**Learning:** Even data perceived as "local" like `localStorage` must be treated as untrusted, especially in applications where `localStorage` might be shared or manipulated by other scripts or through other XSS vulnerabilities.
**Prevention:** Always wrap dynamic data in escaping functions like `escapeHTML()` before injecting it into the DOM, particularly when it goes into attributes or `innerHTML`.
