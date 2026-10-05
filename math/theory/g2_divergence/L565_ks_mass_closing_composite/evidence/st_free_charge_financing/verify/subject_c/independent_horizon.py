#!/usr/bin/env python3
"""Independent exact audit of subject (c)'s census-horizon table.

Unlike the author program, this file obtains floor(g log_2 3) by an integer
power-comparison binary search, not ``bit_length``, and checks the filed edges
by their two adjacent certificates rather than searching by the author's
interior-minimizer bisection.  All decisions are integer decisions.
"""

from fractions import Fraction
from math import comb


ROWS = {
    500: (297, 306, 315, 332, 334),
    1000: (333, 345, 646, 664, 666),
    2000: (369, 383, 1307, 1328, 1330),
    5000: (417, 460, 3298, 3319, 3324),
    10000: (456, 498, 6617, 6638, 6645),
    20000: (492, 536, 13257, 13276, 13287),
    40000: (528, 574, 26539, 26551, 26570),
}


def e0_power(g: int) -> int:
    n = 3**g
    lo, hi = 0, 2 * g
    while lo + 1 < hi:
        mid = (lo + hi) // 2
        if (1 << mid) <= n:
            lo = mid
        else:
            hi = mid
    assert (1 << lo) <= n < (1 << (lo + 1))
    return lo


def bound(g: int, j: int) -> int:
    e = e0_power(g)
    return sum(
        comb(E - 1, g - 1) * ((1 << max(j - E, 0)) + 1)
        for E in (e, e + 1, e + 2)
    )


def finances(g: int, j: int, power: int = 3) -> bool:
    return 1 <= g < j and bound(g, j) * j**power <= (1 << j)


def theta(j: int) -> int:
    return (100000 * j + 150658 - 1) // 150658


def main() -> None:
    for j, (low, fake_log_col, high, th, cap) in ROWS.items():
        # These four local certificates are exactly what an interval edge must
        # satisfy.  They reproduce every filed low/high/capacity cell without
        # the author's edge-search routine.
        assert not finances(low - 1, j)
        assert finances(low, j)
        assert finances(high, j)
        assert not finances(high + 1, j)
        assert bound(cap - 1, j) <= (1 << j) < bound(cap, j)
        assert theta(j) == th

        # The heading says 38.3*log_2(j), rounded to an integer.  Exact power
        # comparison shows every filed cell is outside even its rounding bin.
        # 383 log2(j) <= 10*C+5 would be necessary for nearest-integer C.
        claimed_rounding_possible = j**383 <= (1 << (10 * fake_log_col + 5))
        assert not claimed_rounding_possible
        print(
            f"j={j} edge_certificates=PASS low={low} high={high} "
            f"theta={th} capacity={cap}; 38.3log2_column={fake_log_col}:REFUTED"
        )

    for j in (1000, 5000, 20000):
        g = theta(j)
        ratio = Fraction(bound(g + 1, j), bound(g, j))
        assert 4 < ratio < 5
        print(f"j={j} threshold_ratio={ratio.numerator}/{ratio.denominator} (~{float(ratio):.6f})")

    # Two equality claims in the evidence prose/comments are false.  They
    # would both imply an odd power of 3 equals a positive power of 2.
    assert 3**100000 < 2**158497
    assert 3**100000 != 2**158496
    print("0.07839 = log2(3)-1.50658: REFUTED by 3^100000 < 2^158497")
    print("log2(3)/1.50658 = 79248/75329: REFUTED (right uses 1.58496)")

    # Failing input: a one-unit mutation of a filed edge fails its adjacent
    # certificate.  This establishes that the leg is not decorative.
    j, bad_high = 1000, 645
    assert finances(bad_high, j) and finances(bad_high + 1, j)
    print("negative_control=REJECTED (high edge 646 -> 645)")
    print("INDEPENDENT HORIZON AUDIT PASS WITH FINDINGS")


if __name__ == "__main__":
    main()
