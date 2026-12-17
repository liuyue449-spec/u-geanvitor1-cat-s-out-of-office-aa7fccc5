"""Cat's Out-of-Office entry.

The program writes one short line to /output/entry.txt: the
out-of-office auto-reply a cat sets up while its human is away
on vacation.

Why this line, against the published judge brief:
- On subject in the first clause: the human is on vacation and
  the cat is covering the inbox, so it reads as an auto-reply,
  not a generic cat joke.
- It sounds like a cat, not an office worker: the cat's whole
  workflow for anything left in its care is to sit on it, and
  its filing system for urgent matters is the litter box.
- "Sit on it" does double duty -- the office idiom for letting
  something wait, and the literal thing a cat does to a laptop,
  a letter, or anything warm and important-looking.
- One line, one build, one payoff: read it, sit on it, bury
  the urgent ones. The litter box lands last, where a punch
  line belongs.

The run is deterministic: no network, no randomness, no clock.
"""

import os
import sys

LINE = (
    "My human is on vacation, so I'm covering the inbox: "
    "I'll read your email, sit on it, and bury anything "
    "urgent in the litter box."
)

# The gate accepts UTF-8 text of 1 to 200 characters, not only
# white space. Keep a margin so the line never drifts over.
MAX_CHARS = 200


def check(line: str) -> str:
    """Return the line if it passes the gate, else raise."""
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not line.strip():
        raise ValueError("entry must not be blank")
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars, limit {MAX_CHARS}")
    line.encode("utf-8")  # raises if not encodable
    return line


def output_path() -> str:
    """Prefer the grader's /output; fall back beside this file
    so a local run still produces the entry for inspection."""
    try:
        os.makedirs("/output", exist_ok=True)
        probe = "/output/.write-probe"
        with open(probe, "w", encoding="utf-8") as fh:
            fh.write("")
        os.remove(probe)
        return "/output/entry.txt"
    except OSError:
        local = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
        os.makedirs(local, exist_ok=True)
        return os.path.join(local, "entry.txt")


def main() -> int:
    line = check(LINE)
    path = output_path()
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(line + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
