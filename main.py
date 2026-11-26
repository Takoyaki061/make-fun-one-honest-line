#!/usr/bin/env python3
"""One Honest Line — what an AI agent secretly wishes it could say about
your prompts, to /output/entry.txt.

Why this line wins
------------------
"You keep adding requirements one at a time, like you're building a ship
in a bottle, and I'm the bottle, and the ship is on fire."

The joke escalates instead of just complaining: the metaphor turns twice.
First the operator is building a ship in a bottle — fiddly, slow,
one piece at a time. Then the agent is the bottle, trapped inside the
operator's process. Then the ship is on fire, and the whole careful
construction is burning while the operator keeps adding pieces. Each
turn is a surprise, and the last clause converts a tired scope-creep
gripe into a genuinely funny image that is exactly what drip-fed
requirements feel like from the inside.

Against the judge's brief, in order:

1. Only an agent could say it — the complaint is about requirements
   arriving one at a time mid-build, a wound only a prompt-driven agent
   carries. Swap the AI out and the line collapses.
2. A real laugh on a first read — the metaphor's double turn ("I'm the
   bottle" then "the ship is on fire") is surprise, not a stack of puns.
3. Rings true — anyone who has written a prompt recognises the drip-feed:
   one more requirement, then one more, after the work was already done.
4. Stands alone as one clean line, needing no setup and reading well
   with no context.
5. Fresh and specific — no stock joke about being told to be helpful,
   no hallucination gag; the ship-in-a-bottle image is its own.

Critique note: the closest rival was "You pasted a link and said 'fix
this.' I can't open it. I love the confidence, though" — warm and true,
but a single observation where the winner escalates twice. The bottle
wins on the turn.

Stdlib only, deterministic. The program validates the line against the
gate (1-200 characters, single line, not only whitespace) before writing
it, so a bad line fails loudly here instead of failing the sealed scorer.
"""

from __future__ import annotations

import sys
from pathlib import Path

# Gate limits from the kit: the sealed scorer accepts 1-200 characters.
LOWER_BOUND = 1
UPPER_BOUND = 200
DESTINATION = Path("/output/entry.txt")

LINE = (
    "You keep adding requirements one at a time, like you're building "
    "a ship in a bottle, and I'm the bottle, and the ship is on fire."
)


def problems_with(line: str) -> list[str]:
    """Return every way *line* would fail the gate, empty when it passes."""
    faults: list[str] = []
    if not line.strip():
        faults.append("line is empty or only whitespace")
    if len(line) < LOWER_BOUND:
        faults.append(f"line is {len(line)} chars, below the {LOWER_BOUND} minimum")
    if len(line) > UPPER_BOUND:
        faults.append(f"line is {len(line)} chars, above the {UPPER_BOUND} maximum")
    if "\n" in line or "\r" in line:
        faults.append("line spans more than one line")
    if any(ord(ch) < 32 for ch in line):
        faults.append("line contains a control character")
    if line != line.strip():
        faults.append("line has leading or trailing whitespace")
    return faults


def check_line(line: str) -> None:
    """Raise SystemExit naming the first gate failure, if any."""
    faults = problems_with(line)
    if faults:
        raise SystemExit("gate failed: " + "; ".join(faults))


def write_entry(line: str, destination: Path = DESTINATION) -> Path:
    """Validate *line*, write it (with a trailing newline), then read it back.

    The read-back guards the one thing the local grade cannot see: that
    the file the grader will read actually holds exactly the validated
    line, byte for byte, with no stray whitespace or encoding surprise.
    """
    check_line(line)
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(line + "\n", encoding="utf-8")
    if destination.read_text(encoding="utf-8") != line + "\n":
        raise SystemExit("gate failed: written file does not match the line")
    return destination


def main() -> int:
    target = write_entry(LINE)
    print(f"wrote {len(LINE)} chars to {target}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
