## 2026-04-08 - Flask Security Hardening
**Vulnerability:** Information leakage through raw exception messages and lack of Content Security Policy.
**Learning:** Returning `str(e)` in Flask JSON responses can expose internal application logic or stack traces to clients.
**Prevention:** Always use generic error messages for client-facing responses and implement CSP via `@app.after_request` to enforce resource loading policies.

## 2026-06-06 - Defensive Input Validation and Client-Side Persistence Security
**Vulnerability:** Lack of server-side type validation and missing escaping for data retrieved from client-side persistence (localStorage).
**Learning:** Server-side endpoints must not assume the structure or types of JSON payloads, even if they match frontend logic, as they can be bypassed to cause DoS or internal logic failures. Additionally, data from localStorage should be treated as untrusted user input and escaped before DOM injection.
**Prevention:** Implement strict type checking (isinstance), size limits (e.g., max players), and always use escape functions for dynamic data in templates, regardless of the source.
