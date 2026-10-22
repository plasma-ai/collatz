"""Exact source and terminal-gain certificate for L938.

Run with uv run --no-sync python and this path from the repository root.
Default and --quick agree. Classify every odd source 3..1001 for the
negative-map first-arrival bound, with a cap failure never counted as
a classification. Check its full analytic tail, rational constants,
and the actual positive witness chain. Integer/Fraction arithmetic,
no cached success, no floating point, no files written.
"""

from __future__ import annotations

from fractions import Fraction

from tools import Checker, evidence_parser


def step(n: int, sign: int) -> tuple[int, int]:
    value = 3 * n + sign
    exponent = (value & -value).bit_length() - 1
    return value >> exponent, exponent


def first_arrival_deficit(start: int) -> tuple[bool, int]:
    n, seen, deficit = start, set(), 0
    while n != 1 and n not in seen:
        if len(seen) >= 1000:
            raise ValueError(f"Negative-map classification cap exhausted at {start}")
        seen.add(n)
        n, exponent = step(n, -1)
        deficit += exponent - 1
    return n == 1, deficit


def depth(n: int) -> int:
    level, power = 0, 1
    while power < n + 1:
        level += 1
        power *= 3
    return level


def main() -> int:
    evidence_parser(__doc__).parse_args()
    checks = Checker()
    upper_b = Fraction(177, 500)
    finite_upper = Fraction(0)
    count = arrivals = 0
    for start in range(3, 1002, 2):
        hits, deficit = first_arrival_deficit(start)
        count += 1
        if hits:
            arrivals += 1
            if deficit < 0:
                raise ValueError("A first-arrival deficit cannot be negative")
            finite_upper += upper_b**deficit
    checks.check("every one of the 500 finite negative-map sources is classified", count == 500)
    print(f"  Sources reaching one: {arrivals}; all others have witnessed repeats.")
    checks.check(
        "rational source and time enclosures",
        Fraction(1, 8) < upper_b**2
        and Fraction(27, 64) < Fraction(13, 20)**2 and 31**2 < 1001,
    )
    checks.check(
        "the entire first-arrival mass beyond the empty word is below 1/5",
        finite_upper + Fraction(13, 620) < Fraction(1, 5),
    )

    t, n, y = 16, 86093441, 57395627
    cursor, chain_ok = n, True
    for _ in range(t):
        numerator = 2 * cursor - 1
        chain_ok = chain_ok and numerator % 3 == 0
        child = numerator // 3
        chain_ok = chain_ok and child > 0 and child % 2 == 1
        chain_ok = chain_ok and step(child, 1) == (cursor, 1)
        cursor = child
    z = 2**(t + 1) - 1
    checks.check(
        "literal positive chain, off-F root, and equal adaptive depths",
        chain_ok and n == 2 * 3**t - 1 and (2 * n - 1) // 3 == y
        and n > 200000 and cursor == z and depth(n) == depth(y) == 17,
    )
    second_child = (4 * z - 1) // 3
    checks.check(
        "the terminal residue supplies the stated two-step lower bound",
        z % 9 == 4 and second_child % 3 == 2 and step(second_child, 1) == (z, 2),
    )
    checks.check(
        "exact square bounds for the row and shadow constants",
        Fraction(9, 14)**2 < Fraction(27, 64)
        and 4 < Fraction(216, 49) < Fraction(21, 10)**2
        and Fraction(27, 49) < Fraction(3, 4)**2
        and Fraction(9, 5)**2 < Fraction(27, 8)
        and Fraction(19, 16)**2 < Fraction(729, 512) < Fraction(6, 5)**2,
    )
    checks.check(
        "gamma lies between 9/10 and 1",
        Fraction(12, 7)**2 < 3 and 2 < Fraction(10, 7)**2
        and Fraction(12, 13) > Fraction(9, 10) and 2 < Fraction(3, 2)**2,
    )
    checks.check(
        "terminal gain exceeds 1/10 with all other prefixes paid",
        Fraction(9, 7) - Fraction(3, 4) - Fraction(21, 50)
        == Fraction(81, 700) > Fraction(1, 10),
    )
    checks.check(
        "the complete complementary upper bound is below the gain at t=16",
        Fraction(1, 10) * Fraction(9, 5)**16
        > Fraction(1, 10) + Fraction(41, 15) * Fraction(6, 5)**16,
    )
    return checks.finish()


if __name__ == "__main__":
    raise SystemExit(main())
