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

## 2025-06-23 - [Static Asset Optimization: WebP + Resizing]
**Learning:** While browser caching handles returning visitors, the initial load remained heavy (~5.2MB) due to oversized 1000x1000px JPEGs being used for small UI elements (22px-50px). Migrating to 200x200px WebP assets provides a massive "first-paint" and "first-load" win.
**Action:** Audit static asset dimensions against their maximum rendered size in the UI. Use WebP for all photographic/complex static assets.

**Performance Impact:**
- **What:** Resized chip images from 1000x1000 to 200x200 and converted from JPEG to WebP (quality 80).
- **Why:** Initial payload was ~5.2MB for 13 chips. Most chips are displayed at 22px or 50px.
- **Measurement:**
    - Total asset size reduced from ~5.2MB to ~58KB (~98.9% reduction).
    - Dramatically improves initial load time on slow connections.
