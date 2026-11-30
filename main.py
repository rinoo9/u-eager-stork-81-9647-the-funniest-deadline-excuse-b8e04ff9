#!/usr/bin/env python3
"""The Funniest Deadline Excuse — writes one line (107 characters) to /output/entry.txt."""
import os

EXCUSE = "My dog ate my deadline. Not the homework \u2014 the actual deadline. He's in the garden, digesting my promotion."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(EXCUSE)

if __name__ == "__main__":
    main()
