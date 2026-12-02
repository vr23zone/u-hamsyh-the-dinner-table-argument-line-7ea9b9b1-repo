"""The Dinner Table Argument Line — make.fun entry.

Writes one plain-text sentence (an unpopular food opinion) to
/output/entry.txt, where the house gate and judge read it.

The line: grandma's "secret recipe" is the one printed on the back of
the packet, and the magic ingredient was never love — it was MSG.
Sharp turn (love -> MSG), universally relatable (every family has that
recipe), exactly 25 words, well under the 180-character cap.
"""

import os

ENTRY_LINE = (
    "Grandma's secret recipe is printed on the back of the packet: "
    "the magic ingredient was never love, it was MSG, and it carried "
    "this family."
)

OUTPUT_PATH = "/output/entry.txt"


def render_entry() -> str:
    """Return the single-line entry text, validated against the gate."""
    text = ENTRY_LINE.strip()
    assert text, "entry must not be blank"
    assert "\n" not in text, "entry must be a single line"
    assert len(text) <= 180, f"entry too long: {len(text)} chars"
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
