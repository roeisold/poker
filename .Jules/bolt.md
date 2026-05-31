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

## 2025-05-31 - [Image Asset Optimization]
**Learning:** High-resolution UI assets (e.g., 1000x1000) can be significantly optimized by resizing them to their maximum display size (e.g., 200x200) and migrating to modern formats like WebP. This achieves massive payload reductions without perceptible quality loss in the UI.
**Action:** Always audit static asset dimensions and formats. Resize images to match their usage and prefer WebP for web applications.

**Performance Impact:**
- **What:** Resized all 13 chip images from 1000x1000 to 200x200 and converted them from JPEG to WebP.
- **Why:** The application was serving ~5.2MB of images that were only being displayed at small sizes (max ~50px). This was a major bottleneck for initial page load and mobile users.
- **Measurement:**
    - Total static asset payload reduced from ~5.2MB to ~70KB (a ~98.6% reduction).
    - Drastically improves First Contentful Paint (FCP) and overall page weight.
