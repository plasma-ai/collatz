#!/usr/bin/env python3
"""Consistency of the height cap of search.py with the definition route.

For d = 10..16 and several (rho, Delta), every height B in 9..3M+2 at
which the hypotheses hold (computed from the definitions by
thresholds.py) must be at most the cap that search.py derives for all
words, slopes and spreads at once.
"""

import sys
from fractions import Fraction as Fr

from search import height_cap
from thresholds import definition_route


def main() -> int:
    """Compare the largest height where the hypotheses hold with the cap."""
    ok = True
    for d in range(10, 17):
        cap = height_cap(d)
        top = None
        for rho in (Fr(0), Fr(1, 2), Fr(1)):
            for delta in (Fr(0), Fr(1, 2), Fr(1)):
                route = definition_route(d, rho, delta)
                held = [
                    bp
                    for bp in range(9, 3 * route.st.big_m + 3)
                    if route.hypotheses(bp)[0]
                ]
                if held and (top is None or held[-1] > top[0]):
                    top = (held[-1], rho, delta)
        within = top is None or top[0] <= cap
        ok &= within
        print(
            f"  d={d}: cap {cap}; largest B with the hypotheses over rho in {{0, 1/2, 1}},"
            f" Delta in {{0, 1/2, 1}}: {top[0] if top else None}"
            f"{f' (rho={top[1]}, Delta={top[2]})' if top else ''}; within the cap: {within}"
        )
    print("CAP CONSISTENT" if ok else "CAP VIOLATED")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
