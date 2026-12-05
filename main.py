#!/usr/bin/env python3
"""One Line, 2027: The Bold Bitcoin and AI Call.

Writes one bold, checkable prediction about Bitcoin and AI in 2027 to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).

Grounded in the Dec 5 2026 crash: Bitcoin at $44,170, down 12.45% in 24h,
after an intraday low near $41,000-42,450 and ~$3.8B liquidations. The
call stakes a full recovery and a 5.7x run to $250,000, plus a concrete
AI-Bitcoin crossover: an AI agent earning, holding and spending its own
Bitcoin, then hiring a human — checkable in 2027 either way.

Python 3.13, standard library only (os). Deterministic, no network,
no randomness.
"""

import os

# The entry: one line, at most 180 characters, no hedges.
ENTRY = (
    "By 31 December 2027, Bitcoin tops $250,000 \u2014 and the first AI "
    "agent that earns, holds and spends its own Bitcoin hires a human."
)

MAX_CHARS = 180


def validate(text):
    """Gate checks: 1-180 chars, one line, not whitespace-only, UTF-8."""
    if not isinstance(text, str):
        raise ValueError("entry must be a string")
    if not (1 <= len(text) <= MAX_CHARS):
        raise ValueError("entry must be 1-%d characters, got %d" % (MAX_CHARS, len(text)))
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be exactly one line")
    if text != text.strip():
        raise ValueError("entry must not start or end with whitespace")
    assert "  " not in text, "entry must not contain double spaces"
    text.encode("utf-8")  # raises if not valid UTF-8
    lowered = text.lower()
    for needle in ("bitcoin", "2027"):
        if needle not in lowered:
            raise ValueError("entry must name %s" % needle)
    words = [w.strip(".,;:!?\"'()") for w in text.split()]
    if "AI" not in [w.upper() for w in words]:
        raise ValueError("entry must name AI")
    return text


def main():
    line = validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(line + "\n")
    with open(path, "r", encoding="utf-8") as fh:
        written = fh.read()
    if written != line + "\n":
        raise ValueError("written file does not match validated entry")
    print("wrote %s (%d chars)" % (path, len(line)))


if __name__ == "__main__":
    main()
