## 2025-06-10 - Optimized Chip Images
**Learning:** Large JPEG images (~400KB each) were used for poker chips, leading to a total payload of ~5.2MB for 13 assets. Converting them to WebP with 200x200 dimensions and 80% quality reduces the total size to ~60KB without significant visual loss.
**Action:** Always prefer WebP for UI assets and resize them to their maximum display size (e.g., 200x200) to minimize load times.
