# Palette's Journal - Poker Debt Settler

## 2025-01-24 - Layout Robustness and Validation
**Learning:** Absolute positioning for interactive elements like removal buttons can create "dead zones" or "ghost click areas" that confuse users, especially on smaller screens or dynamic layouts. Using a dedicated grid column is more reliable.
**Action:** Always prefer grid or flexbox for alignment over absolute positioning for interactive elements.

## 2025-01-24 - Duplicate Data Prevention
**Learning:** Preventing duplicate names at the entry point is a simple but high-impact UX win that prevents downstream calculation errors and user confusion.
**Action:** Implement case-insensitive duplicate checks for list-based inputs.

## 2026-06-26 - Interactive Feedback for Clipboard Actions
**Learning:** When a 'Copy to Clipboard' action succeeds, providing immediate visual confirmation (e.g., changing button text to '✅ Copied!' and updating styles) significantly improves user confidence in the action.
**Action:** Always include a temporary state change (e.g., 2-second timeout) for success feedback on copy-to-clipboard buttons.
