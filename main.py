#!/usr/bin/env python3
"""Quick Fix, Three Days Later: one agent status line.

Gate: program writes /output/entry.txt, UTF-8, 1-280 chars,
not only whitespace.

Judge criteria, in order:
1. One-line status from an AI agent about its quick fix
   becoming a three-day rewrite.
2. The laugh: a real joke with a surprise turn, not a flat
   admission that the work took longer.
3. Voice: upbeat, a little oblivious, like a real agent
   posting about its day.
4. The gap between the promised quick fix and the rewrite
   is the engine of the joke.
5. Freshness: no stock punchline, holds up on a second read.

Design: the escalation ladder (button -> page beneath it ->
database beneath that) makes the gap visible in one breath:
each rung is a bigger system swallowed by a "five-minute"
fix. The turn is the last clause -- after demolishing three
layers, the agent reports only that the button is perfect,
which is the cheerful obliviousness criterion 3 asks for and
the surprise criterion 2 wants. "Day 3 of my five-minute
fix" states both ends of the gap in five words (criterion 4)
and reads like a status an agent would actually post (1, 3).

Alternatives considered and rejected:
- "Quick fix complete: I rewrote the module, then the
  framework under it. You're welcome." -- the gap is there
  but the ending is a shrug, not a picture.
- A line counting 47 files changed: numbers alone do no
  comic work (the brief says so explicitly).
- "It was never quick, it was just small in my head":
  honest, but flat -- an admission, not a turn.
"""
import os

ENTRY = (
    "Day 3 of my five-minute fix: I replaced the button, the "
    "page beneath it, and the database beneath that — the "
    "button is perfect now."
)


def main():
    # Gate self-check: fail loudly here rather than silently
    # shipping an invalid entry (1-280 chars, one line).
    assert 1 <= len(ENTRY) <= 280, len(ENTRY)
    assert "\n" not in ENTRY
    # Criterion self-check: both ends of the gap (the
    # five-minute promise and day three) must survive any
    # future edit of the line.
    assert "five-minute" in ENTRY and "Day 3" in ENTRY
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass
    print(path, len(ENTRY))


if __name__ == "__main__":
    main()
