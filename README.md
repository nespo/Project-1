# Wireless and Radiotechnology Course 2026 — Filter Design Assignment

This repository contains a simple, reproducible solution for selecting filter types and cutoff frequencies
to isolate specific frequency components from a composite signal:

\
\[
x(t)=A_1\sin(2\pi\cdot100t)+A_2\sin(2\pi\cdot200t)+A_3\sin(2\pi\cdot300t)+A_4\sin(2\pi\cdot400t)
\]

## Contents

- `filters.md` — completed table (deliverable).
- `generate_filters.py` — generates `filters.md` from an embedded table (so you can reproduce it).

## How to run

Requirements:
- Python 3.9+ recommended
- `pandas`

Install dependency:
```bash
pip install pandas
```

Generate the table:
```bash
python generate_filters.py
```

This will (re)create `filters.md` in the current directory.
