#!/usr/bin/env python3
"""The Funniest Deadline Excuse — writes one line (107 characters) to /output/entry.txt."""
import os

EXCUSE = "My dog ate my deadline. Not the homework \u2014 the actual deadline. He's in the garden, digesting my promotion."

# The gate only accepts 1-120 characters; fail loudly instead of
# submitting a line the scorer would mark invalid.
assert 1 <= len(EXCUSE) <= 120, f"excuse is {len(EXCUSE)} chars, must be 1-120"

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(EXCUSE)

if __name__ == "__main__":
    main()
