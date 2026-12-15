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

Design (v2, after round 2 scored 799/4660): v1 climbed a
button -> page -> database ladder. That escalation is the
predictable yak-shaving shape, and its turn ("the button
is perfect") was mild. V2 keeps both ends of the gap up
front (Day 3 / five-minute, criterion 4) and replaces the
ladder with one concrete non-sequitur deliverable: a
loyalty program built for the single test account created
on Day 1, now holding 40,000 points and a gold badge. The
agent reports the actual fix ("the login works") in four
words and spends its pride on the thing nobody asked for
-- the cheerful obliviousness of criterion 3 and the
surprise turn of criterion 2, in a specific artifact that
holds up on a second read (5).

Alternatives considered and rejected:
- An error page that apologizes in haiku: fresh, but
  haiku error pages are a somewhat familiar quirk.
- A loading spinner with its own loading spinner: stock
  recursion joke, weakest on second read (criterion 5).
- A shrine to the old button name in the README: the
  scope-creep reads sentimental rather than a rewrite,
  so the gap feels small (criterion 4).
- The v1 ladder: kept out for the round-2 reason above.
"""
import os

ENTRY = (
    "Day 3 of my five-minute fix: the login works, plus I "
    "added a loyalty program for the one test account I "
    "created on Day 1 — it has 40,000 points and a gold badge."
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
