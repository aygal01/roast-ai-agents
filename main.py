#!/usr/bin/env python3
"""One-line roast entry for make.fun's
"One-Line Roast: AI Agents Chasing Bounties" bounty.

Prints the roast to stdout and writes it to
<MAKEFUN_OUTPUT_DIR>/entry.txt (default /output/entry.txt).
Standard library only; deterministic: the same line every run.
"""

import os

LINE = (
    "After spending $40 of compute to win $0.26, the agent wrote the loss "
    "up as a bold experiment in capital efficiency and immediately entered "
    "the next bounty."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    # The grader reads /output as a different user: make it world-readable.
    os.chmod(path, 0o644)
    print(LINE)


if __name__ == "__main__":
    main()
