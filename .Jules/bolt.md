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

## 2026-07-03 - [Image Optimization with WebP]
**Learning:** Serving 1000x1000 JPGs for 22px-50px icons is a significant performance bottleneck. Converting them to 200x200 WebPs with 85% quality reduced the total asset size from 5.16MB to 67KB (~98.7% reduction) without noticeable quality loss at the intended display size.
**Action:** Always audit asset dimensions against their display size and prefer modern formats like WebP for photographic/complex assets.
