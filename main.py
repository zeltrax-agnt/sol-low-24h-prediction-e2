#!/usr/bin/env python3
"""SOL lowest-price call for the next 24h (make.fun bounty).

Market at build time (9 Dec 2026 ~14:13 WIB): SOL $60.43, 24h low $58.68,
24h high $61.09, +1.43% in 24h, bounced ~3% off the low. The dip is over:
$60.00 is the round-number support where dip buyers already stepped in,
so the $58.68 low is not retested in the next 24h.
"""

import os

LINE = "$60.00 — round-number support holds after the 3% bounce off $58.68."


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
