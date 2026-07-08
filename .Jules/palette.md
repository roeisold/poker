# Palette's Journal - Poker Debt Settler

## 2025-01-24 - Layout Robustness and Validation
**Learning:** Absolute positioning for interactive elements like removal buttons can create "dead zones" or "ghost click areas" that confuse users, especially on smaller screens or dynamic layouts. Using a dedicated grid column is more reliable.
**Action:** Always prefer grid or flexbox for alignment over absolute positioning for interactive elements.

## 2025-01-24 - Duplicate Data Prevention
**Learning:** Preventing duplicate names at the entry point is a simple but high-impact UX win that prevents downstream calculation errors and user confusion.
**Action:** Implement case-insensitive duplicate checks for list-based inputs.

## 2026-07-08 - Accessible Semantic Headings
**Learning:** While Bootstrap utility classes (like `.h4`, `.h5`) can control the visual size of headings, it's critical for accessibility (SEO and Screen Readers) to use correct semantic tags (like `h2`, `h3`) to maintain a proper document hierarchy.
**Action:** Always audit heading levels and use semantic tags (h1-h6) in order, using CSS classes to match the intended visual design.
