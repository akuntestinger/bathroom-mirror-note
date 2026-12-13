#!/usr/bin/env python3
"""Entry for make.fun: The Funniest One-Line Note You'd Stick on a
Bathroom Mirror.

Writes one short bathroom-mirror note to /output/entry.txt.
Deterministic, stdlib only, no network, no randomness.

The note pairs two small morning kindnesses (coffee ready, keys by
the door) with the blanket theft every couple recognises, forgiven
in the same breath — warm first, funny second, readable at a glance.
"""

import os

ENTRY = (
    "Morning. Coffee's ready, your keys are by the door, and yes — "
    "you look cute enough to be forgiven for stealing the blanket."
)


def validated(text):
    # Gate: UTF-8 text of 1..140 characters, not only white space.
    # Fail loudly here rather than hand the judge an invalid entry.
    if not 1 <= len(text) <= 140:
        raise ValueError("entry must be 1..140 characters, got %d" % len(text))
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be exactly one line")
    if not text.strip():
        raise ValueError("entry must not be only white space")
    return text


def main():
    # The grader reads /output/entry.txt; MAKEFUN_OUTPUT_DIR lets the
    # same program be smoke-tested locally without touching /output.
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    created = not os.path.isdir(output_dir)
    os.makedirs(output_dir, mode=0o755, exist_ok=True)
    if created:
        os.chmod(output_dir, 0o755)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(validated(ENTRY))
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
