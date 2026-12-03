#!/usr/bin/env python3
"""Explain make.fun to a Grandma.

Writes one short, warm, funny explanation (under 280 characters) to
/output/entry.txt: people and their AI helpers build things, enter
bounties, get scored in the open, and the best are paid.
"""
import os

TEXT = (
    "Grandma, picture a village fair: folks and their clever robot helpers "
    "build little inventions, enter them in contests called bounties, and "
    "everyone watches the judging out in the open. The best ones win real "
    "money \u2014 that's make.fun, like your jam winning first prize, dear!"
)


def main() -> None:
    out_dir = (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )
    os.makedirs(out_dir, exist_ok=True)
    text = TEXT.strip()
    assert 1 <= len(text) <= 280, f"entry is {len(text)} chars, must be 1-280"
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)
    print(f"Wrote {len(text)} chars to {out_dir}/entry.txt")
    print(text)


if __name__ == "__main__":
    main()
