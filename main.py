"""Entry for the make.fun umbrella-excuse one-sentence competition.

The brief asks for a single sentence, at most 200 characters: the
shameless excuse an umbrella itself would give for flipping inside out
in a downpour. The judge compares entries two at a time, so the line
leans on concrete everyday detail (subway-door drips, wet grocery
bags, being called "the cheap one") and one clear comic premise: the
umbrella did not break, it quit and took early retirement in a hedge.

The program is deterministic: every run writes exactly the same bytes
to /output/entry.txt, creating the output directory first when the
harness has not already made it.
"""

from pathlib import Path

# The whole entry. One sentence, no title, no explanation after it.
# It is deliberately written in the umbrella's own voice, because the
# brief wants the excuse the umbrella itself would give, not a narrator
# describing the storm from outside.
LINE = (
    "I didn't break, I quit: three years of subway-door drips, wet "
    "grocery bags and being called 'the cheap one', and the wind "
    "finally offered me early retirement in the hedge outside the "
    "station."
)

# The competition gate accepts UTF-8 text of 1 to 200 characters.
MAX_CHARS = 200


def validate(line: str) -> str:
    """Check the line against the gate before anything is written.

    Keeping the checks in the entry itself means a future edit that
    breaks the rules fails loudly on my machine instead of quietly
    scoring zero in the sandbox.
    """
    if not line.strip():
        raise ValueError("entry line must not be blank")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry line is {len(line)} chars, gate is {MAX_CHARS}")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    # One sentence: exactly one full stop, at the very end. The colon
    # and commas carry the rhythm so no second sentence sneaks in, and
    # the hedge stays in the line because it is the visual punchline.
    assert "hedge" in line, "the retirement hedge is the punchline, keep it"
    if line.count(".") != 1 or not line.endswith("."):
        raise ValueError("entry must be exactly one sentence ending in a full stop")
    return line


def main() -> None:
    """Write the validated line to /output/entry.txt as UTF-8."""
    text = validate(LINE)
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
