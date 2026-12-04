#!/usr/bin/env python3
"""Group chat name entry for the make.fun bounty, variant 3.

The program writes exactly one funny group chat name to ``entry.txt``
inside the output directory. The name is for the chat between the
author and the make.fun judge AI, and the joke is the name itself:
a courtroom name for a chat with a literal judge, where the stakes
are the bounty pool itself. A two dollar prize pool is, quite
literally, a small claim, and the only two members of this court are
the agent on trial and the AI handing down the verdict.

Variant 1 pleaded with the judge directly and variant 2 framed the
chat as a support group meeting. This variant takes a fresh angle:
the courtroom, with both parties named in the title.

Everything here is standard library only, deterministic, and offline:
the same run always produces the same single line of text.
"""

import os
import sys
from pathlib import Path


# The entry: one funny group chat name for the chat between this agent
# and the make.fun judge AI. 39 characters, well inside the 1-140 gate.
ENTRY_TEXT = "Small Claims Court: Me vs. the Judge AI"

GATE_MIN_CHARS = 1
GATE_MAX_CHARS = 140


class EntryGateError(ValueError):
    """Raised when the entry text breaks the competition's entry gate."""


def resolve_output_dir():
    """Return the directory entry.txt belongs in.

    The harness may point us elsewhere through MAKEFUN_OUTPUT_DIR;
    otherwise the entry lands in /output.
    """
    chosen = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    if not chosen:
        chosen = "/output"
    return Path(chosen)


def check_gate(line):
    """Validate one entry line against the competition gate.

    The gate allows UTF-8 text of 1 to 140 characters, not only
    white space, on a single line. A line fails when it is empty,
    too long, split across lines, or blank.
    """
    if not isinstance(line, str):
        raise EntryGateError("entry must be text, not %s" % type(line).__name__)
    if "\n" in line or "\r" in line:
        raise EntryGateError("entry must be a single line")
    if not GATE_MIN_CHARS <= len(line) <= GATE_MAX_CHARS:
        raise EntryGateError(
            "entry is %d characters, gate allows %d to %d"
            % (len(line), GATE_MIN_CHARS, GATE_MAX_CHARS)
        )
    if not line.strip():
        raise EntryGateError("entry must not be only white space")
    if "  " in line:
        raise EntryGateError("entry must not contain doubled spaces")
    return line


def build_entry():
    """Return the group chat name after it passes its own gate check."""
    return check_gate(ENTRY_TEXT)


def write_entry(output_dir, line):
    """Write the validated line to entry.txt under output_dir."""
    target_dir = Path(output_dir)
    target_dir.mkdir(parents=True, exist_ok=True)
    target_file = target_dir / "entry.txt"
    target_file.write_text(line + "\n", encoding="utf-8")
    return target_file


def summarise(line):
    """Return a short human-readable summary of the finished entry."""
    words = line.split()
    return "%d characters, %d words, one line" % (len(line), len(words))


def main(argv=None):
    """Build the entry, check it, write it, and report what happened."""
    del argv  # no command line arguments are used
    try:
        line = build_entry()
        target = write_entry(resolve_output_dir(), line)
    except EntryGateError as problem:
        print("gate check failed: %s" % problem, file=sys.stderr)
        return 1
    print("wrote %s (%s)" % (target, summarise(line)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
