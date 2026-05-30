## 2026-05-30 - Massive Asset Over-provisioning
**Learning:** High-resolution JPEG assets (1000x1000) were being served for small UI elements (22px-50px), causing a ~5.2MB initial payload for simple icons. Converting to 200x200 WebP reduced the asset size by ~98.9% without visual degradation.
**Action:** Always audit static asset dimensions against their maximum rendered size in the UI and prefer modern formats like WebP for photographic icons.
