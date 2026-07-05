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

## 2026-07-05 - [Optimized Image Assets via Format and Resolution]
**Learning:** Serving raw 1000x1000 high-resolution images as small UI icons (22px-50px) is a significant performance bottleneck. Converting to WebP and resizing to a sensible resolution (200x200) dramatically reduces payload without perceptible quality loss.
**Action:** Always audit image dimensions against their actual display size in the UI and use modern formats like WebP.

**Performance Impact:**
- **What:** Converted 13 poker chip images from 1000x1000 .jpg to 200x200 .webp.
- **Why:** The total image payload was ~5.2MB, which is excessive for a simple utility app.
- **Measurement:**
    - Total asset size reduced from ~5.2MB to ~100KB (~98% reduction).
    - Significantly faster initial load and lower data usage for mobile users.
