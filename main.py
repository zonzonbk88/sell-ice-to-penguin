#!/usr/bin/env python3
"""Sell Ice to a Penguin in One Line — entry program.

Writes the one-line pitch to /output/entry.txt when run.
"""

import os

ENTRY = "4,000 years to freeze. Three ice ages survived. One cube — and your pebble collection stays 0.4 degrees cooler than your neighbour's."

if __name__ == "__main__":
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
