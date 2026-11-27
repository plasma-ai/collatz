"""Exact finite checks of L1069; the proof supplies the universal identities.

Check all even lengths 2..8 over {1,2,3} with even total, both signs,
CRT and normalized integrality, and the two literal unit witnesses of L1067.
Recheck their forced next valuations and the (9,15) shorter-word fold.
Integer/Fraction arithmetic; full mode takes a few seconds. From root:
uv run --no-sync python wiki/theory/g0_cycles/L1069_half_arc_conductor_split/evidence/main.py
"""

from __future__ import annotations

from fractions import Fraction as F
from itertools import product
from math import gcd

from tools import Checker, evidence_parser

checker = Checker(quiet=True)


def require(ok: bool, label: str) -> None:
    """Keep every mathematical obligation active under optimized Python."""
    if not checker.check(label, bool(ok)):
        raise ValueError(label)


def numerator(w: list[int]) -> int:
    """Compute the numerator of a positive odd-step exponent word."""
    n = a = 0
    for e in w:
        n = 3 * n + 2**a
        a += e
    return n


def examine(w: list[int]) -> tuple[list[F], list[F], list[F], list[int]]:
    """Check the stated identities on one literal finite instance."""
    k, a = len(w), sum(w) // 2
    t = k // 2
    d, m = 2**a - 3**t, 2**a + 3**t
    delta = d * m
    require(delta == 2 ** sum(w) - 3**k and gcd(d, m) == 1, 'coprime conductor split')
    nums = [numerator(w)]
    for e in w[:-1]:
        require((3 * nums[-1] + delta) % 2**e == 0, 'exact rotation')
        nums.append((3 * nums[-1] + delta) // 2**e)
    require(3 * nums[-1] + delta == 2 ** w[-1] * nums[0], 'closure')
    xs = [F(n, delta) for n in nums]
    ww = w + w
    hs = [sum(ww[j : j + t]) - a for j in range(k)]
    rs = [xs[j] - F(2) ** hs[j] * xs[(j + t) % k] for j in range(k)]
    ss = [xs[j] + F(2) ** hs[j] * xs[(j + t) % k] for j in range(k)]
    normalized = [F(2) ** max(0, -hs[j]) * rs[j] for j in range(k)]
    require(
        (nums[0] % m == 0) == all(z.denominator == 1 for z in normalized),
        'M-part exactly normalized integrality',
    )
    for j in range(k):
        h = hs[j]
        j1, jt = (j + 1) % k, (j + t) % k
        require(
            2 ** w[j] * rs[j1] == 3 * rs[j] + 1 - F(2) ** h, 'difference recurrence'
        )
        require(2 ** w[j] * ss[j1] == 3 * ss[j] + 1 + F(2) ** h, 'sum recurrence')
        require(hs[jt] == -h and rs[jt] == -(F(2) ** (-h)) * rs[j], 'antisymmetry')
        require(ss[jt] == F(2) ** (-h) * ss[j], 'twisted sum boundary')
        require(xs[j] == (ss[j] + rs[j]) / 2, 'first inverse coordinate')
        require(
            xs[jt] == (ss[j] - rs[j]) / F(2) ** (h + 1), 'second inverse coordinate'
        )
        if h < 0:
            continue
        rotated = ww[j : j + k]
        p, q = numerator(rotated[:t]), numerator(rotated[t:])
        require(rs[j] == F(2**h * q - p, m), 'difference numerator')
        require(ss[j] == F(p + 2**h * q, d), 'sum numerator')
        require(
            (nums[j] % delta == 0)
            == ((p - 2**h * q) % m == 0 and (p + 2**h * q) % d == 0),
            'full CRT closure',
        )
        require(d * xs[jt] == q - 2 ** (a - h) * rs[j], 'literal affine return')
    return xs, rs, ss, hs


def literal(v: list[int], d0: list[int], d1: list[int]) -> list[int]:
    """Build the two-copy exponent word from the displayed carry data."""
    t = len(v)
    return [
        e + ds[i + 1] - ds[i] + ((1 - 2 * b) if i == t - 1 else 0)
        for b, ds in enumerate((d0, d1))
        for i, e in enumerate(v)
    ]


def main() -> int:
    """Run the full declared evidence and propagate every failure."""
    evidence_parser(__doc__, quick=False).parse_args()
    count = 0
    for k in (2, 4, 6, 8):
        for ww in product((1, 2, 3), repeat=k):
            if sum(ww) % 2 == 0:
                examine(list(ww))
                count += 1
    print('complete finite half-arc diagnostics:', count)
    cases = [
        (
            [1, 2, 2, 1, 2, 2, 1, 2, 2],
            [0, 2, 1, 0, 1, 0, 0, 0, 1, 0],
            [0, 2, 1, 2, 2, 1, 0, 0, 0, 0],
            3,
            F(68479, 2617),
        ),
        (
            [1, 2, 1, 2, 2, 1, 1, 1, 2, 1, 2, 2, 2, 2, 2, 1, 2, 1, 2, 2, 1, 2, 2],
            [0, 1, 0, 0, 0, 1, 1, 1, 1, 0, 1, 0, 0, 0, 0, 0, 1, 0, 0, 1, 1, 1, 0, 0],
            [0, 1, 1, 2, 2, 1, 1, 1, 1, 2, 2, 1, 1, 1, 1, 1, 1, 2, 2, 1, 0, 0, 0, 0],
            9,
            F(3162214784199, 43295774645),
        ),
    ]
    for v, d0, d1, crossing, expected_sum in cases:
        w = literal(v, d0, d1)
        require(min(w) >= 1, 'literal witness admissible')
        xs, rs, ss, hs = examine(w)
        t, a = len(v), sum(v)
        require(rs[crossing] == 1 and hs[crossing] == 3, 'unit crossing')
        require(w[crossing] == 2 and rs[crossing + 1] == -1, 'forced next valuation')
        f = w[crossing + t]
        require(
            w[crossing + 1 : crossing + 1 + f] == [1] * f and w[crossing + 1 + f] >= 2,
            'forced run of ones',
        )
        require(ss[0] == expected_sum, 'exact sum coordinate')
        require(ss[t] == ss[0] / 2 and ss[t] != ss[0], 'sum is not a closed half cycle')
        require(
            all(x.denominator > 1 for x in xs), 'M-integral witness is not integral'
        )
        require(
            rs[crossing + t] == -F(1, 8),
            'unnormalized opposite comparison not integral',
        )
        if t == 9:
            u = [1, 2, 1, 1, 3, 2, 1, 1, 3]
            require(F(numerator(u), 2**a - 3**t) == xs[t] - 2, 'known literal fold')
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
