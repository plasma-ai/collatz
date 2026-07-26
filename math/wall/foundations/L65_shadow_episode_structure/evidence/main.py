#!/usr/bin/env python3
"""Evidence for L65 (shadow-episode structure).

What this checks
----------------
1. Overshoot certificate: 2^60 > 6^23 as integer literals, and its
   reading 23/60 > 1/3 + 1/20 in exact fractions (the forced
   odd-density overshoot > 1/20 named by the (iii) falsifier
   constraint).
2. Word apparatus: for the episode germs used below (w = 10 at
   x_w = -1 and w = 10100 at x_w = -5 under C; w = 100 at x_w = -1
   under 5x+1), the affine period map F_w(x) = M x + c_w is
   recomputed from the word, its fixed point c_w/(1 - M) matches
   the stated germ exactly, 2^e - 3^a (resp. 2^e - 5^a) is odd,
   x_w < 0, and the C-itinerary of x_w (exact Fraction orbit)
   spells w^inf -- realizability.
3. Episode theorem (i) at w = 10 and w = 10100: for every depth d
   in the sweep and the two smallest positive integers with
   v_2(n - x_w) = d exactly, the actual C-orbit follows w for at
   least floor((d-e)/e) full periods, each period's value matches
   x_w + M^j (n - x_w) exactly, the depth ledger reads d - je,
   each period consumes exactly e halvings, and the value after
   the guaranteed periods exceeds M^J n (exit growth, checked as
   an exact rational inequality).
4. The 27-orbit anchor: v_2(31 + 1) = 5 and the famous ascent
   31 -> 47 -> 71 -> 107 -> 161 is EXACTLY the depth-5 episode at
   -1 (values -1 + 32 (3/2)^j, ledger 5 - j, guaranteed period
   count 4), with the break exactly at ledger value 1.
5. Depth budget (ii) along the orbits of 27, 703, 871, 26623,
   15099 (cut at 1): the chain 2^{e(k)} <= 4^{a(k)} n_0 holds at
   every prefix k; greedily enumerated disjoint episodes at the
   germs -1 and -5 satisfy sum(d_i - 2 e_i) <= e(k) at every k,
   and the floor bookkeeping J e >= d - 2e holds per episode.
6. Depth bridge (ii'): for every pair 1 <= m < n <= sweep bound,
   the number e of even symbols in the longest common itinerary
   prefix satisfies v_2(n - m) >= e (checked exactly; the prefix
   is cut at 64 symbols, enough since e <= v_2(n - m) <= log2 of
   the bound).
7. 5x+1 falsifier control: the identical episode protocol passes
   for 5n+1's expanding word 100 (M = 5/4, x_w = -1) -- (i) is
   map-generic bookkeeping; the obstruction content lives in
   (iii) and must consume the 6-specific overshoot of check 1.

Exact integer/Fraction arithmetic only; no floats. Deterministic.
Exit 0 iff all checks pass.

Runtime: ~0.1 s (--quick), ~0.2 s (default = full; the extra cost
is the deeper episode sweeps and the 400^2/2 bridge pairs).
"""

import sys
from fractions import Fraction

from tools import Checker, evidence_parser, v2

# ------------------------------------------------------------- charter map


def c_rat(x, m=3):
    """One charter step on a rational with odd denominator: parity is
    the numerator's parity (the denominator is a 2-adic unit)."""
    if x.numerator % 2 == 0:
        return x / 2
    return m * x + 1


def c_int(n, m=3):
    """One charter step on an integer."""
    return n // 2 if n % 2 == 0 else m * n + 1


def v2_frac(x):
    """2-adic valuation of a nonzero Fraction with odd denominator."""
    return v2(x.numerator)


# ---------------------------------------------------------- word apparatus


def period_map(word, m=3):
    """(M, c) of the affine period map of a 01-word, composed in word
    order (symbol 1: x -> m x + 1; symbol 0: x -> x/2)."""
    M, c = Fraction(1), Fraction(0)
    for symbol in word:
        if symbol == '1':
            M, c = m * M, m * c + 1
        else:
            M, c = M / 2, c / 2
    return M, c


def fixed_point(word, m=3):
    """Unique fixed point of the period map (word not all-even)."""
    M, c = period_map(word, m)
    return c / (1 - M)


def itinerary_spells(x, word, periods, m=3):
    """The Fraction orbit of x spells word^periods exactly."""
    for _ in range(periods):
        for symbol in word:
            odd = x.numerator % 2 == 1
            if ('1' if odd else '0') != symbol:
                return False
            x = c_rat(x, m)
    return True


# --------------------------------------------------------- episode protocol


def episode_protocol(checker, label, word, x_w, depths, m=3):
    """Run the full (i) protocol at one germ over a depth sweep.

    For each depth d and each of the two smallest positive integers
    with v_2(n - x_w) = d exactly, follow the actual orbit and check
    following, exact values, ledger, halving counts, and exit growth.
    Records one summary check per germ (details fail loudly).
    """
    e = word.count('0')
    M, _ = period_map(word, m)
    q = x_w.denominator
    ok = True
    entries = 0
    for d in depths:
        # the two smallest positive n with v_2(n - x_w) = d exactly:
        # n === x_w (mod 2^d), not (mod 2^{d+1}); n - x_w = (qn - r)/q
        # with q odd, so solve qn === r (mod 2^d) with an odd cofactor.
        r = x_w.numerator
        base = (r * pow(q, -1, 2 ** (d + 1))) % 2 ** (d + 1)
        candidates = []
        n = base % 2 ** d
        while len(candidates) < 2:
            if n > 0 and v2_frac(n - x_w) == d:
                candidates.append(n)
            n += 2 ** d
        for n in candidates:
            entries += 1
            J = (d - e) // e
            # follow J full periods, checking per-period exactness
            value = n
            halvings = 0
            followed = True
            for j in range(1, J + 1):
                for symbol in word:
                    odd = value % 2 == 1
                    if ('1' if odd else '0') != symbol:
                        followed = False
                        break
                    if not odd:
                        halvings += 1
                    value = c_int(value, m)
                if not followed:
                    break
                exact = x_w + M ** j * (n - x_w)
                if Fraction(value) != exact:
                    ok = checker.check(
                        f'{label}: exact value at d={d}, j={j}', False)
                    followed = False
                    break
                if v2_frac(value - x_w) != d - j * e:
                    ok = checker.check(
                        f'{label}: ledger at d={d}, j={j}', False)
                    followed = False
                    break
                if halvings != j * e:
                    ok = checker.check(
                        f'{label}: halvings at d={d}, j={j}', False)
                    followed = False
                    break
            if not followed:
                ok = False
                checker.check(f'{label}: following at d={d}, n={n}', False)
                continue
            # exit growth after the guaranteed J periods
            if J >= 1 and not Fraction(value) > M ** J * n:
                ok = checker.check(f'{label}: exit growth at d={d}', False)
    checker.check(
        f'{label}: episode protocol (following, exact values, ledger, '
        f'halvings, exit growth) over {entries} exact-depth entries', ok)


# ------------------------------------------------------------------- main

arguments = evidence_parser(
    'Verify L65: episode theorem, depth budget, depth bridge, '
    'overshoot certificate, and the 5x+1 map-genericity control.'
).parse_args()
checker = Checker()

# 1. overshoot certificate
checker.check('2^60 = 1152921504606846976 > 789730223053602816 = 6^23',
              2 ** 60 == 1152921504606846976
              and 6 ** 23 == 789730223053602816
              and 2 ** 60 > 6 ** 23)
checker.check('overshoot reading: 23/60 = 1/3 + 1/20 exactly, so '
              'log_6 2 > 23/60 forces overshoot > 1/20',
              Fraction(23, 60) == Fraction(1, 3) + Fraction(1, 20))

# 2. word apparatus at the three germs
for word, germ, m in (('10', Fraction(-1), 3),
                      ('10100', Fraction(-5), 3),
                      ('100', Fraction(-1), 5)):
    a, e = word.count('1'), word.count('0')
    M, _ = period_map(word, m)
    x_w = fixed_point(word, m)
    checker.check(
        f'germ of {word} (m={m}): fixed point {germ}, M = {M} > 1, '
        f'2^e - {m}^a odd, x_w < 0, realizable',
        x_w == germ and M > 1 and (2 ** e - m ** a) % 2 == 1
        and x_w < 0 and itinerary_spells(x_w, word, 4, m))

# 3. episode protocol under C
deep = 24 if arguments.quick else 40
episode_protocol(checker, 'C, w=10 at -1', '10', Fraction(-1),
                 range(2, deep + 1))
episode_protocol(checker, 'C, w=10100 at -5', '10100', Fraction(-5),
                 range(4, deep - 3 + 1))

# 4. the 27-orbit anchor
anchor_ok = v2(31 + 1) == 5
value, M = 31, Fraction(3, 2)
for j in range(1, 5):
    value = c_int(c_int(value))
    anchor_ok = (anchor_ok and value == [47, 71, 107, 161][j - 1]
                 and Fraction(value) == -1 + 32 * M ** j
                 and v2(value + 1) == 5 - j)
checker.check('27-orbit anchor: 31 -> 47 -> 71 -> 107 -> 161 is exactly '
              'the depth-5 episode at -1 (ledger 5-j, break at ledger 1)',
              anchor_ok and v2(161 + 1) == 1)

# 5. depth budget along test orbits
GERMS = (('10', Fraction(-1)), ('10100', Fraction(-5)))
orbit_starts = (27, 703) if arguments.quick else (27, 703, 871, 26623, 15099)
budget_ok = True
for n0 in orbit_starts:
    # full orbit to 1
    orbit = [n0]
    while orbit[-1] != 1:
        orbit.append(c_int(orbit[-1]))
    # chain at every prefix
    a_count = e_count = 0
    episodes = []          # (start step, end step, d_i, e_i)
    guard = 0              # next step index free for an episode
    for k, value in enumerate(orbit[:-1]):
        # greedy disjoint episode enumeration at the two germs
        if k >= guard:
            for word, x_w in GERMS:
                e_w = word.count('0')
                d = v2_frac(value - x_w)
                if d >= e_w + 1:
                    J = (d - e_w) // e_w
                    if J >= 1:
                        span = J * len(word)
                        episodes.append((k, k + span, d, e_w))
                        guard = k + span
                        budget_ok = budget_ok and J * e_w >= d - 2 * e_w
                    break
        if orbit[k] % 2 == 1:
            a_count += 1
        else:
            e_count += 1
        k_now = k + 1
        if 2 ** e_count > 4 ** a_count * n0:
            budget_ok = checker.check(
                f'chain 2^e(k) <= 4^a(k) n_0 at n_0={n0}, k={k_now}', False)
        spent = sum(d - 2 * e_w for (_, t, d, e_w) in episodes
                    if t <= k_now)
        if spent > e_count:
            budget_ok = checker.check(
                f'budget at n_0={n0}, k={k_now}', False)
checker.check('depth budget: chain + sum(d_i - 2e_i) <= e(k) + per-episode '
              f'J e >= d - 2e along orbits {orbit_starts}', budget_ok)

# 6. depth bridge on integer pairs
bound = 120 if arguments.quick else 400
bridge_ok = True
for n in range(2, bound + 1):
    for m_ in range(1, n):
        x, y, evens = n, m_, 0
        for _ in range(64):
            if (x % 2) != (y % 2):
                break
            if x % 2 == 0:
                evens += 1
            x, y = c_int(x), c_int(y)
        if v2(n - m_) < evens:
            bridge_ok = checker.check(
                f'bridge at pair ({n}, {m_})', False)
checker.check(
    f'depth bridge: v_2(n - m) >= evens of common itinerary prefix, '
    f'all pairs 1 <= m < n <= {bound}', bridge_ok)

# 7. 5x+1 falsifier control
episode_protocol(checker, '5x+1, w=100 at -1', '100', Fraction(-1),
                 range(3, (16 if arguments.quick else 30) + 1), m=5)

sys.exit(checker.finish())
