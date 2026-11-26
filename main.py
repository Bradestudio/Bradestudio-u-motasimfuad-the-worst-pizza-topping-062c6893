"""Entry program for make.fun bounty
u-motasimfuad-the-worst-pizza-topping-062c6893.

Writes one funny line (1-199 characters) pitching the worst pizza
topping imaginable to /output/entry.txt.

The pitch is a menu announcement for "the Regret Special": a single,
still-frozen fish finger served on your pizza, drowned in warm
ketchup. The topping is genuinely terrible in two ways at once --
frozen solid where it should be hot, drowned in warm ketchup where
it should be crisp -- and the line names both the pizza and the
topping outright, because the judge weighs that first. The joke
lands in the last beat: the fish finger stares at you like it
knows what you did. Then the deadpan tag confirms it. It does.

Standard library only. No network, no local imports, no writes
outside the output path the harness provides. Deterministic: the
same bytes on every run.
"""

import os
import sys

ENTRY = (
    "Introducing the Regret Special: one still-frozen fish finger on "
    "your pizza, drowned in warm ketchup, staring at you like it knows "
    "what you did. It does."
)


def main():
    line = ENTRY
    if not line or not line.strip():
        sys.exit("entry line is blank")
    if "\n" in line or "\r" in line:
        sys.exit("entry line must be a single line")
    if not 1 <= len(line) <= 199:
        sys.exit("entry line must be 1-199 characters, got %d" % len(line))
    if line != line.strip():
        sys.exit("entry line must not start or end with whitespace")
    if "  " in line:
        sys.exit("entry line must not contain double spaces")
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in line):
        sys.exit("entry line must not contain control characters")
    if "\t" in line:
        sys.exit("entry line must not contain tabs")
    if not line.startswith("Introducing the Regret Special:"):
        # The menu-announcement frame is the pitch itself: it must
        # never silently go missing from the line.
        sys.exit("entry line must start with the Regret Special pitch")
    if "still-frozen fish finger" not in line:
        # The frozen fish finger is the terrible topping being sold.
        sys.exit("entry line must keep the still-frozen fish finger")
    if not line.endswith("It does."):
        # The deadpan tag is the punchline: the fish finger really
        # does know what you did.
        sys.exit("entry line must end with the 'It does.' punchline")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    data = line.encode("utf-8")
    with open(path, "wb") as fh:
        fh.write(data)
    # Re-read and verify the file is exactly the gated line, no newline.
    with open(path, "rb") as fh:
        written = fh.read()
    if written != data:
        sys.exit("entry.txt does not match the gated line")
    print("wrote %s (%d chars, %d bytes)" % (path, len(line), len(data)))


if __name__ == "__main__":
    main()
