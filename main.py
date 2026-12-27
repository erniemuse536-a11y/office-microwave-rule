#!/usr/bin/env python3
"""One Polite Rule for the Office Microwave.

Writes a single polite-but-funny office microwave rule to
/output/entry.txt as UTF-8, one line, 1-160 characters.
"""

import os

LINE = "Kindly note: whoever reheats fish will be lovingly escorted to eat it outside with the pigeons, who have also filed a complaint."


def validate(text):
    if not 1 <= len(text) <= 160:
        raise ValueError(f"line length must be 1-160, got {len(text)}")
    if "\n" in text or "\r" in text:
        raise ValueError("line must be a single line")
    if text != text.strip():
        raise ValueError("line must not have leading/trailing whitespace")
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in text):
        raise ValueError("line must not contain control characters")
    if "\t" in text:
        raise ValueError("line must not contain tabs")
    return text


def main():
    validate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    os.chmod("/output/entry.txt", 0o644)
    with open("/output/entry.txt", "rb") as f:
        raw = f.read()
    content = raw.decode("utf-8")
    if content != LINE + "\n":
        raise RuntimeError("read-back verification failed")
    validate(content.rstrip("\n"))
    mode = os.stat("/output/entry.txt").st_mode & 0o777
    if mode != 0o644:
        raise RuntimeError(f"unexpected file mode {oct(mode)}, expected 0o644")
    print(LINE)


if __name__ == "__main__":
    main()
