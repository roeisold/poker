## 2026-06-18 - Client-Side Attribute Injection from localStorage
**Vulnerability:** DOM-based XSS via attribute injection from data stored in `localStorage`.
**Learning:** Even data that is "local" to the user (like `localStorage`) should be treated as untrusted input. In this app, malicious strings in `localStorage` could break out of HTML `value` attributes because they were injected using template literals and `innerHTML` without escaping.
**Prevention:** Always use a utility like `escapeHTML()` to sanitize any dynamic data before injecting it into HTML strings, even if that data is expected to be numeric or comes from a "trusted" client-side store.
