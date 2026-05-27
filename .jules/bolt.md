## 2026-05-27 - Image Optimization for Poker Chips
**Learning:** High-resolution JPEG assets (1000x1000) were being used for small UI icons (22px-50px), causing a ~5.2MB payload for a simple utility app.
**Action:** Resize assets to 200x200 and convert to WebP to achieve ~98% reduction in asset size while maintaining visual quality for high-DPI displays.
