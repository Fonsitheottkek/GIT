# Python Calculator

A simple calculator application with two versions: command-line and GUI.

## Files

- **calculator.py** - Command-line calculator
- **calculator_gui.py** - GUI calculator using Tkinter
- **README.md** - This file

## Requirements

- Python 3.x
- Tkinter (usually included with Python, required only for GUI version)

## Installation

No additional packages needed for the command-line version. For the GUI version, ensure Tkinter is installed:

```bash
# Windows
pip install tk

# macOS
brew install python-tk

# Linux (Ubuntu/Debian)
sudo apt-get install python3-tk
```

## Usage

### Command-Line Calculator

Run the command-line calculator:

```bash
python calculator.py
```

Then follow the on-screen menu to select operations (Add, Subtract, Multiply, Divide).

### GUI Calculator

Run the graphical calculator:

```bash
python calculator_gui.py
```

Features:

- Numeric buttons (0-9)
- Basic operations: +, -, \*, /
- Decimal point support
- Equals button to calculate result
- Clear (C) button - clears all
- Clear Entry (CE) button - removes last character
- Backspace (←) button - removes last character
- Square root (√) button - calculates square root

## Features

### Command-Line Version

- Add, Subtract, Multiply, and Divide operations
- Input validation for numeric values
- Error handling for division by zero
- Interactive menu-driven interface

### GUI Version

- Full-featured calculator with visual buttons
- Color-coded buttons for different operations
- Real-time display updates
- Error handling with user feedback
- Modern, clean interface

## Examples

### Command-Line

```
Select operation:
1. Add
2. Subtract
3. Multiply
4. Divide
5. Exit

Enter choice (1/2/3/4/5): 1
Enter first number: 10
Enter second number: 5
10.0 + 5.0 = 15.0
```

### GUI

- Click number buttons to build an expression
- Click operation buttons (+, -, \*, /)
- Click = to get the result
- Click C to clear everything

## Error Handling

Both calculators handle:

- Division by zero
- Invalid input values
- Malformed expressions (GUI)

## License

Free to use and modify.
