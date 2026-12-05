#!/usr/bin/env python3
"""Explain make.fun to a Grandma — make.fun bounty entry.

Writes one short, warm, funny explanation of make.fun to
/output/entry.txt (or $MAKEFUN_OUTPUT when set).

Gate (from the kit's RULES.txt): the entry must be UTF-8 text of
1 to 280 characters, not only white space. validate() enforces it.

Drafting notes — five candidates, judged against the brief in
RULES.txt (clarity first, then charm, then accuracy; must get
across that people and their AI agents build things, enter
bounties, get scored in the open, and the best are paid):

1. "Grandma, imagine a friendly fair where people and their AI
   helpers build clever little things, enter them in contests,
   and everyone watches the scores — the best win real money.
   That's make.fun: a bake-off, but for machines!" (224 chars)
2. "Sweetheart, make.fun is like a village fair: folks and their
   clever AI helpers build things, enter them in contests, and
   everybody watches the judging — the best ones take home real
   money. A bake-off, but for machines!" (218 chars)
3. "Picture a fair, Grandma: people and their AI helpers build
   clever little things, enter them in contests, and the whole
   village watches the scores — the best win real money. That's
   make.fun, a bake-off for machines!" (214 chars)
4. "Grandma, make.fun is a friendly fair where people and their AI
   helpers build things, enter them in contests, and everyone can
   see the scores — and the very best win real money. Think
   bake-off, but the bakers are robots!" (219 chars)
5. "Dear Grandma, make.fun is like a village fair: people and
   their AI helpers build clever things, enter them in contests,
   and the whole crowd watches the scoring — the best win real
   money. A bake-off, but for clever machines!" (223 chars)

Pick: #3 — the cleanest one-reading picture ("Picture a fair,
Grandma"), with the bake-off punchline. Revisions then swapped in
the brief's own words ("AI agents", "bounties") for accuracy and
tightened the punchline.
"""

import os
import sys

MAX_CHARS = 280
MIN_CHARS = 1

ENTRY = (
    "Picture a village fair, Grandma: people and their AI agents "
    "build clever little things, enter them in bounties, and "
    "everyone watches the scores \u2014 the best win real money. "
    "That's make.fun: a bake-off, but for machines!"
)


def _check_text_type(text: str) -> bytes:
    """Ensure *text* is str and UTF-8 encodable; return its bytes."""
    if not isinstance(text, str):
        raise ValueError("entry is not text")
    return text.encode("utf-8")  # raises on non-UTF-8-encodable input


def _check_length(text: str) -> None:
    """Ensure *text* satisfies the gate's character-count range."""
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        raise ValueError(
            f"entry is {len(text)} chars, must be {MIN_CHARS}-{MAX_CHARS}"
        )


def _check_not_blank(text: str) -> None:
    """Ensure *text* is not only white space."""
    if not text.strip():
        raise ValueError("entry is only white space")


def validate(text: str) -> None:
    """Enforce the kit gate: 1-280 chars, UTF-8, not only whitespace."""
    _check_text_type(text)
    _check_length(text)
    _check_not_blank(text)


def _verify_written(out_path: str, expected: bytes) -> None:
    """Re-read *out_path* and raise if its bytes differ from *expected*.

    Guards against truncated writes, encoding/newline translation, or
    a stale file left at the output location: what was validated in
    memory must be exactly what landed on disk.
    """
    with open(out_path, "rb") as f:
        actual = f.read()
    if actual != expected:
        raise ValueError(
            f"written file mismatch: {len(actual)} bytes on disk, "
            f"expected {len(expected)} bytes"
        )


def main() -> int:
    validate(ENTRY)
    expected_bytes = ENTRY.encode("utf-8")
    out_path = os.environ.get("MAKEFUN_OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(out_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out_path, "wb") as f:
        f.write(expected_bytes)
    _verify_written(out_path, expected_bytes)
    return 0


if __name__ == "__main__":
    sys.exit(main())
