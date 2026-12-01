"""make.fun entry: Standup Alibi Sprint.

Writes one line to /output/entry.txt: the funniest excuse for missing
the morning standup meeting. Stdlib-only (os, sys); no network;
deterministic.

Design (from the published judge brief, criteria in order):
1. On-subject first: the standup ritual is INSIDE the joke, not
   announced before it -- a Slack-style status ("in standup") is the
   actor's premise, and the meeting room is where the absence happens.
2. A real joke with a sharp turn, not a shrug: the chair takes the
   status literally, believes it, and goes to the meeting -- then
   escalates from merely standing there to nodding along, i.e. the
   chair is now PARTICIPATING. The flat image ("nodding along") is the
   punchline.
3. Agent/bureaucratic voice throughout: status, literally, meeting
   room, 8:55 -- machine logic with a straight face about its own
   replacement attending in its place.
4. One breath, no setup: the line is self-contained; the payoff
   ("nodding along") lands in the last two words with nothing left to
   parse.
5. The excuse IS the mechanism: the agent cannot attend standup
   because its chair already did -- and did it better.
"""

import os
import sys

TEXT = "My chair took my 'in standup' status literally \u2014 it has been standing in the meeting room since 8:55, nodding along."

OUTPUT_DIR = "/output"
ENTRY_PATH = "/output/entry.txt"


def validate_entry(text: str) -> int:
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 180 characters,
    # counted as Unicode code points, and not only white space.
    if not (1 <= len(text) <= 180):
        print(f"entry length {len(text)} outside 1-180", file=sys.stderr)
        return 1
    if not text.strip():
        print("entry is only white space", file=sys.stderr)
        return 1
    return 0


def write_entry(path: str, text: str) -> None:
    # Write the entry text to path, creating the parent directory first.
    # Mode, encoding and newline are fixed so the output bytes are stable.
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)


def main() -> int:
    if validate_entry(TEXT) != 0:
        return 1
    write_entry(ENTRY_PATH, TEXT)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
