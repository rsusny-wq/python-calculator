# Walkthrough: Adding a Web UI to the Calculator

## Overview
This document outlines every step performed to transform the original command‑line calculator into a web‑based, accessible, and visually premium application.

## Steps & Rationale
1. **Created `calc_logic.py`**
   - *Why*: Separate pure arithmetic functions from any user interface, enabling reuse by both the CLI and the Flask web app.
2. **Refactored `calculator.py`**
   - *Why*: Updated the CLI to import functions from `calc_logic.py` and removed duplicated arithmetic code, keeping the script functional for terminal users.
3. **Added Flask backend (`app.py`)**
   - *Why*: Provides a lightweight web server to render HTML pages and handle form submissions for calculations.
4. **Created HTML template `templates/index.html`**
   - *Why*: Offers a clean, accessible UI with semantic markup, proper `<label>` elements, ARIA live region for results, and keyboard‑friendly navigation.
5. **Added CSS stylesheet `static/style.css`**
   - *Why*: Implements a premium dark‑mode aesthetic with smooth gradients, glass‑morphism effects, and responsive layout while ensuring sufficient color contrast for accessibility.
6. **Installed Flask (`pip install flask`)**
   - *Why*: Required dependency for the web server.
7. **Ran the application (`python app.py`) and manually verified**
   - *Why*: Confirmed that the UI loads, calculations are correct, error handling works, and the design appears as intended on different screen sizes.

## Verification
- **Unit tests** for `calc_logic.py` (addition, subtraction, multiplication, division, division‑by‑zero).
- **Integration test** using Flask’s test client to POST a calculation and assert the correct result in the response.
- **Manual checks**: UI rendering, keyboard navigation, screen‑reader announcement of results, responsive layout.

## Outcome
The project now includes:
- A reusable calculation library (`calc_logic.py`).
- A functional CLI (`calculator.py`).
- A modern, accessible web interface (`app.py`, `templates/index.html`, `static/style.css`).
- Documentation of the development process for future contributors.
