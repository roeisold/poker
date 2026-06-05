## 2025-05-15 - [Browser Caching for Static Assets]
**Learning:** In Flask 2.3+, `SEND_FILE_MAX_AGE_DEFAULT` is deprecated. Using an `@app.after_request` handler is the recommended way to set `Cache-Control` headers for static files when they are served by Flask.
**Action:** Always use `@app.after_request` for explicit cache control in modern Flask apps.

**Performance Impact:**
- **What:** Added `Cache-Control: public, max-age=31536000` to all files in `/static`.
- **Why:** The application serves ~5.2MB of chip images. Without caching, these are re-downloaded on every page load (or validated with 304s if ETag is present, which still takes round-trips).
- **Measurement:**
    - Initial load: ~5.2MB transferred.
    - Subsequent loads: 0MB transferred (loaded from disk/memory cache).
    - Reduces load time for returning visitors from seconds (depending on connection) to near-instant for images.

## 2026-06-05 - [WebP Migration for Chip Images]
**Learning:** Migrating from bulk JPEGs to optimized WebP format with appropriate dimensions (200x200) can lead to massive payload reductions (~98%) without perceptible quality loss for small UI elements like poker chips.
**Action:** Always prefer WebP for static UI assets and resize to max required display dimensions.

**Performance Impact:**
- **What:** Converted all chip JPEGs to WebP and resized to 200x200.
- **Why:** The app was serving ~5.2MB of 1000x1000 JPEGs for tiny 22px/50px UI icons.
- **Measurement:**
    - Static directory size reduced from 5.2MB to ~92KB.
    - ~98.2% reduction in initial payload for images.
    - Faster first-paint and reduced bandwidth usage for all users.
