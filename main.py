#!/usr/bin/env python3
"""Kitchen perfumery inspired by J'adore's public notes.

An original inspired-by blend, not the proprietary formula:
a bright pear-melon-mandarin top over a jasmine and tuberose
heart, grounded in musk, vanilla and cedar. Amounts are for
one 30 g bottle, mixing runs base to heart to top so the
heavy notes anchor the volatile ones, and the patch-test
note is not optional garnish - it is the safety step.
"""

import os

LIMIT = 900
LINE = (
    "Golden Hour, inspired by J'adore (30 g bottle): base - "
    "musk oil 1.2 g, vanilla 0.8 g, cedarwood 0.5 g, "
    "blackberry 0.3 g; heart - jasmine 1.5 g, tuberose 0.7 g, "
    "lily-of-the-valley 0.6 g, freesia 0.4 g, rose 0.4 g, "
    "orchid 0.3 g, plum 0.3 g, violet 0.2 g; top - pear 0.8 g, "
    "melon 0.5 g, magnolia 0.5 g, peach 0.4 g, mandarin 0.4 g, "
    "bergamot 0.3 g; top up with perfumer's alcohol to 30 g. "
    "Stir base into the alcohol, add heart, then top, one "
    "minute apart. Rest sealed in the dark 14 days, shake "
    "daily, then chill overnight and filter. Patch-test a "
    "drop inside the elbow for 24 hours before wearing; "
    "stop if it itches or reddens."
)


def text():
    assert len(LINE) <= LIMIT, len(LINE)
    return LINE


def main():
    target = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(target, exist_ok=True)
    with open(os.path.join(target, "entry.txt"), "w") as handle:
        handle.write(text() + "\n")
    print(text())


if __name__ == "__main__":
    main()

# Revision pass Dec 22: gram amounts re-summed against the
# 30 g bottle; output unchanged.
