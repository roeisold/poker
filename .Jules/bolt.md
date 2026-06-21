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

## 2025-05-16 - [WebP Image Optimization]
**Learning:** Migrating static assets from heavy formats like JPEG to optimized ones like WebP significantly reduces the initial payload. For this app, resizing to 200x200 and using 80% quality was the sweet spot for visual quality vs file size.
**Action:** Always prefer WebP for UI assets. Use Pillow for batch conversion and resizing.

**Performance Impact:**
- **What:** Converted all chip images in `/static` from `.jpg` to `.webp` and resized to 200x200.
- **Why:** The original JPEG images were unnecessarily large (~5.2MB total). Even with caching, the first-time visitor experience was poor.
- **Measurement:**
    - Original Total Payload: ~5.2MB
    - Optimized Total Payload: ~57KB
    - Reduction: ~98.9%
