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

## 2026-06-17 - [Static Image Optimization to WebP]
**Learning:** Converting high-resolution JPEGs to optimized WebP format with reasonable dimensions (e.g., 200x200) and quality (80) can reduce asset size by over 98% with negligible visual impact on small UI elements like poker chips.
**Action:** When working with static image assets, prioritize WebP format and ensure dimensions match the maximum intended display size to avoid serving unnecessary pixels.
