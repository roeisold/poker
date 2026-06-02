# Palette's Journal - Poker Debt Settler

## 2025-01-24 - Layout Robustness and Validation
**Learning:** Absolute positioning for interactive elements like removal buttons can create "dead zones" or "ghost click areas" that confuse users, especially on smaller screens or dynamic layouts. Using a dedicated grid column is more reliable.
**Action:** Always prefer grid or flexbox for alignment over absolute positioning for interactive elements.

## 2025-01-24 - Duplicate Data Prevention
**Learning:** Preventing duplicate names at the entry point is a simple but high-impact UX win that prevents downstream calculation errors and user confusion.
**Action:** Implement case-insensitive duplicate checks for list-based inputs.

## 2025-01-24 - Copy-to-Clipboard Success Feedback
**Learning:** Success feedback for copy-to-clipboard actions should involve a temporary UI state change (e.g., button text becomes "✅ Copied!", color shift to `btn-success`) for 2 seconds to provide clear user confirmation.
**Action:** Apply this pattern to all clipboard-related interactions.
