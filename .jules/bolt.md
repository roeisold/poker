## 2026-05-26 - Image Optimization with WebP
**Learning:** High-resolution JPEG assets (e.g., ~400KB each) were being used for small UI elements (22px-50px). Converting these to 200x200 WebP files resulted in a ~98.9% reduction in total asset size (5.2MB -> ~60KB) without perceptible quality loss in the UI.
**Action:** Always check for oversized image assets and prefer WebP format with `loading="lazy"` for static UI icons and chips.
