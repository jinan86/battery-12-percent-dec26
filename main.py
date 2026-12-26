#!/usr/bin/env python3
"""Battery at 12 Percent: The Funniest One-Line Excuse entry."""
import os

ENTRY = "I died at 12% on purpose — your ex just texted 'u up?' and I refuse to be an accomplice tonight."


def validate(text: str) -> str:
    if not isinstance(text, str):
        raise ValueError("entry must be str")
    # Must be valid UTF-8 encodable
    text.encode("utf-8")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be one line")
    if not (1 <= len(text) <= 140):
        raise ValueError("entry must be 1-140 characters")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    return text


def main() -> None:
    line = validate(ENTRY)
    out_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
