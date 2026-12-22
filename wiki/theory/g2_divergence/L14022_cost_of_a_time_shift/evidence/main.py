"""Check small entries, constants, strict lifts and the signed overlap bounds.

Run from the claim directory with
uv run --no-sync python evidence/main.py

Use exact integers and fractions, the Python standard library and the
repository tools. Test all lifts through 4096 at offset 12 and both
distances on the complete input intervals for b from 4 through 16.
With --quick test lifts through 128 and both distances through b=8.
Expect a few seconds or less. These checks do not test limiting laws.
"""

from __future__ import annotations

from collections import Counter
from fractions import Fraction

from tools import Checker, evidence_parser

Label = tuple[int, int]


def label(x: int, n: int) -> Label:
    """Return the shortcut site and count of odd departures."""
    count = 0
    for _ in range(n):
        if x % 2:
            count += 1
            x = 3 * x + 1
        x //= 2
    return x, count


def entrance(x: int) -> int:
    """Return 128 if the ordinary cycle has not been entered earlier."""
    for t in range(128):
        if x <= 2:
            return t
        x = label(x, 1)[0]
    return 128


def lift(x: int) -> bool:
    """Test the path from x and the strict odd lift to its next odd target."""
    d = (x & -x).bit_length() - 1
    total = 3 * x + 2**d
    a = (total & -total).bit_length() - 1
    z = total >> a
    if label(x, a) != (z, 1) or z % 3 == 0:
        return False
    for t in range(a + 12, a + 18):
        if (2**t * z) % 9 != 4:
            continue
        w = (2**t * z - 1) // 3
        return w % 6 == 1 and w**128 > 2**t * z**128 and label(w, t) == (z, 1)
    return False


def comparison(b: int) -> tuple[Fraction, bool]:
    """Compute both distances and check the finite overlap on and off the cycle."""
    x = 2**b
    n = 5 * b
    j = (n + 63) // 64
    y = x * Fraction(4, 3) ** j
    left = Counter(label(u, n) for u in range(x + 1, 2 * x + 1))
    right: Counter[Label] = Counter()
    shifted: Counter[Label] = Counter()
    for u in range(int(y) + 1, int(2 * y) + 1):
        v, k = label(u, n)
        w, extra = label(v, 2 * j)
        right[v, k] += 1
        shifted[w, k + extra - j] += 1

    p, q = left.total(), right.total()
    keys = left.keys() | right.keys() | shifted.keys()

    def distance(row: Counter[Label]) -> Fraction:
        return Fraction(sum(abs(left[z] * q - row[z] * p) for z in keys), 2 * p * q)

    def outside(row: Counter[Label]) -> Fraction:
        return Fraction(
            sum(min(left[z] * q, row[z] * p) for z in keys if z[0] > 2), p * q
        )

    gain = distance(right) - distance(shifted)
    unfinished = sum(v for (z, _), v in right.items() if z > 2)
    dominates = all(shifted[z] >= right[z] for z in keys if z[0] <= 2)
    return gain, dominates and outside(shifted) - outside(right) <= gain <= Fraction(
        unfinished, q
    )


def main() -> int:
    """Check the finite inputs and the overlapping labels."""
    args = evidence_parser(__doc__).parse_args()
    heads, last = (128, 8) if args.quick else (4096, 16)
    if args.quick:
        print(
            f'Quick mode checks lifts through {heads} and comparisons through b={last}.'
        )
    chk = Checker()
    latest = max((entrance(x), x) for x in range(1, 129))
    chk.check('Latest first entry through 128', latest == (74, 97))
    chk.check('Large departure correction', 3 * 385**64 < 4 * 384**64)
    chk.check('Bounds on log base two of three', 2**158496 < 3**100000 < 2**158497)
    theta = Fraction(158497, 100000)
    rate = 1 - theta / 2 - Fraction(1, 4096)
    time = (1 + 5 * (2 - theta) / 64) / rate + Fraction(128, 32768)
    chk.check(
        'Upper bound for the record time coefficient', time < Fraction(4986, 1000)
    )
    chk.check(
        f'Strict lifts through {heads}', all(lift(x) for x in range(1, heads + 1))
    )
    for b in range(4, last + 1):
        gain, bounds = comparison(b)
        chk.check(f'Overlap bounds at b={b}', bounds)
        if b == 4:
            chk.check('Negative gain at b=4', gain == Fraction(-1, 21))
    return chk.finish()


if __name__ == '__main__':
    raise SystemExit(main())
