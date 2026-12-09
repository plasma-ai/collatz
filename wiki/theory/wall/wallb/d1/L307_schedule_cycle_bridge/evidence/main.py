#!/usr/bin/env python3
"""Evidence for L307 (the schedule-cycle bridge).

What this checks (exact integer/rational arithmetic in every verdict
path; q = 3, T(x) = (3x+1)/2 for odd x, x/2 for even x; T_- is the
3n-1 companion on positive rationals):

1. Lift soundness (underpins every floor): an n-letter parity word is
   constant on classes mod 2^n, and the constructive lift returns the
   exact minimal positive realizer for ALL 512 words of length 9;
   a perturbed representative breaks its word (control).
2. Affine exactness: following word u maps x -> (3^k x + c_u)/2^b
   with c_u = Sum over 1-positions i of 3^(ones after i) 2^i, equal
   to the direct orbit on class members at O = 3, 5, 17; the worked
   O = 3 instance (k, c, b) = (3, 116, 6), A(100) = 44; c = 117
   fails (control).
3. BR0 cylinder floor: lift(0||W*(O)||0) = 2^(N+1) - 28 and the
   representative walks the word, at EVERY odd O in 3..29; brute
   uniqueness below 2^(N+1) at O = 3 (x = 100) and O = 5 (x = 996)
   (full mode adds O = 7, x = 8164); the anchor orbit
   28 -> 14 -> 7 -> 10 -> 5 -> 7 under T_- (the minus cycle's
   basin); the worked orbit of 100 with 25 == -7 mod 32; a shifted
   representative breaks the word (control).
4. BR-P/BR-K, the pinch: at (17, 27) the exact kill --
   floor = 2^28 - 28 = 268435428, D = 2^27 - 3^17 = 5077565,
   c_u = 2273747284, floor * D // c_u = 599450, fixed point c_u/D
   in (447, 448) non-integral; a synthetic c' flips the compare
   (control). Per-word pinch kills ALL 12 admissible words at
   (22, 35) (min margin 16711986441890037760) and ALL 117 at
   (27, 43) (min margin 231190447133024445267968), counts
   reproduced against L298's census by this file's own enumerator;
   the corollary is RECOMPUTED from its pieces -- subcritical alive
   cells == {(17,27), (22,35), (27,43)}, all pinch-dead, and
   (19, 30) supercritical + funded with price 2^31 - 28 =
   2147483620.
5. BR-M integrality ladder: closed form 2(3^M - 2^M)/(2^(M+1) - 3^M)
   == the realizer formula for (0 1^M)^inf at M = 1..12; lowest
   terms (gcd = 1) at M <= 60; unit denominator exactly at
   M in {1, 2}; x_1 = +2 rides the plus cycle {1, 2} under T and
   x_2 = -10 transports to the minus cycle 10 -> 5 -> 7 -> 10 under
   T_-; x_3 = -38/11 transports to the denominator-11 rational
   4-cycle {38/11, 19/11, 23/11, 29/11} (a denominator-7 impostor
   does not return -- control); the denominator floor
   3^M - 2^(M+1) >= 11 * 3^(M-3) at M = 3..60 (full mode: the
   induction step g_{M+1} = 3 g_M + 2^(M+1) checked to M = 200);
   the sign law core > 0 iff 2^(M+1) > 3^M; the four M = 3 phase
   constants {19, 23, 29, 38}.
6. BR-C criticality census: on tight cells supercritical reads
   9^O > 8^(O+1), true iff O >= 18 (exhaustive O <= 60); (17, 27)
   is the unique subcritical funded tight cell; the non-tight alive
   split SUB/SUPER with exact margins 2978678759 / 1170495537221;
   supercritical entry-price minima 100801134564 /
   171798691812 = 2^37 + 2^35 - 28 / 3671995711460, every price
   > 2^(N-5); the CF corner compare 27 * 41 = 1107 > 1105 = 65 * 17.
7. In vivo: no odd x <= 200001 (quick: 20001) beats the prefix
   price 2^l <= x + 7 on the (101)-phase, and the tight family
   x = 2^l - 7 agrees EXACTLY l letters, l = 5..24.

Runtime: --quick ~0.2 s; full (default) ~0.4 s (the 200001-point
in-vivo scan, the O = 7 brute, the M <= 200 induction).
"""

from __future__ import annotations

import sys
from fractions import Fraction
from itertools import pairwise, product
from math import gcd
from typing import Any

from tools import Checker, evidence_parser

arguments = evidence_parser(
    'Verify L307 (the schedule-cycle bridge): the cylinder floor on '
    'the tight ladder, the subcritical pinch and floor-cell kill, '
    'the extremal-core integrality ladder, and the criticality '
    'census.'
).parse_args()
checker = Checker()


def t_map(x: Any) -> Any:
    """Compute t map."""
    return (3 * x + 1) // 2 if x % 2 else x // 2


def t_minus(x: Any) -> Any:
    """The 3n-1 companion T_- on positive rationals (odd numerator reads the odd branch)."""
    return (3 * x - 1) / 2 if x.numerator % 2 else x / 2


def word_of(x: Any, n_letters: Any) -> Any:
    """First n parity letters of the T-orbit from x (1 = odd)."""
    out = []
    for _ in range(n_letters):
        out.append(x % 2)
        x = t_map(x)
    return tuple(out)


def affine(u: Any) -> Any:
    """(k, c, b): following word u maps x -> (3^k x + c)/2^b exactly; c = Sum over 1-positions i of 3^(ones after i) 2^i."""
    k, c, b = 0, 0, 0
    for letter in u:
        if letter == 1:
            k, c, b = k + 1, 3 * c + (1 << b), b + 1
        else:
            b += 1
    return k, c, b


def lift(u: Any) -> Any:
    """The minimal positive member of the unique residue class mod 2^len(u) realizing word u (extend one letter at a time; the class mod 2^(j+1) is r or r + 2^j, exactly one matches)."""
    r = 1 if u[0] == 1 else 2
    for j in range(1, len(u)):
        if word_of(r, j + 1)[j] != u[j]:
            r += 1 << j
    return r


def core_realizer(m: Any) -> Any:
    """Closed form x_M for the core (0 1^M)^inf."""
    return Fraction(2 * (3**m - 2**m), (1 << (m + 1)) - 3**m)


def realizer_formula(u: Any) -> Any:
    """c_u / (2^b - 3^k): the periodic word's 2-adic realizer."""
    k, c, b = affine(u)
    return Fraction(c, (1 << b) - 3**k)


def wstar(odd_count: Any) -> Any:
    """W*(O) = 0 1 (011)^((O-1)/2), odd O >= 1 (L298's WD1 word)."""
    return [0, 1] + [0, 1, 1] * ((odd_count - 1) // 2)


def funded_cell(odd_count: Any, n_steps: Any) -> Any:
    """FR1(b) cell arithmetic, exact."""
    return 41**odd_count * (1 << n_steps) <= 124**odd_count


# ----------------------------------------------------------------------
# the census enumerator (re-derivation of L298's evidence enumerator;
# self-contained per the evidence custody rule -- no cross-claim
# imports; the counts are checked against L298's committed 12/117)
# ----------------------------------------------------------------------


def run_list(w: Any) -> Any:
    """Maximal 1-runs as (entry offset k, length L), 1-based offsets."""
    runs, i = [], 0
    while i < len(w):
        if w[i] == 1:
            a = i
            while i < len(w) and w[i] == 1:
                i += 1
            runs.append((a + 1, i - a))
        else:
            i += 1
    return runs


def ramp_ok(w: Any) -> Any:
    """The M = 2 ramp constraint set: offset-1 even; maximal 1-runs <= 2; every run entry (k, L) has 3L <= 2k."""
    if w and w[0] == 1:
        return False
    return all(L <= 2 and 2 * k >= 3 * L for k, L in run_list(w))


def word_profile(w: Any) -> Any:
    """(vv, D, pd) of a segment with interior word w: run depths descend along each run; D3 by the backward recursion from 0 at the end coast (L298's WD0)."""
    n_steps = len(w) + 1
    vv = [0] * (n_steps + 1)
    i = 0
    while i < len(w):
        if w[i] == 1:
            a = i
            while i < len(w) and w[i] == 1:
                i += 1
            run_length = i - a
            for j in range(run_length):
                vv[a + 1 + j] = run_length - j
        else:
            i += 1
    depth = [0] * (n_steps + 1)
    for j in range(n_steps - 1, -1, -1):
        depth[j] = max(3 * vv[j], depth[j + 1] - 2)
    pd = [j for j in range(n_steps + 1) if depth[j] == 3 * vv[j]]
    return vv, depth, pd


def full_ok(w: Any) -> Any:
    """Ramp set + the WD0-collapsed committed walls (L298's full-wall predicate): start coast closes, no interior coast, first-pd pin v = floor(2k/3), pd-gaps <= 3, hop quanta >= 0 with telescope Sum Q = 2N."""
    if not ramp_ok(w):
        return False
    n_steps = len(w) + 1
    vv, depth, pd = word_profile(w)
    if depth[0] != 0:
        return False
    if any(depth[j] == 0 for j in range(1, n_steps)):
        return False
    inner = [j for j in pd if 0 < j < n_steps]
    if not inner:
        return False
    if vv[inner[0]] != (2 * inner[0]) // 3:
        return False
    if any(b - a > 3 for a, b in pairwise(pd)):
        return False
    quanta = [2 * (b - a) - 3 * (vv[b] - vv[a]) for a, b in pairwise(pd)]
    return min(quanta) >= 0 and sum(quanta) == 2 * n_steps


def max_odds(cap: Any) -> Any:
    """Capacity of cap consecutive offsets under the runs <= 2 grammar (pattern (110)^*)."""
    return 2 * (cap // 3) + min(cap % 3, 2)


def structured_words(odd_count: Any, n_steps: Any, pred: Any) -> Any:
    """Backtracking over run placements (lengths 1 or 2, separated by an even, entry cone 3L <= 2k), capacity pruned."""
    m = n_steps - 1
    out = []

    def place(pos: Any, left: Any, acc: Any) -> None:
        if left == 0:
            w = [0] * m
            for k, run_length in acc:
                for j in range(run_length):
                    w[k - 1 + j] = 1
            if pred(w):
                out.append(tuple(w))
            return
        if pos > m or left > max_odds(m - pos + 1):
            return
        place(pos + 1, left, acc)
        if pos >= 2:
            for run_length in (1, 2):
                if (
                    run_length <= left
                    and pos + run_length - 1 <= m
                    and 3 * run_length <= 2 * pos
                ):
                    place(
                        pos + run_length + 1,
                        left - run_length,
                        [*acc, (pos, run_length)],
                    )

    place(1, odd_count, [])
    return out


def pinch(odd_count: Any, n_steps: Any, w: Any) -> Any:
    """(dead?, floor, c_u, D) for interior word w at a subcritical cell: a funded integral realizer needs floor <= c_u / D with D = 2^N - 3^O > 0; the integer compare floor * D > c_u kills."""
    u = (0, *list(w), 0)
    r = lift(u)
    k, c, b = affine(u[:-1])
    d = (1 << n_steps) - 3**odd_count
    if not (k == odd_count and b == n_steps and d > 0):
        raise AssertionError('check failed: k == odd_count and b == n_steps and d > 0')
    return r * d > c, r, c, d


# ----------------------------------------------------------------------
# 1. lift soundness
# ----------------------------------------------------------------------


def lift_block() -> None:
    """Compute lift block."""
    checker.check(
        'lift soundness: 12-letter words constant on classes mod '
        '2^12 (x in 1..4096 vs x + 4096), and lift(u) is the exact '
        'minimal positive realizer for ALL 512 words of length 9',
        all(word_of(x, 12) == word_of(x + 4096, 12) for x in range(1, 4097))
        and all(
            word_of(lift(u), 9) == u and 1 <= lift(u) <= 512
            for u in product((0, 1), repeat=9)
        ),
    )
    u = (0, 0, 1, 0, 1, 1, 0, 1, 1)
    checker.check(
        'lift control: perturbing the representative by 2^5 breaks letter 5',
        word_of(lift(u) + 32, 9) != u,
    )


# ----------------------------------------------------------------------
# 2. affine exactness
# ----------------------------------------------------------------------


def affine_block() -> None:
    """Compute affine block."""
    ok = True
    for odd_count in (3, 5, 17):
        u = (0, *wstar(odd_count))
        k, c, b = affine(u)
        r = lift((*u, 0))
        x = r
        for _ in range(b):
            x = t_map(x)
        ok &= (3**k * r + c) % (1 << b) == 0 and (3**k * r + c) // (1 << b) == x
    checker.check('affine composite == direct orbit on 0||W*(O), O = 3, 5, 17', ok)
    k, c, b = affine((0, 0, 1, 0, 1, 1))
    x = 100
    for _ in range(6):
        x = t_map(x)
    checker.check(
        'worked O = 3 instance: u = 001011 has (k, c, b) = (3, 116, 6)'
        ' and A(100) = 44 == the direct orbit',
        (k, c, b) == (3, 116, 6) and (27 * 100 + 116) // 64 == 44 and x == 44,
    )
    checker.check(
        'affine control: c = 117 fails the O = 3 composite',
        (27 * 100 + 117) % 64 != 0 or (27 * 100 + 117) // 64 != 44,
    )


# ----------------------------------------------------------------------
# 3. BR0: the cylinder floor on the tight ladder
# ----------------------------------------------------------------------


def br0_block() -> None:
    """Compute br0 block."""
    ok = True
    for odd_count in range(3, 30, 2):
        n_steps = (3 * odd_count + 3) // 2
        u = (0, *wstar(odd_count), 0)
        r = lift(u)
        ok &= (
            len(u) == n_steps + 1
            and r == (1 << (n_steps + 1)) - 28
            and word_of(r, n_steps + 1) == u
        )
    checker.check(
        'BR0 cylinder class: lift(0||W*(O)||0) = 2^(N+1) - 28 and '
        'the representative walks the word, at every odd O in 3..29',
        ok,
    )
    scans = [(3, 7, 100), (5, 10, 996)]
    if not arguments.quick:
        scans.append((7, 13, 8164))
    ok = True
    for odd_count, n_letters, want in scans:
        u = (0, *wstar(odd_count), 0)
        hits = [x for x in range(1, (1 << n_letters) + 1) if word_of(x, n_letters) == u]
        ok &= hits == [want]
    checker.check(
        'BR0 brute uniqueness: exactly one realizer of u(O) below '
        '2^(N+1) -- x = 100 (O = 3), x = 996 (O = 5)'
        + (', x = 8164 (O = 7)' if not arguments.quick else ''),
        ok,
    )
    xs = [Fraction(28)]
    for _ in range(5):
        xs.append(t_minus(xs[-1]))
    checker.check(
        'BR0 anchor orbit: 28 -> 14 -> 7 -> 10 -> 5 -> 7 under T_- '
        '(the class contracts to -28, two halvings above the minus '
        'cycle)',
        xs == [28, 14, 7, 10, 5, 7],
    )
    orbit100 = [100]
    for _ in range(6):
        orbit100.append(t_map(orbit100[-1]))
    checker.check(
        'BR0 worked O = 3 instance: 100 -> 50 -> 25 -> 38 -> 19 -> '
        '29 -> 44 and 25 == -7 mod 32',
        orbit100 == [100, 50, 25, 38, 19, 29, 44] and (25 + 7) % 32 == 0,
    )
    r17 = (1 << 28) - 28
    u17 = (0, *wstar(17), 0)
    checker.check(
        'BR0 control: r(17) - 2^5 breaks the word at letter 5',
        word_of(r17 - 32, 28) != u17,
    )


# ----------------------------------------------------------------------
# 4. BR-P/BR-K: the pinch, the kill, the recomputed corollary
# ----------------------------------------------------------------------

NONTIGHT_ALIVE = [(22, 35), (24, 38), (26, 41), (27, 43), (28, 44)]


def kill_block() -> None:
    """Compute kill block."""
    dead, r, c, d = pinch(17, 27, wstar(17))
    checker.check(
        'BR-K THE KILL at (17, 27): floor = 2^28 - 28 = 268435428, '
        'D = 2^27 - 3^17 = 5077565, c_u = 2273747284, and '
        'floor * D > c_u -- no funded integral realizer',
        dead and r == 268435428 == (1 << 28) - 28 and d == 5077565 and c == 2273747284,
    )
    checker.check(
        'BR-K kill quotient pinned: floor * D // c_u = 599450; '
        'fixed point c_u/D non-integral, in (447, 448)',
        r * d // c == 599450 and c % d != 0 and 447 * d < c < 448 * d,
    )
    checker.check(
        "BR-K control: c' = c_u + floor * D defeats the pinch compare",
        not (r * d > c + r * d),
    )
    margins = {}
    for (odd_count, n_steps), want in (((22, 35), 12), ((27, 43), 117)):
        words = structured_words(odd_count, n_steps, full_ok)
        verdicts = [pinch(odd_count, n_steps, w) for w in words]
        margins[(odd_count, n_steps)] = min(rr * dd - cc for _, rr, cc, dd in verdicts)
        checker.check(
            f'BR-K per-word pinch at ({odd_count}, {n_steps}): census '
            f"count == {want} (own enumerator vs L298's committed "
            'count) and EVERY admissible word is pinch-dead',
            len(words) == want and all(v[0] for v in verdicts),
        )
    checker.check(
        'BR-K min integer margins pinned: 16711986441890037760 at '
        '(22, 35) and 231190447133024445267968 at (27, 43)',
        margins[(22, 35)] == 16711986441890037760
        and margins[(27, 43)] == 231190447133024445267968,
    )
    tight = [(o, (3 * o + 3) // 2) for o in range(3, 30, 2)]
    sub_alive = [(o, n) for o, n in [(17, 27), *NONTIGHT_ALIVE] if 3**o < (1 << n)]
    checker.check(
        'BR-K corollary recomputed from its pieces: subcritical '
        'alive cells == {(17,27), (22,35), (27,43)}, all pinch-dead; '
        '(19, 30) is supercritical + funded -- the surviving floor, '
        'entry price 2^31 - 28 = 2147483620',
        sub_alive == [(17, 27), (22, 35), (27, 43)]
        and pinch(17, 27, wstar(17))[0]
        and all(3**o < (1 << n) and funded_cell(o, n) for o, n in tight if o == 17)
        and 3**19 > (1 << 30)
        and funded_cell(19, 30)
        and (1 << 31) - 28 == 2147483620,
    )


# ----------------------------------------------------------------------
# 5. BR-M: the extremal-core integrality ladder
# ----------------------------------------------------------------------


def ladder_block() -> None:
    """Compute ladder block."""
    checker.check(
        'BR-M closed form == realizer formula for (0 1^M)^inf, M = 1..12',
        all(
            core_realizer(m) == realizer_formula(tuple([0] + [1] * m))
            for m in range(1, 13)
        ),
    )
    checker.check(
        'BR-M lowest terms: gcd(2(3^M - 2^M), |2^(M+1) - 3^M|) = 1 '
        'for M = 1..60; unit denominator exactly at M in {1, 2}',
        all(
            gcd(2 * (3**m - 2**m), abs((1 << (m + 1)) - 3**m)) == 1
            for m in range(1, 61)
        )
        and [m for m in range(1, 61) if abs((1 << (m + 1)) - 3**m) == 1] == [1, 2],
    )
    checker.check(
        'BR-M rungs: x_1 = +2 (plus cycle), x_2 = -10 (minus cycle), '
        'x_3 = -38/11 (strictly rational)',
        core_realizer(1) == 2
        and core_realizer(2) == -10
        and core_realizer(3) == Fraction(-38, 11),
    )
    checker.check(
        'BR-M plus cycle {1, 2}: T(2) = 1, T(1) = 2', t_map(2) == 1 and t_map(1) == 2
    )
    xs = [Fraction(10)]
    for _ in range(3):
        xs.append(t_minus(xs[-1]))
    checker.check(
        'BR-M minus cycle under T_-: 10 -> 5 -> 7 -> 10', xs == [10, 5, 7, 10]
    )
    ys = [Fraction(38, 11)]
    for _ in range(4):
        ys.append(t_minus(ys[-1]))
    checker.check(
        'BR-M M = 3 rational cycle: {38/11, 19/11, 23/11, 29/11} '
        'returns in 4 under T_-',
        ys
        == [
            Fraction(38, 11),
            Fraction(19, 11),
            Fraction(23, 11),
            Fraction(29, 11),
            Fraction(38, 11),
        ],
    )
    zs = [Fraction(38, 7)]
    for _ in range(4):
        zs.append(t_minus(zs[-1]))
    checker.check(
        'BR-M control: the denominator-7 impostor does NOT return in 4', zs[4] != zs[0]
    )
    m_cap = 60 if arguments.quick else 200
    checker.check(
        f'BR-M denominator floor: 3^M - 2^(M+1) >= 11 * 3^(M-3) for '
        f'M = 3..{m_cap}, with the induction step '
        'g_(M+1) = 3 g_M + 2^(M+1) exact',
        all(3**m - (1 << (m + 1)) >= 11 * 3 ** (m - 3) for m in range(3, m_cap + 1))
        and all(
            (3 ** (m + 1) - (1 << (m + 2)))
            == 3 * (3**m - (1 << (m + 1))) + (1 << (m + 1))
            for m in range(3, m_cap + 1)
        ),
    )
    checker.check(
        'BR-M sign law on the ladder: core > 0 iff 2^(M+1) > 3^M, M = 1..40',
        all(((1 << (m + 1)) > 3**m) == (core_realizer(m) > 0) for m in range(1, 41)),
    )
    rotations = {(1, 1, 1, 0): 19, (1, 1, 0, 1): 23, (1, 0, 1, 1): 29, (0, 1, 1, 1): 38}
    checker.check(
        'BR-M M = 3 phase constants: c in {19, 23, 29, 38} over the '
        'four (1110)-rotations (prefix price 2^l <= 11x + c; '
        'phase-uniform 2^l <= 11x + 38)',
        all(affine(u)[1] == c for u, c in rotations.items()),
    )


# ----------------------------------------------------------------------
# 6. BR-C: the criticality census and the CF corner
# ----------------------------------------------------------------------


def census_block() -> None:
    """Compute census block."""
    checker.check(
        'BR-C tight criticality: 9^O > 8^(O+1) iff O >= 18 '
        '(exhaustive O = 1..60); on odd O the crossing is O >= 19',
        all((9**o > 8 ** (o + 1)) == (o >= 18) for o in range(1, 61)),
    )
    tight = [(o, (3 * o + 3) // 2) for o in range(3, 30, 2)]
    checker.check(
        'BR-C the floor cell (17, 27) is the unique subcritical '
        'funded tight cell (odd O <= 29 exhaustive; O >= 31 '
        'supercritical by the monotone compare)',
        [(o, n) for o, n in tight if 3**o < (1 << n) and funded_cell(o, n)]
        == [(17, 27)],
    )
    sub = [(o, n) for o, n in NONTIGHT_ALIVE if 3**o < (1 << n)]
    checker.check(
        'BR-C non-tight alive split: subcritical exactly '
        '{(22, 35), (27, 43)}; margins 2^35 - 3^22 = 2978678759 and '
        '2^43 - 3^27 = 1170495537221 (floor-cell margin 5077565)',
        sub == [(22, 35), (27, 43)]
        and (1 << 35) - 3**22 == 2978678759
        and (1 << 43) - 3**27 == 1170495537221
        and (1 << 27) - 3**17 == 5077565,
    )
    rows = []
    for odd_count, n_steps in ((24, 38), (26, 41), (28, 44)):
        words = structured_words(odd_count, n_steps, full_ok)
        floors = [lift((0, *list(w), 0)) for w in words]
        rows.append((odd_count, n_steps, len(words), min(floors)))
    checker.check(
        "BR-C supercritical entry prices: counts 13/14/15 (L298's "
        'census) with minima 100801134564 (24, 38), '
        '171798691812 = 2^37 + 2^35 - 28 (26, 41), 3671995711460 '
        '(28, 44); every price > 2^(N-5)',
        [(o, n, cnt) for o, n, cnt, _ in rows]
        == [(24, 38, 13), (26, 41, 14), (28, 44, 15)]
        and [fl for _, _, _, fl in rows] == [100801134564, 171798691812, 3671995711460]
        and (1 << 37) + (1 << 35) - 28 == 171798691812
        and all(fl > (1 << (n - 5)) for _, n, _, fl in rows),
    )
    print(
        '[data] surviving corridor within the fence: tight odd '
        'O >= 19 (price 2^(N+1) - 28) plus (24,38), (26,41), '
        '(28,44) at the minima above'
    )
    checker.check(
        'BR-C CF corner: 27/17 > 65/41 by the integer compare '
        '27 * 41 = 1107 > 1105 = 65 * 17',
        27 * 41 == 1107 and 65 * 17 == 1105 and 1107 > 1105,
    )


# ----------------------------------------------------------------------
# 7. in vivo: the prefix price is real on integer points
# ----------------------------------------------------------------------


def vivo_block() -> None:
    """Compute vivo block."""
    cap = 20001 if arguments.quick else 200001
    target = (1, 0, 1)
    violator = None
    for x in range(1, cap + 1, 2):
        w = word_of(x, 20)
        agree = 0
        while agree < 20 and w[agree] == target[agree % 3]:
            agree += 1
        if agree and (1 << agree) > x + 7:
            violator = x
            break
    checker.check(
        f'in vivo: no odd x <= {cap} beats the prefix price '
        '2^l <= x + 7 on the (101)-phase',
        violator is None,
    )
    ok = True
    for n_letters in range(5, 25):
        x = (1 << n_letters) - 7
        w = word_of(x, n_letters + 1)
        agree = 0
        while agree < n_letters + 1 and w[agree] == target[agree % 3]:
            agree += 1
        ok &= agree == n_letters
    checker.check(
        'in vivo tight family: x = 2^l - 7 agrees EXACTLY l letters '
        'on the (101)-phase, l = 5..24',
        ok,
    )


lift_block()
affine_block()
br0_block()
kill_block()
ladder_block()
census_block()
vivo_block()
sys.exit(checker.finish())
