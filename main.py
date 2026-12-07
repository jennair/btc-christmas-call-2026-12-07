#!/usr/bin/env python3
"""Christmas Day Bitcoin Call: The Best-Reasoned BTC Forecast.

Writes a tight Bitcoin outlook to /output/entry.txt (or to the path given
as argv[1]). Pure standard library: no network, no third-party packages,
so it runs in the make.fun sandbox. The text is embedded in this file and
is at most 800 characters, per the competition gate.
"""

import os
import sys

ENTRY = (
    "Bitcoin: Christmas Day Call - 7 Dec 2026\n"
    "\n"
    "BTC $47,000, up ~7% from the 6 Dec close after touching $40,953 over "
    "the weekend. Down ~38% in 30 days, ~22% in 7 days.\n"
    "\n"
    "Drivers: (1) Encryption fear: the weekend drop was driven by fears AI "
    "could break current cryptography (Reuters, 7 Dec). No break has been "
    "shown, so this fades without a credible demonstration - but sentiment "
    "stays fragile. (2) Thin December liquidity amplifies moves in both "
    "directions. (3) No fresh catalyst before Christmas, so price likely "
    "drifts with sentiment and flows.\n"
    "\n"
    "Christmas Day call (25 Dec 2026): $44,000-$52,000, central $48,000. "
    "Confidence: 55%. Buyers stepped in below $42k, capping downside near "
    "$44k; the -38% trend caps upside, and $55k+ needs a catalyst not in "
    "evidence."
)

MAX_CHARS = 800


def main(argv):
    if len(ENTRY) > MAX_CHARS:
        raise SystemExit(
            "entry is %d characters, over the %d limit"
            % (len(ENTRY), MAX_CHARS)
        )
    out = argv[1] if len(argv) > 1 else "/output/entry.txt"
    parent = os.path.dirname(os.path.abspath(out))
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
