## 2026-04-08 - Flask Security Hardening
**Vulnerability:** Information leakage through raw exception messages and lack of Content Security Policy.
**Learning:** Returning `str(e)` in Flask JSON responses can expose internal application logic or stack traces to clients.
**Prevention:** Always use generic error messages for client-facing responses and implement CSP via `@app.after_request` to enforce resource loading policies.

## 2026-07-06 - DOM-based XSS via LocalStorage
**Vulnerability:** User-controlled data from `localStorage` was injected into HTML `value` attributes without escaping.
**Learning:** Even data stored client-side in `localStorage` should be treated as untrusted, as it can be manipulated by an attacker (e.g., via a separate XSS or physical access) to achieve persistent DOM-based XSS.
**Prevention:** Always wrap dynamic data in escaping functions like `escapeHTML()` before injecting it into the DOM, regardless of its source.
