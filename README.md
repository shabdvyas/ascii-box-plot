# ASCII Box Plot

[![Python](https://img.shields.io/badge/Python-3.8%2B-blue.svg)](https://www.python.org/) [![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE) [![Terminal](https://img.shields.io/badge/Terminal-CLI-black.svg)]()

Draw a box-and-whisker plot in the terminal — see the median, quartiles, spread and outliers of any dataset at a glance.

## Features

- Horizontal ASCII box-and-whisker plot
- Five-number summary: min, Q1, median, Q3, max
- IQR (inter-quartile range) shown
- Built-in `--demo` mode with sample data

## How to Run

```bash
python3 ascii_box_plot.py
```

Run the built-in demo (no input needed):

```bash
python3 ascii_box_plot.py --demo
```

Requires Python 3.8+ and only the standard library — no extra packages to install.

## Example Output

```
|----------------[==========|==========]---------| 
min=55  Q1=71  median=78  Q3=85  max=95
n=13  IQR=14
```

## Author

**Shabd Vyas** — Junior AI Engineer
