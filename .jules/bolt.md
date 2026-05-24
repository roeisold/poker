## 2026-05-24 - Image Asset Optimization
**Learning:** Migrating from unoptimized JPGs to WebP and resizing them to match their UI display size (e.g., 200x200) can achieve ~98% reduction in asset payload. Adding `loading="lazy"` further improves perceived performance by deferring off-screen asset loads.
**Action:** Always check the `static/` directory for high-resolution images that are displayed at smaller sizes in the UI and convert them to more efficient formats like WebP.
