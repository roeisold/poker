# Palette's Journal - Poker Debt Settler

## 2025-01-24 - Layout Robustness and Validation
**Learning:** Absolute positioning for interactive elements like removal buttons can create "dead zones" or "ghost click areas" that confuse users, especially on smaller screens or dynamic layouts. Using a dedicated grid column is more reliable.
**Action:** Always prefer grid or flexbox for alignment over absolute positioning for interactive elements.

## 2025-01-24 - Duplicate Data Prevention
**Learning:** Preventing duplicate names at the entry point is a simple but high-impact UX win that prevents downstream calculation errors and user confusion.
**Action:** Implement case-insensitive duplicate checks for list-based inputs.

## 2026-06-19 - Clipboard and Autofocus UX
**Learning:** For asynchronous utility interactions like copying to clipboard, immediate visual confirmation (e.g., button text change to "✅ Copied!") is essential for a "delightful" experience. Also, using `setTimeout(..., 0)` for focusing dynamic elements ensures the browser has rendered the node before focus is requested.
**Action:** Always provide temporary visual feedback for clipboard actions and use the `setTimeout` pattern for focusing dynamic inputs.
