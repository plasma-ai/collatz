#!/usr/bin/env python3
"""Exact finite checks for the focused FCE referee ruling.

Checks the L116(B) numeric crossing, primitive control cycles, and explicit
dense positive rational word fixtures. No integer cycle exclusion is inferred
from the fixtures; no published computation is reverified. Uses the repository Checker; arithmetic is exact.
Default and --quick run the same checks. Expected runtime: under one minute.
"""

from __future__ import annotations

import sys
from fractions import Fraction as Q
from math import gcd

from tools import Checker, evidence_parser

CHECKER = Checker()


def require(predicate: bool, description: str) -> None:
    """Record a check and stop immediately if it fails."""
    CHECKER.check(description, predicate)
    if not predicate:
        raise RuntimeError(description)


def ln_unit(x: Q, terms: int = 48) -> tuple[Q, Q]:
    """ln(x) enclosure for rational 1 <= x <= 2 by the atanh series."""
    t = (x - 1) / (x + 1)
    v = Q(0)
    power = t
    for j in range(terms):
        v += power / (2 * j + 1)
        power *= t * t
    tail = power / ((2 * terms + 1) * (1 - t * t))
    return 2 * v, 2 * (v + tail)


L2 = ln_unit(Q(2))


def ln_bound(x: int | Q) -> tuple[Q, Q]:
    """Enclose the logarithm of a positive rational by range reduction."""
    x = Q(x)
    if x < 1:
        lo, hi = ln_bound(1 / x)
        return -hi, -lo
    a = x.numerator.bit_length() - x.denominator.bit_length()
    if x < 2**a:
        a -= 1
    r = x / (2**a)
    lo, hi = ln_unit(r)
    return a * L2[0] + lo, a * L2[1] + hi


def lg(x: int | Q) -> tuple[Q, Q]:
    """Enclose the base-two logarithm of a positive rational."""
    lo, hi = ln_bound(x)
    if lo >= 0:
        return lo / L2[1], hi / L2[0]
    return lo / L2[0], hi / L2[1]


log3 = lg(3)
cpart = Q(133, 10) * Q(46057, 100000)
cstar = (cpart / L2[1] + 1 - log3[1], cpart / L2[0] + 1 - log3[0])
F = 137500000000


def phi(m: int, k: int) -> tuple[Q, Q]:
    """Enclose k - m*(log2 m + 14.3 log2 k + cstar)."""
    ml, mh = lg(m)
    kl, kh = lg(k)
    return (
        k - m * (mh + Q(143, 10) * kh + cstar[1]),
        k - m * (ml + Q(143, 10) * kl + cstar[0]),
    )


def first_numeric_m(k: int) -> int:
    """Certify the two neighboring integer run counts at the crossing."""
    lo, hi = 230000000, 260000000
    require(phi(lo, k)[0] > 0, f'closed at m={lo}, K={k}')
    require(phi(hi, k)[1] < 0, f'open at m={hi}, K={k}')
    while lo + 1 < hi:
        mid = (lo + hi) // 2
        a, b = phi(mid, k)
        if a > 0:
            lo = mid
        elif b < 0:
            hi = mid
        else:
            raise RuntimeError('log enclosure needs more precision')
    require(
        phi(lo, k)[0] > 0 and phi(hi, k)[1] < 0,
        f'numeric crossing m in ({lo},{hi}), K={k}',
    )
    require(
        Q(143, 10) * hi < k * L2[0],
        'phi is strictly increasing in K above the floor at this m',
    )
    return hi


def shortcut(x: int, a: int, c: int) -> int:
    """Apply the shortcut map with odd rule (a*x+c)/2."""
    return (a * x + c) // 2 if x % 2 else x // 2


def check_cycle(a: int, c: int, orbit: list[int], expected_starts: list[int]) -> None:
    """Replay a primitive control cycle and identify every odd-run start."""
    require(len(set(orbit)) == len(orbit), f'primitive {a}x{c:+} cycle')
    require(
        all(
            shortcut(x, a, c) == orbit[(j + 1) % len(orbit)]
            for j, x in enumerate(orbit)
        ),
        'all control edges and closure',
    )
    starts = [x for j, x in enumerate(orbit) if x % 2 and orbit[j - 1] % 2 == 0]
    require(starts == expected_starts, f'run starts = {starts}')
    if starts:
        m = len(starts)
        r = Q(max(starts), min(starts))
        print(
            'CONTROL',
            a,
            c,
            'K',
            sum(x % 2 for x in orbit),
            'm',
            m,
            'R',
            str(r),
            'R<=m',
            r <= m,
        )
    else:
        print('CONTROL all-odd fixed point: m=0; R undefined')


def word_data(w: list[int]) -> tuple[int, int, int, int, list[int]]:
    """Return exact rational cycle data for a positive exponent word."""
    k = len(w)
    A = sum(w)
    D = 2**A - 3**k
    if D <= 0:
        raise RuntimeError('not a positive cycle cell')
    rho = 0
    h = 0
    for i, e in enumerate(w):
        rho += 3 ** (k - 1 - i) * 2**h
        h += e
    # Rotation numerators share D; avoid repeated Fraction reductions.
    nums = []
    num = rho
    for e in w:
        nums.append(num)
        value = 3 * num + D
        if value % (2**e):
            raise RuntimeError('bad rotation recurrence')
        num = value // (2**e)
        if num % 2 != 1:
            raise RuntimeError('prescribed valuation is not exact')
    if num != rho:
        raise RuntimeError('rational cycle did not close')
    starts = [nums[i] for i in range(k) if w[i - 1] >= 2]
    return k, A, D, rho, starts


def dense_word(t: int) -> tuple[int, int, list[int], list[int]]:
    """A=(1,2), B=(2); t initial A, then balanced remaining A/B.

    a=t^2 copies of A; b is the first integer making the multiplier
    (9/8)^a*(3/4)^b < 1. Thus net log drift is in (-ln(4/3),0).
    """
    a = t * t
    b = 0
    left, right = 3 ** (2 * a), 2 ** (3 * a)
    while left >= right:
        b += 1
        left *= 3
        right *= 4
    remaining = a - t + b
    tokens = [1] * t  # 1 = A; 0 = B
    tokens += [
        ((j + 1) * (a - t)) // remaining - (j * (a - t)) // remaining
        for j in range(remaining)
    ]
    w = [e for token in tokens for e in ((1, 2) if token else (2,))]
    return a, b, tokens, w


def check_dense(t: int) -> None:
    """Check one exact closed rational fixture and its claimed properties."""
    a, b, _tokens, w = dense_word(t)
    k, n, D, rho, starts = word_data(w)
    m = a + b
    require(
        len(starts) == m and k == 2 * a + b and n == k + m,
        f'dense fixture t={t}: (K,n,m)=({k},{n},{m})',
    )
    require(
        len(w) > 0
        and all(e in (1, 2) for e in w)
        and all(w[j - 1] != 1 or e != 1 for j, e in enumerate(w)),
        'all even runs have length 1; all odd runs have length at most 2',
    )
    require(2 ** (n - 1) < 3**k < 2**n, 'fixture belongs to its first-positive cell')
    require(
        all(
            any(w[j] != w[j % d] for j in range(len(w)))
            for d in range(1, len(w))
            if len(w) % d == 0
        ),
        'word and rational cycle have least odd period K',
    )
    r = Q(max(starts), min(starts))
    require(r > Q(9, 8) ** t, 'spread exceeds (9/8)^t')
    require(
        (r > m) == (t >= 96), 'spread threshold: t=64 stays flat; t=96,128 are non-flat'
    )
    if t == 64:
        require(
            min(a, b) > 17,
            'flat fixture has more than 17 defects from every single base circuit',
        )
        require(
            abs(3 * t * k - 2 * t * n) > 3 * k,
            'flat fixture is outside every two-unit-seam balanced shell',
        )
    require(rho % D != 0, 'fixture is rational, not an integer counterexample')
    require((D // gcd(rho, D)) % 2 == 1, 'reduced denominator is odd')
    exponent = r.numerator.bit_length() - r.denominator.bit_length()
    if r < 2**exponent:
        exponent -= 1
    require(
        2**exponent < r < 2 ** (exponent + 1),
        f'dense spread bracket: 2^{exponent} < R < 2^{exponent + 1}',
    )


def main() -> int:
    """Run the complete numerical, control and dense-word checks."""
    evidence_parser(__doc__).parse_args()
    require(
        Q(825238, 100000) < cstar[0] < cstar[1] < Q(825239, 100000),
        'independent rational cstar enclosure',
    )
    require(
        ln_bound(log3[1] + Q(1, 3 * 33000) / L2[0])[1] < Q(46057, 100000),
        'the ln(n/K) rounding allowance holds at the stated minimum 33000',
    )
    first_numeric_m(F)
    first_numeric_m(F + 1)
    # The looser 15.3 log2 K surrogate has a different crossing.
    kl, kh = lg(F)
    surrogate = (
        Q(F) / (Q(153, 10) * kh + cstar[1]),
        Q(F) / (Q(153, 10) * kl + cstar[0]),
    )
    require(
        239395983 < surrogate[0] < surrogate[1] < 239395984,
        'the surrogate 15.3-log crossing has a different certified bracket',
    )
    require(
        Q(17095, 10000) * (log3[1] - 1 + Q(1, 3 * 2**71) / L2[0]) < 1,
        'the linear floor K>1.7095m follows at the stated minimum floor',
    )
    require(
        Q(7, 10) * lg(F)[0] > cstar[1],
        "N1(16) excludes FCE(1)'s flat region above the conditional floor",
    )
    check_cycle(3, -1, [1], [])
    check_cycle(3, -1, [5, 7, 10], [5])
    check_cycle(3, -1, [17, 25, 37, 55, 82, 41, 61, 91, 136, 68, 34], [17, 41])
    check_cycle(5, 1, [1, 3, 8, 4, 2], [1])
    check_cycle(5, 1, [13, 33, 83, 208, 104, 52, 26], [13])
    check_cycle(5, 1, [17, 43, 108, 54, 27, 68, 34], [17, 27])
    for t in (64, 96, 128):
        check_dense(t)
    return CHECKER.finish()


if __name__ == '__main__':
    sys.exit(main())
