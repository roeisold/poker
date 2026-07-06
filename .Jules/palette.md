# Palette's Journal - Poker Debt Settler

## 2025-01-24 - Layout Robustness and Validation
**Learning:** Absolute positioning for interactive elements like removal buttons can create "dead zones" or "ghost click areas" that confuse users, especially on smaller screens or dynamic layouts. Using a dedicated grid column is more reliable.
**Action:** Always prefer grid or flexbox for alignment over absolute positioning for interactive elements.

## 2025-01-24 - Duplicate Data Prevention
**Learning:** Preventing duplicate names at the entry point is a simple but high-impact UX win that prevents downstream calculation errors and user confusion.
**Action:** Implement case-insensitive duplicate checks for list-based inputs.

## 2026-07-06 - Accessible Clipboard Feedback and Semantic Structure
**Learning:** Providing immediate visual and screen-reader-accessible feedback for clipboard actions (like "Copied!") significantly reduces user uncertainty. Additionally, maintaining a semantic header hierarchy (H1 -> H2 -> H3) is crucial for screen reader navigation and overall document accessibility.
**Action:** Always include visual success states for async/clipboard actions and audit heading levels for semantic correctness.
