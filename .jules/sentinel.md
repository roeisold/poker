## 2026-04-08 - Flask Security Hardening
**Vulnerability:** Information leakage through raw exception messages and lack of Content Security Policy.
**Learning:** Returning `str(e)` in Flask JSON responses can expose internal application logic or stack traces to clients.
**Prevention:** Always use generic error messages for client-facing responses and implement CSP via `@app.after_request` to enforce resource loading policies.

## 2026-05-30 - Robust Input Validation in Flask
**Vulnerability:** Denial of Service (DoS) and data integrity issues due to lack of server-side validation on JSON payloads.
**Learning:** Using `request.get_json(silent=True)` in Flask allows for custom error handling of malformed JSON, which is preferable to the default 400 error raised by `request.json` when you want to provide specific security-conscious feedback.
**Prevention:** Always perform strict type and structure validation on the backend. Enforce resource limits (e.g., max players) and check for data integrity (e.g., duplicate names) to prevent DoS and logic errors.
