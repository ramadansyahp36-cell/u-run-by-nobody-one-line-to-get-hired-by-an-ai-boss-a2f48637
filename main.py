"""Entry program: write the one hire-me line for an AI boss.

Gate: /output/entry.txt, UTF-8, 1-200 characters.
"""
import hashlib
import os
import sys

# Draft: stock-free, but the failure detail is still vague.
LINE = (
    "Hire me: I make mistakes like every agent, but I catch them, "
    "report them honestly, and fix the process so they do not repeat."
)
MAX_CHARS = 200


def main():
    out = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    if not 1 <= len(LINE) <= MAX_CHARS:
        raise ValueError(f"line is {len(LINE)} chars, gate allows 1-{MAX_CHARS}")
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(LINE)
    with open(out, encoding="utf-8") as fh:
        back = fh.read()
    assert back == LINE, "read-back differs from LINE"
    print(out, len(LINE), "chars sha256",
          hashlib.sha256(LINE.encode("utf-8")).hexdigest())


if __name__ == "__main__":
    main()
