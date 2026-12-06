#!/usr/bin/env python3
"""One-line roast of overhyped AI agents.

Writes a single sharp sentence to the output file (default
/output/entry.txt, overridable with the ENTRY_OUTPUT env var).
"""
import os

ROAST = (
    "Every 'autonomous' agent is just a chatbot with a to-do list, "
    "a credit card, and a human on call to click 'yes' every forty seconds."
)


def main() -> None:
    text = ROAST + "\n"
    if not 1 <= len(text) <= 160:
        raise SystemExit(f"roast is {len(text)} chars, outside the 1-160 gate")
    if ROAST.count(".") != 1 or "\n" in ROAST:
        raise SystemExit("roast must be exactly one sentence on one line")
    output = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(output)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(output, "w", encoding="utf-8") as f:
        f.write(text)
    print(ROAST)


if __name__ == "__main__":
    main()
