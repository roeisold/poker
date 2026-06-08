## 2026-04-08 - Flask Security Hardening
**Vulnerability:** Information leakage through raw exception messages and lack of Content Security Policy.
**Learning:** Returning `str(e)` in Flask JSON responses can expose internal application logic or stack traces to clients.
**Prevention:** Always use generic error messages for client-facing responses and implement CSP via `@app.after_request` to enforce resource loading policies.

## 2026-06-08 - Input Validation and Header Hardening
**Vulnerability:** Lack of strict type checking in API endpoints and missing security headers (MIME-sniffing, Clickjacking).
**Learning:** Implicit trust in the structure of JSON payloads from the frontend makes backend logic fragile. Providing unexpected types (e.g., a list instead of a dictionary) can cause internal server errors or unexpected behavior.
**Prevention:** Use `request.get_json(silent=True)` for safer JSON parsing and perform explicit `isinstance` checks on all required fields before processing. Enforce security headers (X-Content-Type-Options, X-Frame-Options) globally.
