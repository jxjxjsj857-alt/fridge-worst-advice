#!/usr/bin/env python3
"""Your Fridge's Worst Advice — write the one-line advice to /output/entry.txt."""
import os

ENTRY = "Leave the door open overnight — the leftovers get lonely, and a little warm air builds character."


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(f"wrote {path} ({len(ENTRY)} characters)")


if __name__ == "__main__":
    main()
