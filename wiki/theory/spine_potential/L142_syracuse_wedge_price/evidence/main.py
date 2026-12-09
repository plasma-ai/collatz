#!/usr/bin/env python3
"""Evidence for L142 (Syracuse wedge price).

What this checks
----------------
1. Integer certificates: 10^4 = 10000 < 10368 = 3^4 * 2^7 (the
   deficit certificate of (ii)), 16^2 = 256 < 288 = 3^2 * 2^5 (the
   reversal ceiling certificate of (iii)), the wedge sign 3 < 4 < 5,
   and the two remark-only slogan constants 3^8 < 2^13, 5^16 > 2^35.
2. Span identity (i) on EVERY span of the (3, 1) orbits of 27, 703,
   871, 26623 (cut at 1), of the 5n+1 orbit of 7, and of a 3n-1
   orbit through its cycle -- the cleared identity is map-generic.
3. Deficit (ii) on every span of the four (3, 1) orbits: every
   off-base non-descending span has 4e <= 7p - 1 (non-vacuously
   many), and a corrupted-span probe confirms the identity checker
   rejects false data.
4. Forced descent, zero-hit scan + controls: on the (3, 1) data NO
   span with e >= 2p, off-base heads, and x_p >= x_0 exists at all
   (violation search expecting zero hits); the trivial cycle 1 -> 1
   (p = 1, v = 2) is non-descending AT the natural rate and is
   excluded exactly by the off-base floor (the hypothesis is
   load-bearing); the SAME scanner on the (5, 1) orbit of 7 MUST
   find hits (mutation control -- the scanner can find things).
5. Reversal (iii) on the (5, 1) orbit of 7: every up-to-natural
   span (e <= 2p) grows geometrically (4^p x_p > 5^p x_0), every
   off-base non-descending span obeys the ceiling 2e <= 5p - 1, and
   at/above-natural non-descending all-off-base witnesses exist in
   quantity -- the deficit mechanism is 6-specific.
6. Composition (iv): greedy germ-episode ledger over the ride of 27
   (the L112 rig re-authored); every off-base non-descending span
   containing completed episodes satisfies
   sum(d_i - r_i) <= e <= (7p - 1)/4 with the charge computed from
   the episodes booked inside the span.
7. Per-floor rate machinery: smallest certified q/s with
   (a m + b)^s < m^s 2^q reproduces (7, 4) at floor 3 on (3, 1) and
   (10, 4) on (5, 1) when s <= 4; at s <= 24 it returns the sharper
   (40, 23); the certified rate is <= 8/5 at floor 81 and stays
   strictly above log2 3 (2^q > 3^s checked as integers) on a floor
   battery.

Exact integer/Fraction arithmetic only; no floats. Deterministic.
Exit 0 iff all checks pass.

Runtime: ~0.04 s (--quick), ~10 s (default = full; the full-mode
cost is the exact-integer product identity over every span of the
26623 ride).
"""

from __future__ import annotations

import sys
from fractions import Fraction
from typing import Any

# ---------------------------------------------------------------- maps

COLLATZ = (3, 1)
COUSIN_5N_PLUS_1 = (5, 1)
COUSIN_3N_MINUS_1 = (3, -1)


def v2(n: Any) -> Any:
    """2-adic valuation of a nonzero integer."""
    n = abs(int(n))
    if n == 0:
        raise ValueError('v2(0) undefined')
    k = 0
    while n % 2 == 0:
        n //= 2
        k += 1
    return k


def syr(n: Any, ab: Any = COLLATZ) -> Any:
    """One Syracuse block on odd n: (next odd value, valuation)."""
    a, b = ab
    m = a * n + b
    v = v2(m)
    return m >> v, v


def orbit_blocks(n: Any, max_blocks: Any, ab: Any = COLLATZ, stop: Any = 1) -> Any:
    """Odd values and valuations of n's (a, b) Syracuse orbit, at most max_blocks blocks, cut when the value `stop` is reached."""
    vals, vs = [n], []
    m = n
    while m != stop and len(vs) < max_blocks:
        m, v = syr(m, ab)
        vals.append(m)
        vs.append(v)
    return vals, vs


# ---------------------------------------------------- span primitives


def span_identity_holds(odds: Any, vs: Any, ab: Any) -> Any:
    """(i) instance: 2^e x_p prod_{j<p} x_j = x_0 prod_{j<p} (a x_j + b), all in integers."""
    a, b = ab
    e = sum(vs)
    lhs = 2**e * odds[-1]
    rhs = odds[0]
    for x in odds[:-1]:
        lhs *= x
        rhs *= a * x + b
    return lhs == rhs


def off_base(odds: Any) -> Any:
    """Off-base span: every window-head value x_j (j < p) is >= 3."""
    return all(x >= 3 for x in odds[:-1])


def every_span(odds: Any, vs: Any) -> Any:
    """Yield (window_odds, window_vs) for every span of the block data: all 1 <= i < j <= len(vs) windows."""
    for i in range(len(vs)):
        for j in range(i + 1, len(vs) + 1):
            yield odds[i : j + 1], vs[i:j]


# ------------------------------------------------------------- checks


def check_certificates() -> None:
    """Leg 1: the certificates as spelled-out integer literals."""
    if not (10**4 == 10000 and 3**4 * 2**7 == 10368):
        raise AssertionError(
            'check failed: 10 ** 4 == 10000 and 3 ** 4 * 2 ** 7 == 10368'
        )
    if not (10000 < 10368):
        raise AssertionError('check failed: 10000 < 10368')
    if not (16**2 == 256 and 3**2 * 2**5 == 288):
        raise AssertionError('check failed: 16 ** 2 == 256 and 3 ** 2 * 2 ** 5 == 288')
    if not (256 < 288):
        raise AssertionError('check failed: 256 < 288')
    if not (3 < 2**2 < 5):
        raise AssertionError('check failed: 3 < 2 ** 2 < 5')
    if not (3**8 < 2**13 and 5**16 > 2**35):  # remark-only slogans
        raise AssertionError('check failed: 3 ** 8 < 2 ** 13 and 5 ** 16 > 2 ** 35')


def check_identity_and_deficit(quick: bool) -> Any:
    """Legs 2-4: identity on three maps, deficit + forced descent on (3, 1), the zero-hit scan with its two controls."""
    starts = (27, 703) if quick else (27, 703, 871, 26623)
    total = nondesc = 0
    for n0 in starts:
        odds, vs = orbit_blocks(n0, 10**6, COLLATZ)
        if not (odds[-1] == 1):  # full ride to 1
            raise AssertionError(n0)
        for w_odds, w_vs in every_span(odds, vs):
            if not (span_identity_holds(w_odds, w_vs, COLLATZ)):
                raise AssertionError(n0)
            p, e = len(w_vs), sum(w_vs)
            if off_base(w_odds) and w_odds[-1] >= w_odds[0]:
                nondesc += 1
                if not (4 * e <= 7 * p - 1):
                    raise AssertionError((n0, w_odds[0], p, e))
            # zero-hit scan: e >= 2p + off-base + non-descending
            # never coexist anywhere in the data
            if off_base(w_odds) and e >= 2 * p and w_odds[-1] >= w_odds[0]:
                raise AssertionError((n0, p, e))
            total += 1
    if not (nondesc > (300 if quick else 3000)):  # non-vacuous
        raise AssertionError('check failed: nondesc > (300 if quick else 3000)')

    # identity is map-generic: (5, 1) orbit of 7 and a (3, -1) orbit
    for ab, n0, blocks in (
        (COUSIN_5N_PLUS_1, 7, 60 if quick else 400),
        (COUSIN_3N_MINUS_1, 17, 40),
    ):
        odds, vs = orbit_blocks(n0, blocks, ab, stop=0)
        for w_odds, w_vs in every_span(odds, vs):
            if not (span_identity_holds(w_odds, w_vs, ab)):
                raise AssertionError((ab, n0))

    # corrupted-span probe: the identity checker must reject a span
    # whose valuation list is off by one halving
    odds, vs = orbit_blocks(27, 8, COLLATZ)
    bad = list(vs)
    bad[0] += 1
    if span_identity_holds(odds, bad, COLLATZ):
        raise AssertionError(
            'check failed: not span_identity_holds(odds, bad, COLLATZ)'
        )

    # trivial-cycle exhibit: 1 -> 1 has p = 1, v = 2 (e = 2p exactly),
    # is non-descending, and FAILS the deficit display -- the off-base
    # floor excludes exactly this
    t_odds, t_vs = [1, 1], [2]
    if not (span_identity_holds(t_odds, t_vs, COLLATZ)):
        raise AssertionError('check failed: span_identity_holds(t_odds, t_vs, COLLATZ)')
    if not (t_odds[-1] >= t_odds[0] and sum(t_vs) == 2 * len(t_vs)):
        raise AssertionError(
            'check failed: t_odds[-1] >= t_odds[0] and sum(t_vs) == 2 * len(t_vs)'
        )
    if 4 * sum(t_vs) <= 7 * len(t_vs) - 1:
        raise AssertionError('check failed: not 4 * sum(t_vs) <= 7 * len(t_vs) - 1')
    if off_base(t_odds):
        raise AssertionError('check failed: not off_base(t_odds)')
    return total


def check_reversal(quick: bool) -> Any:
    """Leg 5: the 5x+1 reversal on the orbit of 7 -- growth at up-to-natural rate, the off-base non-descending ceiling, and the at/above-natural non-descending witnesses (mutation control for the (3, 1) zero-hit scan: this scanner DOES find hits here)."""
    blocks = 60 if quick else 400
    odds, vs = orbit_blocks(7, blocks, COUSIN_5N_PLUS_1, stop=0)
    if not (min(odds) == 7):  # never returns below 7: all-off-base data
        raise AssertionError('check failed: min(odds) == 7')
    growth = ceiling = witnesses = 0
    for w_odds, w_vs in every_span(odds, vs):
        p, e = len(w_vs), sum(w_vs)
        if e <= 2 * p:
            if not (4**p * w_odds[-1] > 5**p * w_odds[0]):
                raise AssertionError((p, e))
            growth += 1
        if off_base(w_odds) and w_odds[-1] >= w_odds[0]:
            if not (2 * e <= 5 * p - 1):
                raise AssertionError((p, e))
            ceiling += 1
        if e >= 2 * p and off_base(w_odds) and w_odds[-1] >= w_odds[0]:
            witnesses += 1
    if not (growth > (500 if quick else 30000)):
        raise AssertionError('check failed: growth > (500 if quick else 30000)')
    if not (ceiling > (500 if quick else 30000)):
        raise AssertionError('check failed: ceiling > (500 if quick else 30000)')
    if not (witnesses > (500 if quick else 40000)):  # the control hits
        raise AssertionError('check failed: witnesses > (500 if quick else 40000)')
    return growth, ceiling, witnesses


# ------------------------------------------- episode ledger (L112 rig)

GERM_CYCLES = (
    ('fix', (Fraction(-1),), (1,)),
    ('c5', (Fraction(-5), Fraction(-7)), (1, 2)),
    (
        'c17',
        (
            Fraction(-17),
            Fraction(-25),
            Fraction(-37),
            Fraction(-55),
            Fraction(-41),
            Fraction(-61),
            Fraction(-91),
        ),
        (1, 1, 1, 2, 1, 1, 4),
    ),
)


def periodic_point(word: Any, ab: Any = COLLATZ) -> Any:
    """Exact fixed point of the word's affine block composition."""
    a, b = ab
    p, q = Fraction(1), Fraction(0)
    for v in word:
        p = a * p / 2**v
        q = (a * q + b) / 2**v
    return q / (1 - p)


def germ_points(cycles: Any) -> Any:
    """All (name, phase, point, rotated v-word) germ entries."""
    out = []
    for name, pts, word in cycles:
        for i, x in enumerate(pts):
            out.append((name, i, x, word[i:] + word[:i]))
    return out


def depth(n: Any, x: Any) -> Any:
    """v2(n - x) for odd n and an odd-denominator rational x != n."""
    diff = Fraction(n) - x
    return v2(diff.numerator)


def follow_channel(n: Any, xi: Any, word: Any, ab: Any = COLLATZ) -> Any:
    """Track odd n against germ xi's channel to the first divergence block; returns (entry depth, blocks ridden, exit residual) where the residual is the last in-lock residual at tie exits and 0 at divergence exits (the L112 episode convention)."""
    d = depth(n, xi)
    if not (d >= 1):
        raise AssertionError('check failed: d >= 1')
    pts = germ_points(GERM_CYCLES)
    c, m, e_used, j = xi, n, 0, 0
    while True:
        r = d - e_used
        if not (depth(m, c) == r):
            raise AssertionError('check failed: depth(m, c) == r')
        tie = any(
            r == v2((c - x).numerator) and depth(m, x) > r
            for _n2, _p2, x, _w2 in pts
            if x != c and Fraction(m) != x
        )
        B = word[j % len(word)]
        m_next, A = syr(m, ab)
        if A != B:
            r_exit = r if tie else 0
            return d, j + 1, r_exit
        c = (3 * c + 1) / 2**B
        m = m_next
        e_used += B
        j += 1


def episode_spans(n0: Any, K: Any, min_depth: Any = 2) -> Any:
    """Leg 6 rig: greedy episode decomposition of the first K blocks of n0's (3, 1) orbit, then every off-base non-descending span of the data checked against sum(d_i - r_i) <= e <= (7p - 1)/4 with the charge summed over episodes completed INSIDE the span.

    Returns (spans checked, episode-carrying spans).
    """
    odds, vs = orbit_blocks(n0, K, COLLATZ)
    pts = germ_points(GERM_CYCLES)
    # book episodes: (start block, blocks ridden incl. divergence, d, r)
    episodes = []
    blk = 0
    while blk < len(vs):
        m = odds[blk]
        dep, x, w = max(
            ((depth(m, x), x, w) for _n, _p, x, w in pts), key=lambda t: t[0]
        )
        if dep >= min_depth:
            d, ride, r = follow_channel(m, x, w)
            if blk + ride <= len(vs):
                episodes.append((blk, ride, d, r))
                blk += ride
                continue
        blk += 1
    checked = carrying = 0
    for i in range(len(vs)):
        for j in range(i + 1, len(vs) + 1):
            w_odds, w_vs = odds[i : j + 1], vs[i:j]
            if not (off_base(w_odds) and w_odds[-1] >= w_odds[0]):
                continue
            p, e = len(w_vs), sum(w_vs)
            charge = sum(
                d - r for b, ride, d, r in episodes if b >= i and b + ride <= j
            )
            if not (4 * charge <= 4 * e <= 7 * p - 1):
                raise AssertionError((n0, i, j))
            checked += 1
            if charge > 0:
                carrying += 1
    return checked, carrying


# --------------------------------------------- per-floor certificates


def floor_rate_certificate(m: Any, ab: Any = COLLATZ, max_s: Any = 24) -> Any:
    """Best certified bits-per-step ceiling q/s (s <= max_s) for off-base-at-floor-m non-descending spans: smallest q/s with (a m + b)^s < m^s 2^q, certified by that integer comparison.

    Returns (q, s).
    """
    a, b = ab
    best = None
    for s in range(1, max_s + 1):
        base, floor_pow = (a * m + b) ** s, m**s
        q = 0
        while floor_pow * 2**q <= base:
            q += 1
        if best is None or Fraction(q, s) < Fraction(*best):
            best = (q, s)
    return best


def check_floor_rates(quick: bool) -> None:
    """Leg 7: the machinery reproduces the shipped certificates and tightens toward log2 3 while staying strictly above it."""
    if not (floor_rate_certificate(3, COLLATZ, max_s=4) == (7, 4)):
        raise AssertionError(
            'check failed: floor_rate_certificate(3, COLLATZ, max_s=4) == (7, 4)'
        )
    q5, s5 = floor_rate_certificate(3, COUSIN_5N_PLUS_1, max_s=4)
    if not (Fraction(q5, s5) == Fraction(5, 2)):  # the (iii) ceiling rate
        raise AssertionError('check failed: Fraction(q5, s5) == Fraction(5, 2)')
    if not quick:
        q, s = floor_rate_certificate(3, COLLATZ, max_s=24)
        if not ((q, s) == (40, 23) and Fraction(q, s) < Fraction(7, 4)):
            raise AssertionError(
                'check failed: (q, s) == (40, 23) and Fraction(q, s) < Fraction(7, 4)'
            )
        q81, s81 = floor_rate_certificate(81, COLLATZ, max_s=24)
        if not (Fraction(q81, s81) <= Fraction(8, 5)):
            raise AssertionError('check failed: Fraction(q81, s81) <= Fraction(8, 5)')
    floors = (3, 5, 9) if quick else (3, 5, 9, 27, 81, 243, 6561)
    for m in floors:
        q, s = floor_rate_certificate(m, COLLATZ, max_s=8 if quick else 24)
        if not ((3 * m + 1) ** s < m**s * 2**q):  # the certificate
            raise AssertionError('check failed: (3 * m + 1) ** s < m ** s * 2 ** q')
        if not (2**q > 3**s):  # strictly above log2 3
            raise AssertionError('check failed: 2 ** q > 3 ** s')


# --------------------------------------------------------------- main


def main() -> Any:
    """Run the evidence verification suite."""
    quick = '--quick' in sys.argv[1:]
    check_certificates()
    print('leg 1 certificates: PASS')
    total = check_identity_and_deficit(quick)
    print(
        f'legs 2-4 identity/deficit/zero-hit scan: PASS ({total} spans, controls armed)'
    )
    growth, ceiling, witnesses = check_reversal(quick)
    print(
        f'leg 5 reversal: PASS ({growth} growth, {ceiling} ceiling, '
        f'{witnesses} at/above-natural non-descending witnesses)'
    )
    checked, carrying = episode_spans(27, 60 if quick else 111)
    if not (carrying > 0):  # non-vacuous composition
        raise AssertionError('check failed: carrying > 0')
    print(
        f'leg 6 composition: PASS ({checked} off-base non-descending '
        f'spans, {carrying} episode-carrying)'
    )
    check_floor_rates(quick)
    print('leg 7 floor rates: PASS')
    print('L142 evidence: ALL GREEN')
    return 0


if __name__ == '__main__':
    sys.exit(main())
