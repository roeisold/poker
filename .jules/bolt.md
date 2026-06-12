
## 2026-06-12 - [WebP Migration & Loop Optimization]
**Learning:** Migrating high-resolution JPEGs to optimized WebP format (with thumbnailing) can reduce static asset payload by over 98% without noticeable quality loss for UI elements like chip icons. Additionally, pre-calculating constant values outside of loops in Flask handlers significantly reduces redundant O(n) dictionary lookups and generator overhead.
**Action:** Always prefer WebP for UI assets and audit hot loops for redundant dictionary/object lookups.
