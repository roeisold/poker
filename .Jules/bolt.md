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

## 2026-06-03 - [Image Optimization and WebP Migration]
**Learning:** Resizing high-resolution source images (1000x1000) to their display size (200x200) and migrating to WebP format can achieve massive bandwidth savings (~98% reduction) for UI-heavy applications without sacrificing visual quality.
**Action:** Audit static assets for unnecessarily large dimensions and prefer WebP for all UI-related images. Use `loading="lazy"` for assets that may appear below the fold.

**Performance Impact:**
- **What:** Resized 13 chip images to 200x200 and converted to `.webp`. Added `loading="lazy"` to templates.
- **Why:** The application was serving ~5.2MB of unoptimized `.jpg` images, most of which were displayed at very small sizes (22px to 50px).
- **Measurement:**
    - `static/` directory size: ~5.2MB -> ~100KB (~98% reduction).
    - Reduced initial page load payload significantly.
