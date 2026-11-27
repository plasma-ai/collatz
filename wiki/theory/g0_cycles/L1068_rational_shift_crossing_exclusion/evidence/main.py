"""Exact finite diagnostics for L1068; the companion proof supplies uniformity.

Check every word over {1,2,3} of length 2..8 and every eligible
non-invariant shift, both conductor signs, named examples, and integer
controls. Arithmetic is integer/Fraction. Full mode takes a few seconds.
From the repository root:
uv run --no-sync python wiki/theory/g0_cycles/L1068_rational_shift_crossing_exclusion/evidence/main.py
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


def rotations(w: list[int], p: int = 3, b: int = 1) -> tuple[int, list[int]]:
    """Construct exact cycle numerators and check their affine recurrence."""
    n = a = 0
    for e in w:
        n = p * n + b * 2**a
        a += e
    delta = 2**a - p ** len(w)
    ns = [n]
    for e in w[:-1]:
        require((p * ns[-1] + b * delta) % 2**e == 0, 'exact rotation')
        ns.append((p * ns[-1] + b * delta) // 2**e)
    require(p * ns[-1] + b * delta == 2 ** w[-1] * ns[0], 'full closure')
    return delta, ns


def examine(w: list[int], tau: int) -> bool:
    """Check the stated identities on one literal finite instance."""
    k, a = len(w), sum(w)
    require(tau * a % k == 0, 'integral average')
    require(w != w[tau:] + w[:tau], 'non-invariant shift')
    delta, ns = rotations(w)
    xs = [F(n, delta) for n in ns]
    ww = w + w
    hs = [sum(ww[j : j + tau]) - tau * a // k for j in range(k)]
    rs = [xs[j] - F(2) ** hs[j] * xs[(j + tau) % k] for j in range(k)]
    require(all(rs), 'all comparisons nonzero')
    for j in range(k):
        require(
            2 ** w[j] * rs[(j + 1) % k] == 3 * rs[j] + 1 - F(2) ** hs[j],
            'comparison recurrence',
        )
    g = gcd(k, tau)
    for j in range(g):
        require(
            sum(hs[(j + z * tau) % k] for z in range(k // g)) == 0,
            'scale product one on each shift orbit',
        )
    cross = [j for j in range(k) if rs[j] > 0 > rs[(j + 1) % k]]
    require(bool(cross), 'strict crossing exists')
    for j in cross:
        require(hs[j] >= 1 and 0 < 3 * rs[j] < 2 ** hs[j] - 1, 'crossing bound')
    if max(hs) <= 2:
        for j in cross:
            require(0 < rs[j] < 1, 'small residual')
            n = ns[j] - 2 ** hs[j] * ns[(j + tau) % k]
            require(n % 2 != 0 and F(n, delta) == rs[j], 'odd full-conductor numerator')
        require(ns[0] % delta != 0, 'word nonintegral')
        return True
    return False


def main() -> int:
    """Run the full declared evidence and propagate every failure."""
    evidence_parser(__doc__, quick=False).parse_args()
    tested = small = 0
    for k in range(2, 9):
        for ww in product((1, 2, 3), repeat=k):
            w = list(ww)
            for tau in range(1, k):
                if tau * sum(w) % k or w == w[tau:] + w[:tau]:
                    continue
                small += examine(w, tau)
                tested += 1
    print(
        'complete finite word/shift diagnostics:', tested, 'small-discrepancy:', small
    )
    delta, ns = rotations([1, 2, 3])
    require(F(ns[2] - 2 * ns[0], delta) == F(3, 37), 'odd-length crossing witness')
    for w in ([1, 2, 2, 2, 3, 1, 1, 2], [1, 2, 1, 2, 1, 3]):
        require(examine(w, len(w) // 2), 'half-shift calibration')
    controls = [
        (3, 1, [1], -1),
        (3, 1, [1, 2], -5),
        (3, 1, [1, 1, 1, 2, 1, 1, 4], -17),
        (3, -1, [1, 2], 5),
        (3, -1, [1, 1, 1, 2, 1, 1, 4], 17),
        (5, 1, [1, 1, 5], 13),
        (5, 1, [1, 3, 3], 17),
    ]
    for p, b, w, start in controls:
        delta, ns = rotations(w, p, b)
        require(F(ns[0], delta) == start, 'actual control start')
        require(all(F(n, delta).denominator == 1 for n in ns), 'integral control orbit')
        require(gcd(len(w), sum(w)) == 1, 'primitive control has coprime totals')
        for copies in (2, 3, 4):
            repeated = w * copies
            for tau in range(1, len(repeated)):
                if tau * sum(repeated) % len(repeated) == 0:
                    require(
                        repeated == repeated[tau:] + repeated[:tau],
                        'eligible repeated-control shift is invariant',
                    )
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
