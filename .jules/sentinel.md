## 2026-04-08 - Flask Security Hardening
**Vulnerability:** Information leakage through raw exception messages and lack of Content Security Policy.
**Learning:** Returning `str(e)` in Flask JSON responses can expose internal application logic or stack traces to clients.
**Prevention:** Always use generic error messages for client-facing responses and implement CSP via `@app.after_request` to enforce resource loading policies.

## 2026-06-27 - DOM-based XSS via LocalStorage
**Vulnerability:** Application data retrieved from `localStorage` was injected into HTML `value` attributes using `innerHTML` templates without escaping.
**Learning:** Even if data is "locally" stored, it must be treated as untrusted if it can be manipulated by users or other scripts. Injecting raw strings into `innerHTML` for input values is a common XSS vector.
**Prevention:** Always wrap dynamic data in `escapeHTML()` before including it in string-based HTML templates, especially when setting attribute values like `value`.
