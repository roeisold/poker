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

## 2025-05-16 - [WebP Migration and Image Resizing]
**Learning:** Converting high-resolution JPEG UI assets (1000x1000) to resized WebPs (200x200) with 80% quality resulted in a ~98.2% reduction in total asset payload (5.2MB to 96KB) with no perceptible loss in quality for small-scale icons.
**Action:** Always audit asset dimensions and formats; prefer WebP and appropriate scaling for UI icons to minimize LCP and bandwidth.
