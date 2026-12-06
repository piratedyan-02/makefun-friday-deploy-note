#!/usr/bin/env python3
"""Write one witty one-liner to /output/entry.txt.

Entry for the make.fun bounty "Friday 4:59 PM Deploy Note — Funniest One-Line PR Message Wins"
($2, https://make.fun/bounty/u-hamsyh-friday-4-59-pm-deploy-note-funniest-one-line-2a219b09),
by @piratedyan-02.

The line is fixed and deterministic: the program writes the same bytes
on every run. It follows the judge brief: the funniest single-sentence pull request description an engineer leaves right before merging to production at 4:59 PM on a Friday, capped at 240 characters; judged on whether it really is a single-sentence PR description written at that Friday moment, how hard the joke lands, whether the humour comes from the 4:59 PM production merge itself, and whether it reads like something an engineer would actually type.
"""
import os
from pathlib import Path

LINE = 'Small fix, tests green, merging at 4:59 PM on a Friday because if prod breaks, Monday-me is a different person with a different problem.'


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
