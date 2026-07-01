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

## 2026-07-01 - [Optimized Image Assets]
**Learning:** Serving oversized high-resolution images (1000x1000) for small UI elements (22px-50px) is a significant performance bottleneck. Converting to a modern format like WebP and resizing to an appropriate scale (200x200 for High-DPI) drastically reduces payload size without sacrificing visual quality.
**Action:** Always audit image dimensions against their actual display size in the UI and prefer WebP for web assets.

**Performance Impact:**
- **What:** Resized poker chip images from 1000x1000 to 200x200 and converted from JPG to WebP.
- **Why:** The ~5.2MB initial payload was excessive for a simple utility app.
- **Measurement:**
    - Original: ~5.2MB (JPG)
    - Optimized: ~104KB (WebP)
    - Impact: ~98% reduction in image payload size, significantly improving initial load time and reducing data usage.
