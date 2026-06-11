# Palette's Journal - Poker Debt Settler

## 2025-01-24 - Layout Robustness and Validation
**Learning:** Absolute positioning for interactive elements like removal buttons can create "dead zones" or "ghost click areas" that confuse users, especially on smaller screens or dynamic layouts. Using a dedicated grid column is more reliable.
**Action:** Always prefer grid or flexbox for alignment over absolute positioning for interactive elements.

## 2025-01-24 - Duplicate Data Prevention
**Learning:** Preventing duplicate names at the entry point is a simple but high-impact UX win that prevents downstream calculation errors and user confusion.
**Action:** Implement case-insensitive duplicate checks for list-based inputs.

## 2025-01-25 - Robust Data Extraction for Interactions
**Learning:** Scraping the DOM for text to implement features like "Copy to Clipboard" is brittle and prone to breaking when layout or styling changes. Using data attributes provides a stable interface between the HTML and JavaScript logic.
**Action:** Use data attributes (e.g., data-payer, data-amount) to store machine-readable values for interactive features.
