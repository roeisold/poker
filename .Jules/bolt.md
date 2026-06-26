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

## 2026-06-26 - [JPEG to WebP Migration for UI Assets]
**Learning:** Migrating static UI assets from high-resolution JPEG (1000x1000) to optimized, resized WebP (200x200) results in massive bandwidth savings (98%+) without compromising visual quality for small UI elements.
**Action:** Always audit static image dimensions and formats; prefer WebP for web assets and ensure dimensions match their rendered size.

**Performance Impact:**
- **What:** Converted 13 chip images from JPEG to WebP and resized from 1000x1000 to 200x200 (quality 80).
- **Why:** Original images were excessively large (~350KB-480KB each) for their rendered size (~22px to 50px).
- **Measurement:**
    - Initial payload: ~5.2MB (13 x ~400KB).
    - Optimized payload: ~57KB (13 x ~4.5KB).
    - Bandwidth reduction: >98.9%.
