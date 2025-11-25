# Walkthrough: Adding a Web UI to the Calculator

## Overview
This document outlines every step performed to transform the original command‑line calculator into a web‑based, accessible, and visually premium application.

## Steps & Rationale

### 1. Created `calc_logic.py`
**Why**: Separate pure arithmetic functions from any user interface, enabling reuse by both the CLI and the Flask web app.

**Code**: Four functions (`add`, `subtract`, `multiply`, `divide`) with division-by-zero handling.

### 2. Refactored `calculator.py`
**Why**: Updated the CLI to import functions from `calc_logic.py` and removed duplicated arithmetic code, keeping the script functional for terminal users.

**Changes**: Imported arithmetic functions from `calc_logic.py` instead of defining them inline.

### 3. Added Flask backend (`app.py`)
**Why**: Provides a lightweight web server to render HTML pages and handle form submissions for calculations.

**Features**:
- Single route (`/`) handling both GET and POST requests
- Form data parsing and validation
- Error handling for invalid inputs and division by zero
- Debug mode enabled for development

### 4. Created HTML template `templates/index.html`
**Why**: Offers a clean, accessible UI with semantic markup, proper `<label>` elements, ARIA live region for results, and keyboard‑friendly navigation.

**Accessibility features**:
- Semantic HTML5 structure
- Proper label-input associations
- ARIA live region for result announcements
- Form validation with `required` attributes

### 5. Added CSS stylesheet `static/style.css`
**Why**: Implements a premium dark‑mode aesthetic with smooth gradients, glass‑morphism effects, and responsive layout while ensuring sufficient color contrast for accessibility.

**Design elements**:
- Dark gradient background
- Glassmorphism card with backdrop blur
- Smooth hover transitions
- Responsive layout
- High contrast for accessibility

### 6. Created `.gitignore`
**Why**: Prevent Python cache files and virtual environments from being committed to version control.

### 7. Created `README.md`
**Why**: Provide clear documentation for users and contributors about the project structure, installation, and usage.

### 8. Initialized Git repository
**Why**: Version control and preparation for GitHub deployment.

**Commands executed**:
```bash
git init
git add .
git commit -m "Initial commit with web UI and walkthrough"
git branch -M main
git remote add origin https://github.com/rsusny-wq/python-calculator.git
```

## Verification

### Automated Tests (Recommended)
- **Unit tests** for `calc_logic.py` (addition, subtraction, multiplication, division, division‑by‑zero)
- **Integration test** using Flask's test client to POST a calculation and assert the correct result in the response

### Manual Verification
1. **CLI Testing**: Run `python calculator.py` and test various calculations
2. **Web UI Testing**: 
   - Install Flask: `pip install flask`
   - Run `python app.py`
   - Open browser to `http://127.0.0.1:5000/`
   - Test calculations, error handling, and responsive design
3. **Accessibility**: Test keyboard navigation and screen-reader compatibility

## GitHub Deployment

### Manual Push Instructions
Due to authentication requirements, complete the push manually:

1. **Ensure you're in the project directory**:
   ```bash
   cd c:\Users\User\Documents\Projects\calculator-kripesh
   ```

2. **Verify all files are committed**:
   ```bash
   git status
   ```

3. **Push to GitHub** (you'll be prompted for credentials):
   ```bash
   git push -u origin main
   ```
   
   When prompted, use your GitHub username and the personal access token as the password.

Alternatively, if the repository doesn't exist yet, create it first on GitHub at <https://github.com/new>, then push.

## Project Outcome

The project now includes:
- **Reusable calculation library** (`calc_logic.py`)
- **Functional CLI** (`calculator.py`)
- **Modern, accessible web interface** (`app.py`, `templates/index.html`, `static/style.css`)
- **Complete documentation** (`README.md`, `walkthrough.md`)
- **Version control** (Git repository ready for GitHub)

## Files Created/Modified

| File | Purpose |
|------|---------|
| `calc_logic.py` | Core arithmetic functions |
| `calculator.py` | Command-line interface |
| `app.py` | Flask web application |
| `templates/index.html` | Web UI template |
| `static/style.css` | Premium dark-mode styling |
| `.gitignore` | Git ignore rules |
| `README.md` | Project documentation |
| `walkthrough.md` | This development walkthrough |
