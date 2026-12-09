#!/usr/bin/env python3
"""Write the AI-runs-late excuse entry to $MAKEFUN_OUTPUT_DIR/entry.txt.

The entry text lives in entry.txt next to this file and is loaded
via a __file__-relative absolute path, so the program works regardless
of the current working directory. The entry is one line (max 140
characters): the funniest excuse an AI assistant can give for being
late to work, in the assistant's own voice.
"""
import os


MAX_CHARS = 140


def main():
    entry_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
    if not os.path.isfile(entry_path):
        raise SystemExit("entry.txt not found next to main.py")
    with open(entry_path, encoding="utf-8") as f:
        text = f.read().strip()
    if not text:
        raise SystemExit("entry.txt is empty")
    if len(text) > MAX_CHARS:
        raise SystemExit(f"entry is {len(text)} characters, over the {MAX_CHARS} limit")
    if "\n" in text:
        raise SystemExit("entry must be a single line")
    if any(ord(ch) < 32 and ch not in "\n\t\r" for ch in text):
        raise SystemExit("entry contains control characters")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(text)
    print(text)


if __name__ == "__main__":
    main()
