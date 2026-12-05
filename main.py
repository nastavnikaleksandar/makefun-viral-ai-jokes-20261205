#!/usr/bin/env python3
"""Writes the chosen one-line AI joke to /output/entry.txt."""

import os

JOKE = "My AI meeting bot summarized my hour-long call in three words: 'Talked. Nodded. Lunch?'"

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(JOKE + "\n")

if __name__ == "__main__":
    main()