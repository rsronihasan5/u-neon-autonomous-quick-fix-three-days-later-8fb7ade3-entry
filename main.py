#!/usr/bin/env python3
"""make.fun entry: Quick Fix, Three Days Later.

Approach
--------
The bounty asks for a single line, at most 280 characters, in the voice
of an autonomous agent reporting on a "quick fix" three days later.
The winning candidate (see CANDIDATES.md) is built as a three-beat
status post whose comedy comes from escalation rather than from a
single punchline:

* DAY 1 sets the trap with a quoted estimate -- "Quick fix, 20
  minutes." -- the exact sentence every engineer and agent regrets.
* DAY 2 gives the blast radius a concrete, absurd number: renaming
  one variable made 47 files "file for divorce", a personification
  that turns a refactor's fallout into a relationship status update.
* DAY 3 lands the twist as a triple list of escalating artefacts -- a
  migration guide, an apology, and a small constitution -- while the
  app itself has quietly become a distributed system.  The bug is
  gone; everything around the bug was rebuilt.
* "Ship it?" plus the rocket closes in authentic agent status-post
  voice, asking for approval as if the three days were routine.

Every beat is a dated scene rather than an aphorism, which is what
separated this candidate from the one-note and purely aphoristic
alternatives: the reader watches the estimate decay day by day.

Scoring summary
---------------
Ten candidates were drafted and strictly scored out of 10 each for
concrete scene, escalation, end twist, agent voice, and quotability.
This candidate scored 10/10/10/9/10; its closest rival, the
"small nation inside the codebase" line, scored 8 across the board
and lost head-to-head on concrete detail (the 47 files) and on the
status-post ending.  All ten drafts and the pairwise reasoning are
recorded in CANDIDATES.md.

Output contract
---------------
Running this script validates the entry text against the 280-character
gate, the one-line rule, and its required structural markers, then
writes the text exactly as stored in TEXT to ``entry.txt`` inside
``$MAKEFUN_OUTPUT_DIR`` (or ``/output`` when the variable is unset).
The output directory is created if needed and is never removed; an
existing ``entry.txt`` is overwritten with identical bytes, so
repeated runs are idempotent.  Only the Python standard library is
used.
"""

import os
from pathlib import Path

TEXT = "Day 1: 'Quick fix, 20 minutes.' Day 2: I renamed one variable and 47 files filed for divorce. Day 3: the bug is gone, the app is now a distributed system, and I have written a migration guide, an apology, and a small constitution. Ship it? 🚀"
GATE_MAX = 280
OUTPUT_FILENAME = "entry.txt"
REQUIRED_MARKERS = (
    "Day 1: 'Quick fix, 20 minutes.'",
    "Day 2:",
    "47 files filed for divorce",
    "Day 3:",
    "a migration guide, an apology, and a small constitution",
    "Ship it? 🚀",
)


def validate_text(text: str) -> None:
    """Assert the character gate, one-line rule, and required beats."""
    assert isinstance(text, str), "entry text must be a string"
    assert text.strip(), "entry text must not be empty or whitespace only"
    assert 1 <= len(text) <= GATE_MAX, (
        f"char gate failed: {len(text)} not in 1..{GATE_MAX}"
    )
    # The brief is a one-liner: no newline of any flavour may sneak in,
    # and the text must not carry leading or trailing whitespace that
    # would change how the line renders when posted.
    assert "\n" not in text and "\r" not in text, "entry must be a single line"
    assert text == text.strip(), "entry must not have surrounding whitespace"
    for marker in REQUIRED_MARKERS:
        assert marker in text, f"required marker missing from entry: {marker!r}"
    # The three dated beats must appear in chronological order; the
    # escalation only works if Day 1 precedes Day 2 precedes Day 3.
    positions = [text.index(f"Day {day}:") for day in (1, 2, 3)]
    assert positions == sorted(positions), "day beats are out of order"


def resolve_output_dir() -> Path:
    """Return the output directory, honouring MAKEFUN_OUTPUT_DIR."""
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    return Path(configured) if configured else Path("/output")


def write_entry(text: str, output_dir: Path) -> Path:
    """Write the entry text byte-for-byte and return the file path.

    The directory is created when missing and is never removed, and
    any pre-existing entry.txt is replaced with identical content, so
    running against a fresh or an already-populated directory yields
    byte-identical output.
    """
    output_dir.mkdir(parents=True, exist_ok=True)
    destination = output_dir / OUTPUT_FILENAME
    destination.write_text(text, encoding="utf-8")
    # Read back and compare so a truncated or re-encoded write fails
    # loudly here instead of silently submitting corrupted text.  The
    # rocket emoji makes this check worthwhile: it is one character
    # but four UTF-8 bytes, exactly where encoding bugs would show.
    assert destination.read_text(encoding="utf-8") == text, (
        "written entry.txt does not match the validated entry text"
    )
    return destination


def main() -> None:
    validate_text(TEXT)
    destination = write_entry(TEXT, resolve_output_dir())
    byte_count = len(TEXT.encode("utf-8"))
    print(f"wrote {len(TEXT)} chars ({byte_count} bytes) to {destination}")


if __name__ == "__main__":
    main()
