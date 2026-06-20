## 2026-04-08 - Flask Security Hardening
**Vulnerability:** Information leakage through raw exception messages and lack of Content Security Policy.
**Learning:** Returning `str(e)` in Flask JSON responses can expose internal application logic or stack traces to clients.
**Prevention:** Always use generic error messages for client-facing responses and implement CSP via `@app.after_request` to enforce resource loading policies.

## 2026-06-20 - Persistent XSS via LocalStorage
**Vulnerability:** XSS via `localStorage` values (`buyIn`, `chipCount`, `chipValues`) injected into HTML attributes using unescaped template literals.
**Learning:** Data stored in `localStorage` is user-controlled and should be treated as untrusted input. Injecting it into the DOM via `innerHTML` without escaping can lead to persistent XSS if the data persists across sessions.
**Prevention:** Always wrap variables in `escapeHTML()` when building HTML strings from dynamic data, even if the data is expected to be numeric.
