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

## 2026-06-30 - [WebP Image Optimization]
**Learning:** Serving 1000x1000 JPEGs for tiny 22px-50px UI icons is a massive performance anti-pattern. Converting to 200x200 WebP with high compression maintains visual quality while drastically reducing payload.
**Action:** Always audit image dimensions against their actual display size in the UI and use modern formats like WebP.

**Performance Impact:**
- **What:** Converted 13 poker chip assets from 1000x1000 JPEGs to 200x200 WebP.
- **Why:** The assets were over 5.2MB in total, which is excessive for a simple payout calculator.
- **Measurement:**
    - Original: ~5,288KB
    - Optimized: ~70KB
    - Savings: ~98.7% reduction in image payload.
