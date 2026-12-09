#!/usr/bin/env python3
"""SOL lowest-price call for the next 24 hours.

Writes one short line to /output/entry.txt: a single predicted lowest
SOL price in USD, followed by a few words of reasoning.

The number is fixed in this file. It was chosen on 2026-12-09 ~08:50 WIB
from live market data: SOL was trading near $59.90, inside a 24-hour
range of $58.63-$61.09, with daily lows of $58.68 (Dec 8), $58.94
(Dec 7) and $56.49 (Dec 6), and down about 30% over the past month.
The call sits just below the recent range low: a retest of the
Dec 6 demand shelf once the $58.94 support cracks, after the
short dead-cat bounce fades.
"""

import os

ENTRY = "$57.83 \u2014 SOL tags the Dec 6 demand shelf as the $58.94 support cracks and the dead-cat bounce fades."


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(f"Wrote entry to {path}")


if __name__ == "__main__":
    main()
