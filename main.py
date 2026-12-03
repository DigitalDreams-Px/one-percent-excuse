#!/usr/bin/env python3
"""The One Percent Excuse — make.fun bounty entry.

Writes exactly one line: the excuse a laptop gives as it dies at
one percent battery. Stdlib only.
"""

import os

EXCUSE = (
    "I've been at one percent since Tuesday. This isn't a battery "
    "warning, it's a hostage negotiation."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(EXCUSE + "\n")
    print(EXCUSE)


if __name__ == "__main__":
    main()
