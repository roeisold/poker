# Palette's Journal - Poker Debt Settler

## 2025-01-24 - Layout Robustness and Validation
**Learning:** Absolute positioning for interactive elements like removal buttons can create "dead zones" or "ghost click areas" that confuse users, especially on smaller screens or dynamic layouts. Using a dedicated grid column is more reliable.
**Action:** Always prefer grid or flexbox for alignment over absolute positioning for interactive elements.

## 2025-01-24 - Duplicate Data Prevention
**Learning:** Preventing duplicate names at the entry point is a simple but high-impact UX win that prevents downstream calculation errors and user confusion.
**Action:** Implement case-insensitive duplicate checks for list-based inputs.

## 2026-06-04 - Semantic HTML vs. Custom Wrappers
**Learning:** While custom JS-based input wrappers can provide more styling control, they often break standard accessibility patterns (like label-to-input association). Semantic <label> elements with visually-hidden classes provide the same visual result while ensuring screen reader support.
**Action:** Always prioritize semantic <label> elements over custom focus-handling wrappers.
