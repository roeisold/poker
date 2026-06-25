# Palette's Journal - Poker Debt Settler

## 2025-01-24 - Layout Robustness and Validation
**Learning:** Absolute positioning for interactive elements like removal buttons can create "dead zones" or "ghost click areas" that confuse users, especially on smaller screens or dynamic layouts. Using a dedicated grid column is more reliable.
**Action:** Always prefer grid or flexbox for alignment over absolute positioning for interactive elements.

## 2025-01-24 - Duplicate Data Prevention
**Learning:** Preventing duplicate names at the entry point is a simple but high-impact UX win that prevents downstream calculation errors and user confusion.
**Action:** Implement case-insensitive duplicate checks for list-based inputs.

## 2026-06-25 - Robust Data Extraction for Clipboard
**Learning:** Parsing innerText or innerHTML for clipboard features is brittle and prone to breakage if the UI layout changes. Using hidden data attributes (`data-*`) on list items provides a robust "API-like" interface for the frontend to extract clean data for sharing.
**Action:** Always use data attributes to store raw values for features like 'Copy to Clipboard' or 'Share'.
