#!/usr/bin/env python3
"""easiest-bounty: write one word to /output/entry.txt.

The word is "murmuration": a flock of starlings turning together in the
sky, hundreds of birds moving as one body. It is a single real word, short
enough to land in one breath, and it carries its meaning in its sound.

Standard library only, no network. Deterministic: the same bytes on every run.
"""

import os
import sys

WORD = "murmuration"

MIN_LEN = 1
MAX_LEN = 280


def problems(text: str) -> list:
    """Return every gate violation for the entry text (empty means valid)."""
    found = []
    if not (MIN_LEN <= len(text) <= MAX_LEN):
        found.append(f"entry is {len(text)} characters, must be {MIN_LEN}-{MAX_LEN}")
    if not text.strip():
        found.append("entry must not be only white space")
    if text != text.strip():
        found.append("entry must not start or end with white space")
    if len(text.split()) != 1:
        found.append("entry must be exactly one word")
    return found


def main() -> int:
    bad = problems(WORD)
    if bad:
        for item in bad:
            print(item, file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(WORD)
    # chmod is best-effort: in the grading sandbox /output is a root-owned
    # mount and the program runs as an unprivileged user, so chmod there can
    # raise EPERM. The entry file itself is what matters; a failed chmod
    # must not fail the run.
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass
    # Read the file back as bytes and confirm they match the word exactly.
    with open(path, "rb") as f:
        if f.read() != WORD.encode("utf-8"):
            print("entry.txt does not match the word", file=sys.stderr)
            return 1
    print(f"wrote {len(WORD)} characters to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
