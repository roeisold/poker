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

## 2026-06-09 - [Optimized Chip Assets]
**Learning:** Migrating from large JPEG assets to optimized WebP format significantly reduces the initial payload size without sacrificing visual quality for small UI elements.
**Action:** Use WebP with quality=80 and appropriate dimensions (200x200) for static chip images to minimize bandwidth and speed up page load.

**Performance Impact:**
- **What:** Converted 13 JPEG chip images to WebP and resized them to 200x200.
- **Why:** The original JPEGs totaled 5.2MB, which is excessive for small chip icons.
- **Measurement:**
    - Original size: ~5.2MB
    - Optimized size: ~88KB
    - Total reduction: >98%
    - Faster first-paint and reduced data usage for users.
