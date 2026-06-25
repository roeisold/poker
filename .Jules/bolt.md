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

## 2026-06-25 - [WebP Migration and Image Resizing]
**Learning:** Migrating high-resolution JPEGs (1000x1000) to optimized WebP (200x200) can yield massive payload reductions (98%+) while maintaining sufficient visual quality for UI icons.
**Action:** Audit static assets for unnecessarily high resolutions and prefer WebP for web-optimized assets.

**Performance Impact:**
- **What:** Resized 13 chip images from 1000x1000 to 200x200 and converted to WebP (quality=80).
- **Why:** The 5.2MB initial payload was dominated by oversized JPEG images.
- **Measurement:** Total static asset size reduced from 5.2MB to ~57KB.
