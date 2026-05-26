## 2026-04-08 - Flask Security Hardening
**Vulnerability:** Information leakage through raw exception messages and lack of Content Security Policy.
**Learning:** Returning `str(e)` in Flask JSON responses can expose internal application logic or stack traces to clients.
**Prevention:** Always use generic error messages for client-facing responses and implement CSP via `@app.after_request` to enforce resource loading policies.

## 2026-05-26 - Defensive Input Validation
**Vulnerability:** Denial of Service and logic bypass through unvalidated JSON input.
**Learning:** Relying solely on frontend validation allows attackers to bypass limits (e.g., player counts) or submit malformed data types that can crash calculation logic.
**Prevention:** Implement strict type checking, length limits, and business logic validation (like duplicate name checks) on the backend using `request.get_json(silent=True)`.
