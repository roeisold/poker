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

## 2025-06-06 - [Optimized Image Format and Dimensions]
**Learning:** High-resolution JPEGs (1000x1000) were used as small thumbnails (22px-50px). Converting to WebP and resizing to 200x200 (balanced for both mobile and desktop "large" views) provides a massive payload reduction without visible quality loss.
**Action:** Use `img.thumbnail()` with Pillow to preserve aspect ratios and save as WebP with `quality=80`.

**Performance Impact:**
- **What:** Converted 13 chip images from JPG to WebP and resized from 1000x1000 to 200x200.
- **Why:** Total static asset payload was ~5.3MB for simple icons.
- **Measurement:**
    - Total size reduced from ~5.3MB to ~58KB (~98.9% reduction).
    - Drastically improves initial load time and reduces bandwidth usage for all users.
