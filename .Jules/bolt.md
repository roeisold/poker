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

## 2026-07-06 - [Optimized Image Assets with WebP]
**Learning:** Serving raw, unoptimized high-resolution images (e.g., 5MB total for simple icons) significantly impacts LCP and total payload. Modern formats like WebP combined with proper resizing (200x200 for 22-50px display) can reduce asset size by over 98% without perceived quality loss.
**Action:** Audit static assets for size/dimension mismatches and prefer WebP for web delivery.

**Performance Impact:**
- **What:** Resized poker chip images to 200x200 and converted to WebP.
- **Why:** The original JPEG assets were ~400KB each, totaling ~5.2MB, despite being displayed as small icons (22px to 50px).
- **Measurement:**
    - Reduced total static asset payload from 5.16MB to ~60KB (~99% reduction).
    - Significantly faster page load and reduced memory footprint during DOM rendering.
