## 2026-04-08 - Flask Security Hardening
**Vulnerability:** Information leakage through raw exception messages and lack of Content Security Policy.
**Learning:** Returning `str(e)` in Flask JSON responses can expose internal application logic or stack traces to clients.
**Prevention:** Always use generic error messages for client-facing responses and implement CSP via `@app.after_request` to enforce resource loading policies.

## 2026-06-15 - XSS in Client-Side Templates
**Vulnerability:** Cross-Site Scripting (XSS) via `localStorage` data injection into HTML attributes.
**Learning:** Even if data is expected to be numeric (like buy-ins or chip counts), it must be escaped when injected into HTML template literals if it originates from user-controlled sources like `localStorage`.
**Prevention:** Systematically wrap all dynamic values injected into HTML templates (innerHTML or attributes) with an `escapeHTML()` utility.
