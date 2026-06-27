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

## 2026-06-27 - [Optimizing UI Assets with WebP and Resizing]
**Learning:** High-resolution JPEG assets (1000x1000) for small UI elements (50x50) create unnecessary bandwidth overhead. Converting to WebP and resizing to an appropriate scale (200x200 for high-DPI) dramatically reduces payload size without perceptible quality loss.
**Action:** Always audit asset dimensions and formats. Favor WebP and right-sized assets for UI components.

**Performance Impact:**
- **What:** Migrated poker chip assets from 1000x1000 JPEGs to 200x200 WebP (quality 80).
- **Why:** The original 13 images totaled ~5.2MB, which is excessive for a simple utility app.
- **Measurement:**
    - Total asset size reduced from ~5.2MB to ~60KB (>98% reduction).
    - Significantly faster initial load and reduced memory footprint.
