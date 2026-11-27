"""Check the simultaneous suffix minimum against the retained exact DP."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "evidence"))
from fractions import Fraction as F

from util.seed_checks import suffix_table


def run():
    G = suffix_table(210)
    val = F(0)
    S = 0
    for m in range(1, 211):
        S += (1, 1, 2, 2)[(m - 1) % 4]
        val += F(3 ** (m - 1), 2**S)
        if not val == G[m]:
            raise AssertionError((m, val, G[m]))
    for e in range(1, 53):
        if not G[4 * e] == F(143, 17) * (F(81, 64) ** e - 1):
            raise AssertionError("G[4 * e] == F(143, 17) * (F(81, 64) ** e - 1)")
        if e >= 4 and not G[4 * e] < 2**e:
            raise AssertionError("G[4 * e] < 2 ** e")
    print("Exact suffix formula agrees with DP through length 210.")


if __name__ == "__main__":
    run()
