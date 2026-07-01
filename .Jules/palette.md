# Palette's Journal - Poker Debt Settler

## 2025-01-24 - Layout Robustness and Validation
**Learning:** Absolute positioning for interactive elements like removal buttons can create "dead zones" or "ghost click areas" that confuse users, especially on smaller screens or dynamic layouts. Using a dedicated grid column is more reliable.
**Action:** Always prefer grid or flexbox for alignment over absolute positioning for interactive elements.

## 2025-01-24 - Duplicate Data Prevention
**Learning:** Preventing duplicate names at the entry point is a simple but high-impact UX win that prevents downstream calculation errors and user confusion.
**Action:** Implement case-insensitive duplicate checks for list-based inputs.

## 2026-07-01 - Copy-to-Clipboard with Visual Feedback
**Learning:** Providing immediate, in-place visual feedback for "Copy to Clipboard" actions (like changing button text and color) significantly improves user confidence that the action succeeded, reducing repetitive clicks. Using data attributes for extraction makes the logic resilient to future template changes.
**Action:** Implement "✅ Copied!" state changes with a 2-second timeout for all clipboard actions.
