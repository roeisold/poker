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

## 2026-06-13 - [JPEG to WebP Image Migration]
**Learning:** Migrating high-resolution JPEG UI assets (e.g., 1000x1000px) to optimized WebP format (e.g., 200x200px) can reduce the application's initial payload by over 98% (from ~5.2MB to ~60KB) without perceptible loss in visual quality for small UI thumbnails. Using `img.thumbnail()` in Pillow is superior to `img.resize()` as it preserves the original aspect ratio.
**Action:** Always audit static image assets for dimensions and format; prioritize WebP for all UI-decorative elements.
