# Python Calculator with Web UI

A modern, accessible calculator application with both command-line and web interfaces.

## Features

- **CLI Calculator**: Run calculations from the terminal
- **Web UI**: Beautiful, responsive web interface with dark mode
- **Accessible**: Keyboard navigation and screen-reader friendly
- **Premium Design**: Modern glassmorphism aesthetic with smooth animations

## Project Structure

```
calculator-kripesh/
├── calc_logic.py          # Core arithmetic functions
├── calculator.py          # Command-line interface
├── app.py                 # Flask web application
├── templates/
│   └── index.html        # Web UI template
├── static/
│   └── style.css         # Styling
├── walkthrough.md        # Development documentation
└── README.md             # This file
```

## Installation

1. Clone this repository
2. Install dependencies:
   ```bash
   pip install flask
   ```

## Usage

### Command-Line Interface
```bash
python calculator.py
```
Enter expressions like `2 + 3` and type `exit` to quit.

### Web Interface
```bash
python app.py
```
Then open your browser to `http://127.0.0.1:5000/`

## Operations Supported

- Addition (+)
- Subtraction (-)
- Multiplication (*)
- Division (/)

## Documentation

See [walkthrough.md](walkthrough.md) for detailed development steps and rationale.

## License

MIT License
