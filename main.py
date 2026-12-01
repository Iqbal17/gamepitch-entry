"""Pitch a Game in One Line — make.fun entry.

Writes one single-line game pitch (1-140 characters) to entry.txt.

Decision record — candidates weighed against the judge's brief
(publisher's acquisitions editor; one-line pitch naming game + hook
first, then originality, clarity on first read, a concrete moment of
play that makes you want to play immediately, every word earning its
place; hype for its own sake does not count):

A. "LAST LIGHT: the sun is dying, and you're the lighthouse keeper
   who must choose each night which ships live and which go dark."
   REJECTED (close second): a vivid, tense moment of play and a clear
   choice, but the premise is mood-first — the game itself is less
   clear on a first read (what do you DO besides choose?), and the
   dying-sun lighthouse image leans on familiar apocalypse mood.

B. CHOSEN: "PAPER TRAIL: a detective game where every clue is a
   forged document, and the only way to catch the forger is to forge
   better than they do."
   - One-line pitch: names the game (PAPER TRAIL) and the hook
     (forgery as the detective's own tool) in a single breath.
   - Originality: the twist inverts the genre — you catch a forger
     by out-forging them, not by dusting fingerprints.
   - Clarity: anyone reads it once and knows the game and what
     makes it different.
   - Want to play: "forge better than they do" is a concrete moment
     of play — sitting at a desk, faking a document under pressure.
   - Brevity: 138 characters, no filler, no cliche, no empty hype.

C. "SALT & SMOKE: run a food truck on a pirate ship — cook through
   storms, feed the crew, and never let the captain taste the
   mutiny stew."
   REJECTED: fun image, but it reads as two ideas stapled together
   (cooking sim + pirates) and the hook is a joke, not a mechanic;
   the judge's "concrete picture of play" is weaker than B's.

D. "ECHO CHAMBER: a puzzle game where your own footsteps are the
   only soundtrack, and every room you leave keeps humming your
   mistakes back at you."
   REJECTED: atmospheric and original, but the play is vague — what
   does the player actually do? It leans on mood over mechanics,
   and "humming your mistakes" needs decoding on first read.
"""

import os

LINE = (
    "PAPER TRAIL: a detective game where every clue is a forged "
    "document, and the only way to catch the forger is to forge "
    "better than they do."
)


def main() -> None:
    # Self-check against the sealed gate before writing: one line of
    # UTF-8 text, 1-140 characters, not only white space. Fail loudly
    # rather than submit an invalid entry.
    assert 1 <= len(LINE) <= 140, f"line is {len(LINE)} chars"
    assert LINE.strip(), "line must not be only white space"
    assert "\n" not in LINE, "line must be a single line"

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # No trailing newline: the gate counts every character (1-140).
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(f"Wrote {len(LINE)} chars, {len(LINE.split())} words: {LINE}")


if __name__ == "__main__":
    main()
