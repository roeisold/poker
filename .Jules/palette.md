# Palette's Journal - Poker Debt Settler

## 2025-01-24 - Layout Robustness and Validation
**Learning:** Absolute positioning for interactive elements like removal buttons can create "dead zones" or "ghost click areas" that confuse users, especially on smaller screens or dynamic layouts. Using a dedicated grid column is more reliable.
**Action:** Always prefer grid or flexbox for alignment over absolute positioning for interactive elements.

## 2025-01-24 - Duplicate Data Prevention
**Learning:** Preventing duplicate names at the entry point is a simple but high-impact UX win that prevents downstream calculation errors and user confusion.
**Action:** Implement case-insensitive duplicate checks for list-based inputs.

## 2025-01-24 - Single Purpose UX Wins
**Learning:** Micro-UX improvements are most effective when they solve a single, specific pain point (e.g., sharing results) without cluttering the PR with unrelated "polish" like mass-adding tooltips, which can lead to scope creep and review overhead.
**Action:** Focus each PR on exactly one logical UX enhancement and keep changes under 50 lines.
