## 2026-04-08 - Flask Security Hardening
**Vulnerability:** Information leakage through raw exception messages and lack of Content Security Policy.
**Learning:** Returning `str(e)` in Flask JSON responses can expose internal application logic or stack traces to clients.
**Prevention:** Always use generic error messages for client-facing responses and implement CSP via `@app.after_request` to enforce resource loading policies.

## 2026-07-03 - DOM-based XSS via localStorage
**Vulnerability:** Malicious data in `localStorage` (e.g., `buyIn`, `chipCount`, `chipValues`) was injected into HTML `value` attributes using `innerHTML` without escaping.
**Learning:** Client-side persistence mechanisms like `localStorage` should be treated as untrusted input, even if the application itself is the primary writer. Attackers can manipulate `localStorage` via other XSS vulnerabilities or physical access.
**Prevention:** Always wrap variables in `escapeHTML()` before injecting them into the DOM, especially when using template literals with `innerHTML`.
