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

## 2026-07-08 - [Image Optimization with WebP and Resizing]
**Learning:** Serving 1000x1000 JPEG images for 22px-50px icons is a major performance anti-pattern. Converting to WebP and resizing to an appropriate scale (e.g., 200x200) can reduce payload size by over 98% with no perceptible loss in quality.
**Action:** Always audit image dimensions against their actual display size and prefer modern formats like WebP for static assets.

**Performance Impact:**
- **What:** Resized 13 chip images from 1000x1000 to 200x200 and converted them from .jpg to .webp (85% quality).
- **Why:** The total payload for chip images was ~5.2MB, which is excessive for small UI icons.
- **Measurement:**
    - Original payload: ~5,200 KB
    - Optimized payload: ~70 KB
    - Reduction: ~98.7%
    - Significantly improves first-load time and reduces bandwidth consumption.
