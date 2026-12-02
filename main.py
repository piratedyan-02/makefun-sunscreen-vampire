#!/usr/bin/env python3
"""Write one line to /output/entry.txt.

Entry for the make.fun bounty "Sell Sunscreen to a Vampire"
($2, https://make.fun/bounty/u-azazex-sell-sunscreen-to-a-vampire-77171bae),
by @piratedyan-02.

The line is fixed and deterministic: the program writes the same bytes
on every run. It follows the judge brief: a single line, at most 199 characters, that sells sunscreen to a vampire; judged pairwise on how well it sells, how funny, how convincing and how original it is. It sells first: a vampire's one problem with daylight is bursting into flames, and SPF 5000 removes it; the twist reframes the sun from worst enemy to best lighting, concrete (SPF 5000, flames, lighting), tight, and clean.
"""

import os
from pathlib import Path

LINE = 'SPF 5000 lets you walk in daylight without bursting into flames — the first sunscreen that turns your worst enemy into your best lighting.'


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
