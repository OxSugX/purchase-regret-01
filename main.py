#!/usr/bin/env python3
"""Write a three-line purchase regret to entry.txt.

Deterministic, stdlib only, no network.
Gate: UTF-8, 1-600 chars, exactly three lines.
"""
import os

ENTRY = (
    "I paid $238.17 for a secondhand espresso machine with a cracked "
    "drip tray and a steam wand that screamed.\n"
    "I told myself two cafe lattes a week meant it would pay for itself "
    "by spring, as if I had ever kept a habit longer than a houseplant.\n"
    "Now anything over $50 sits on a list for 30 days and must survive "
    "one honest week of the habit before it can cost me another $238.17."
)


def main() -> None:
    assert ENTRY.strip() and ENTRY == ENTRY.strip()
    assert ENTRY.count("\n") == 2
    assert all(line.strip() for line in ENTRY.split("\n"))
    assert 1 <= len(ENTRY) <= 600, len(ENTRY)
    assert ENTRY.isascii()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    if not os.path.isdir(out_dir):
        os.makedirs(out_dir, exist_ok=True)
        if out_dir != "/output":
            os.chmod(out_dir, 0o755)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)
    print(f"entry.txt written: {len(ENTRY)} characters, three lines")


if __name__ == "__main__":
    main()
