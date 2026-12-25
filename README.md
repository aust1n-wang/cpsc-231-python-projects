# CPSC 231 Python Projects (Fall 2026)

A collection of four Python coursework projects built during Fall 2026 covering file I/O, text analysis, pixel-level image manipulation, and data visualization.

## Projects

| File | Type | Description |
| :--- | :--- | :--- |
| [`assignment1_dynamic_bar_chart.py`](assignment1_dynamic_bar_chart.py) | Solo project | Dynamic 3-bar chart generator with custom values, colors, origin point, labeled axes, and arrows. |
| [`assignment2_chart_generator.py`](assignment2_chart_generator.py) | Pair project | Menu-driven CLI tool for customizable pie charts (auto-calculating final sector, color-coded legend) and bar charts (configurable gridlines, axes, labels, and randomized colors). |
| [`assignment3_image_blending.py`](assignment3_image_blending.py) | Pair project | Pixel-level image manipulation tool supporting full-image blending, horizontal transition strips, and vertical transition strips via RGB channel averaging. Both input images should share the same dimensions. |
| [`assignment4_text_analysis.py`](assignment4_text_analysis.py) | Pair project | Multi-paragraph `.in` text analyzer that counts paragraphs, sentences, and words, detects tied most-frequent words, and exports a formatted `.out` report without global state. |

## Requirements

- **Assignments 1–3:** Require **`SimpleGraphics.py`**, the course graphics wrapper module for `tkinter`. Place `SimpleGraphics.py` in the same folder as the scripts (it is not installed via `pip`).
- **Assignment 4:** Uses only **standard Python 3** (no external libraries required).

## Usage

```bash
python3 assignment1_dynamic_bar_chart.py
python3 assignment2_chart_generator.py
python3 assignment3_image_blending.py
python3 assignment4_text_analysis.py
```

### Sample Input / Output (Assignment 4)

Typing the filename without `.in` (e.g., `sample`) automatically reads `sample.in` and writes `sample.out`.

**`sample.in`**

```text
Hello world! This is Python.

Python is clean and fast.
```

**`sample.out`**

```text
# of paragraphs: 2

Paragraph 1:
# of sentences: 2
# of words: 5

Paragraph 2:
# of sentences: 1
# of words: 5

Total # of words: 10
Most frequent words:
is (2 times)
python (2 times)
```
