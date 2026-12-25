# Scientific Calculator

A desktop calculator in Python and Tkinter.

## What it is for

Everyday and school maths: arithmetic, trigonometry, logarithms, powers, roots and factorials, with a history of your results and a dark or light theme.

## Screenshots

**Dark theme**

![Dark theme](docs/screenshots/calculator-1-dark.png)

**Light theme**

![Light theme](docs/screenshots/calculator-2-light.png)

## Run

You need Python 3 and nothing else.

```bash
python scientific_calculator.py
```

## How to use it

- Click the buttons or type, then press **=** or Enter.
- Functions need brackets: `sin(π÷2)`, `log(1000)`, `√(144)`. `√9` also works.
- Angles are in radians. `log` is base 10 and `ln` is natural.
- **History** shows past results and **Mode** switches the theme.

## Test

```bash
pip install pytest
python -m pytest
```

## AI used

**Inside the app:** none.

**To build it:** [Claude Code](https://claude.com/claude-code) with Claude Opus 5.6 was used to fix the buttons, typing and factorials, write the tests and prepare this documentation.
