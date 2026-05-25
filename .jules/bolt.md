## 2026-05-25 - [Aspect Ratio Preservation in Asset Optimization]
**Learning:** Using `img.resize()` without calculating target dimensions can cause visual stretching if source images aren't perfectly square. `img.thumbnail()` is a safer alternative that preserves aspect ratio while ensuring the image fits within the specified bounds.
**Action:** Always prefer `img.thumbnail()` or manually calculate aspect-correct dimensions when resizing assets for performance.
