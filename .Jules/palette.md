# Palette's Journal - Poker Debt Settler

## 2025-01-24 - Layout Robustness and Validation
**Learning:** Absolute positioning for interactive elements like removal buttons can create "dead zones" or "ghost click areas" that confuse users, especially on smaller screens or dynamic layouts. Using a dedicated grid column is more reliable.
**Action:** Always prefer grid or flexbox for alignment over absolute positioning for interactive elements.

## 2025-01-24 - Duplicate Data Prevention
**Learning:** Preventing duplicate names at the entry point is a simple but high-impact UX win that prevents downstream calculation errors and user confusion.
**Action:** Implement case-insensitive duplicate checks for list-based inputs.

## 2026-06-17 - Robust Clipboard Data Extraction
**Learning:** Using `data-*` attributes to store raw values for clipboard functionality is far superior to scraping `innerText`. It prevents issues with HTML formatting (like `<b>` tags) and ensures consistent formatting in the copied text.
**Action:** Always use data attributes for elements whose content needs to be programmatically extracted for "Copy to Clipboard" features.

## 2026-06-17 - Interactive Feedback Patterns
**Learning:** Providing immediate, in-place visual feedback for actions like "Copy" (changing button text and color) provides much higher confidence to the user than a silent success or a generic toast.
**Action:** Use temporary state changes (e.g., 2-second text/class swap) for discrete successful interactions.
