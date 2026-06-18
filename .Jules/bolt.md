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

## 2026-06-18 - [Optimized Chip Images (JPG to WebP)]
**Learning:** Migrating from high-resolution JPEGs to optimized WebP format can yield massive payload reductions for UI assets with minimal visual impact.
**Action:** Always prefer WebP for static UI assets and resize them to their maximum display dimensions to avoid over-fetching.

**Performance Impact:**
- **What:** Converted 13 chip images from 1000x1000 JPGs to 200x200 WebP (quality 80).
- **Why:** The original assets were over 5.2MB in total, which is excessive for small UI icons.
- **Measurement:**
    - Total static asset size reduced from ~5.2MB to ~58KB (98.9% reduction).
    - Significantly faster Time to Interactive (TTI) on slow connections.
