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

## 2025-05-16 - [WebP Migration for UI Assets]
**Learning:** Migrating from JPEG to WebP for UI assets (like poker chips) can lead to drastic payload reductions (>98% in this case) without visible quality loss, especially when original assets are high-resolution but displayed small.
**Action:** Audit static assets for format and resolution. Use WebP and resize images to their maximum displayed size.

**Performance Impact:**
- **What:** Converted 13 chip images from 1000x1000px JPEG to 200x200px WebP (quality 80).
- **Why:** The application was serving ~5.2MB of unoptimized chip images that were displayed as small icons (22px or 50px).
- **Measurement:**
    - Static directory size reduced from ~5.2MB to ~92KB.
    - First-load payload for images reduced by 98.2%.
    - Verified all 13 assets return 200 OK and render correctly in templates.
