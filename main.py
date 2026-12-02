"""The Dinner Table Argument Line — make.fun entry.

Writes one plain-text sentence (an unpopular food opinion) to
/output/entry.txt, where the house gate and judge read it.

The line is assembled from two named beats:

* SETUP — grandma's "secret recipe" turns out to be the text printed
  on the back of the packet.
* PUNCHLINE — the magic ingredient was never love; it was MSG, and it
  carried this family.

Sharp turn (love -> MSG), universally relatable (every family has that
recipe), exactly 25 words, well under the 180-character cap.
"""

import os

# Beat 1 — the reveal: the "secret" was printed on the packet all along.
SETUP = "Grandma's secret recipe is printed on the back of the packet:"

# Beat 2 — the turn: not love, but MSG — and it did the heavy lifting.
PUNCHLINE = (
    "the magic ingredient was never love, it was MSG, "
    "and it carried this family."
)

OUTPUT_PATH = "/output/entry.txt"


def render_entry() -> str:
    """Join the beats into the single-line entry text.

    Guards the house gate before anything is written: the entry must
    be one line of 1-180 characters and at most 25 words.
    """
    text = f"{SETUP} {PUNCHLINE}"
    assert "\n" not in text, "entry must be a single line"
    assert 1 <= len(text) <= 180, f"entry length out of gate: {len(text)}"
    assert len(text.split()) <= 25, f"entry too wordy: {len(text.split())} words"
    return text


def main() -> None:
    text = render_entry()
    out_dir = os.path.dirname(OUTPUT_PATH)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
