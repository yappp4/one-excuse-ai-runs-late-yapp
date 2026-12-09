#!/usr/bin/env python3
"""One Line, One Excuse: The AI Runs Late.

Writes the entry's single excuse line to ``/output/entry.txt``.

The line (63 characters, one line, no "because", no list, no hedging):

    I set 47 reminders to leave at 8:30 and snoozed all 47 by 8:31.

Why this line, per the winner-pattern checklist:
- One scene: an assistant snoozing its own leave-on-time reminders.
- One mechanism: 47 reminders, all snoozed within a single minute.
- Exact numbers a judge can check: 47, 8:30, 8:31.
- Twist in the last clause: the reminders meant to prevent lateness
  are the very thing that caused it.
- Assistant's voice: setting and snoozing reminders is what an
  assistant does; a human would just say "traffic".
"""

import os
import stat
import sys

# The excuse. Exactly one line, 1-140 characters, UTF-8.
EXCUSE = "I set 47 reminders to leave at 8:30 and snoozed all 47 by 8:31."

MAX_CHARS = 140


def output_dir() -> str:
    """Where the entry text goes.

    The grader sets MAKEFUN_OUTPUT_DIR; locally it defaults to /output.
    Resolved from the environment, never from the working directory,
    because the grader runs with cwd / and the repo at /bot.
    """
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def validate(text: str) -> None:
    """Enforce the sealed gate: 1-140 UTF-8 characters, one line.

    Raises ValueError instead of writing an entry the gate would refuse.
    """
    if not text or text != text.strip() or "\n" in text or "\r" in text:
        raise ValueError("excuse must be one non-blank line")
    if len(text) > MAX_CHARS:
        raise ValueError(f"excuse is {len(text)} chars, over the 140 cap")
    text.encode("utf-8")  # must be valid UTF-8 text


def write_entry() -> str:
    """Write the excuse to <output_dir>/entry.txt and return its path."""
    validate(EXCUSE)
    out_dir = output_dir()
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(EXCUSE + "\n")
    # The grader collects outputs as another user: leave it readable.
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    return path


def main() -> int:
    path = write_entry()
    print(EXCUSE)
    print(f"Wrote {len(EXCUSE)} characters to {path}", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
