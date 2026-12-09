#!/usr/bin/env python3
"""Evidence for L322 (the re-entry toll and the second germ).

What this checks (exact integer/rational arithmetic in every verdict
path; q = 3, T(x) = (3x+1)/2 for odd x, x/2 for even x):

1. TL0 closed form: the tight map word u(O) = 0 || W*(O) has affine
   constant c_u = 28 * 3^O - 10 * 2^N at every odd O in 3..29,
   reproducing c_u(17, 27) = 2273747284; the anchor image is exact
   (-28's N-step image under u(O) is -10 at every odd O); a
   perturbed constant fails (control).
2. TL1 periodic-schedule kill data: the realized corridor is 48 map
   words (6 tight at odd O = 19..29 + 13/14/15 census words at
   (24, 38)/(26, 41)/(28, 44), counts against L298's census by this
   file's own enumerator); every cell supercritical, every core
   NEGATIVE and NON-INTEGRAL (reduced denominator 88519643 =
   3^19 - 2^30 at (19, 30); six distinct reduced denominators at
   (28, 44), min 20403885755 = (3^28 - 2^44)/259); composite
   spot-checks (tight x tight, tight x census, triple) supercritical
   with negative cores; POSITIVE control: the killed (17, 27) word's
   core lies in (447, 448).
3. TL2 consecutive re-entry toll: the m = 1 rung equals L307's BR0
   price 2^(N+1) - 28 at every tight O in 19..29; O = 3 brute --
   the unique member below 2^13 reading (u(3))^2 || 0 is 2660, the
   congruence prediction, clearing the floor ceil((2^13 - 116)/37)
   = 219; the (19, 30) toll ladder m = 1..4 with exact rungs
   r_1 = 2^31 - 28 = 2147483620, r_2 = 1352969444040638436,
   r_3 = 2288172341768721888184369124,
   r_4 = 2609089237756255878737628047870001124, each satisfying the
   floor identity b r_m + a == k 2^(mN+1), k >= 1, with
   a = 21805902836, b = 88519643, gcd(a, b) = 1; pointwise
   no-self-funding b A^m(r_m) < 2^((m+1)N+1) - a at m = 1..3;
   direct double entry -- r_2's 61 letters equal (0||W*(19))^2 || 0
   letter for letter and both entry points sit in -28 mod 2^31; the
   perturbed class -27 mod 2^31 fails (control).
4. TL3 price-vs-growth: per-segment gain below ONE bit at every
   realized tight cell (3^O < 2^(N+1)); floor-cell brackets
   3^152 < 2^241 (< 1/8 bit) and 3^171 > 2^271 (> 1/9 bit); the
   growth bracket 0 < c_u <= 28 * 3^O per cell, in vivo at (19, 30)
   on the minimal member; relative excess < 2^-25 at the floor
   (28 * 2^25 < 2^31 - 28); the deficit ledger 30 * 8 = 240.
5. SG second germ: shift exclusion min(v_2(x+1), v_2(x+7)) <= 1
   exhaustive to 10^5 (quick 2 * 10^4) + the mod-64 interlock table;
   tight entries read v_2(x_2 + 7) = N - 1 exactly on the minimal
   member (>= N - 1 generic) with v_2(x_2 + 1) = 1 EXACTLY and
   v = 0 at offsets 0, 1; lift == core residue mod 2^(N+1) for all
   48 realized words (congruence machinery == enumerator).
6. S5 data legs (HORIZON CAP 700, stated loud on every leg -- the
   uncapped max's finiteness is NOT claimed): the recursion identity
   D3_7(x) = max(3 v_2(x+7), D3_7(Tx) - 2) on odd samples +
   corridor-class members, with a wrong-shift control; anchor-family
   climb-window pins v_2(x_j + 7) = 1 at every climb point (grid to
   members ~ 2^241); the window response formula D3_7(x_0) =
   max(3, D3_7(x_K) - 2K) on the grid; the JUMP_X1 identity
   D3_7(x_0) = max(0, D3_7(x_K) - 2K); the JUMP_X identity
   D3_7(x_0) = max(0, 3 v_2(z+7) - 2(K-1), D3_7(x_K) - 2K) with the
   odd pre-image's +7 read UNPINNED -- its observed spectrum printed
   as data ({2} on this grid).

Runtime: --quick ~0.15 s (reduced S5 grids, 2 * 10^4 exclusion
scan); full (default) ~0.2 s (the complete 30-member anchor grid to
t = 241, the 27- and 18-member jump grids, the 10^5 exclusion scan).
"""

from __future__ import annotations

import itertools
import sys
from fractions import Fraction
from math import gcd
from typing import Any

from tools import Checker, evidence_parser

arguments = evidence_parser(
    'Verify L322 (the re-entry toll and the second germ): the tight '
    'constant closed form, the periodic-schedule kill data, the '
    'consecutive re-entry toll ladder, the price-vs-growth brackets, '
    'the second-germ blindness reads, and the horizon-capped D3_7 '
    'data legs.'
).parse_args()
checker = Checker()

HORIZON = 700  # D3_7 cap, stated loud: every D3_7 value below is a
# max over k <= 700 only -- a FENCE, not a finiteness claim


def t_map(x: Any) -> Any:
    """Compute t map."""
    return (3 * x + 1) // 2 if x % 2 else x // 2


def orbit(x: Any, n_steps: Any) -> Any:
    """[x, T(x), ..., T^n(x)] -- n_steps + 1 points."""
    out = [x]
    for _ in range(n_steps):
        out.append(t_map(out[-1]))
    return out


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
    """The minimal positive member of the unique residue class mod 2^len(u) realizing word u."""
    r = 1 if u[0] == 1 else 2
    for j in range(1, len(u)):
        if word_of(r, j + 1)[j] != u[j]:
            r += 1 << j
    return r


def wstar(odd_count: Any) -> Any:
    """W*(O) = 0 1 (011)^((O-1)/2), odd O >= 1 (L298's WD1 word)."""
    return [0, 1] + [0, 1, 1] * ((odd_count - 1) // 2)


def v2(n: Any) -> Any:
    """2-adic valuation of n != 0."""
    v = 0
    while n % 2 == 0:
        n //= 2
        v += 1
    return v


def v_shift(x: Any, s: Any) -> Any:
    """V_2(x + s): the shift-s germ read (s = 1 committed, s = 7 the second germ)."""
    return v2(x + s)


def d37_capped(x: Any, horizon: Any, shift: Any = 7) -> Any:
    """Max over 0 <= k <= horizon of (3 v_2(T^k(x) + shift) - 2k), exact.

    HORIZON-CAPPED: uncapped finiteness is NOT claimed.
    """
    best = 3 * v_shift(x, shift)
    cur = x
    for k in range(1, horizon + 1):
        cur = t_map(cur)
        val = 3 * v_shift(cur, shift) - 2 * k
        if val > best:
            best = val
    return best


def core_of(u: Any) -> Any:
    """The periodic word's core: the 2-adic realizer of u^inf, c_u / (2^|u| - 3^ones(u)), as an exact Fraction."""
    k, c, b = affine(u)
    return Fraction(c, (1 << b) - 3**k)


def residue_of_rational(fr: Any, depth: Any) -> Any:
    """The unique r mod 2^depth with r == fr 2-adically (odd denominator): r = num * den^(-1) mod 2^depth."""
    num, den = fr.numerator, fr.denominator
    if not (den % 2 == 1):
        raise AssertionError('check failed: den % 2 == 1')
    mod = 1 << depth
    return (num * pow(den, -1, mod)) % mod


def jump_x_member(t: Any, big_k: Any, w_start: Any) -> Any:
    """The JUMP_X family member: the smallest odd w~ >= w_start with z = (2^(t+1) w~ - 1)/3 an odd integer; returns (x_0, x_K, w~) = (2^(K-1) z, 2^t w~, w~) -- K - 1 halvings to the odd pre-image z, one odd step to the deep-even landing point (re-derivation of the jump-family constructor; T(z) = (3z + 1)/2 = 2^t w~)."""
    for cand in range(w_start, w_start + 12):
        if cand % 2 == 0:
            continue
        num = (1 << (t + 1)) * cand - 1
        if num % 3 == 0 and (num // 3) % 2 == 1:
            z = num // 3
            return (1 << (big_k - 1)) * z, (1 << t) * cand, cand
    raise RuntimeError('no odd w~ in range')


# ----------------------------------------------------------------------
# the census enumerator (re-derivation of L298's evidence enumerator;
# self-contained per the evidence custody rule -- no cross-claim
# imports; the counts are checked against L298's committed 13/14/15)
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
    if any(b - a > 3 for a, b in itertools.pairwise(pd)):
        return False
    quanta = [2 * (b - a) - 3 * (vv[b] - vv[a]) for a, b in itertools.pairwise(pd)]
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


def tight_cells() -> Any:
    """Realized tight cells within the census fence: odd O = 19..29, N = (3O + 3)/2 (L307's BR-C/BR-K supercritical survivors)."""
    return [(o, (3 * o + 3) // 2) for o in range(19, 30, 2)]


CENSUS_REALIZED = [(24, 38), (26, 41), (28, 44)]


def map_word_tight(odd_count: Any) -> Any:
    """The N-step tight map word u(O) = 0 || W*(O)."""
    return [0, *wstar(odd_count)]


def realized_words() -> Any:
    """(cell, map word) for every realized corridor word: 6 tight + the census words at the three supercritical non-tight cells."""
    out = [((o, n), map_word_tight(o)) for o, n in tight_cells()]
    for o, n in CENSUS_REALIZED:
        for w in structured_words(o, n, full_ok):
            out.append(((o, n), [0, *list(w)]))
    return out


# ----------------------------------------------------------------------
# 1. TL0: the closed form for the tight constant
# ----------------------------------------------------------------------


def tl0_block() -> None:
    """Compute tl0 block."""
    ok = True
    for odd_count in range(3, 30, 2):
        n_steps = (3 * odd_count + 3) // 2
        k, c, b = affine(map_word_tight(odd_count))
        ok &= (
            k == odd_count
            and b == n_steps
            and c == 28 * 3**odd_count - 10 * (1 << n_steps)
        )
    checker.check(
        'TL0 closed form: c_u = 28 * 3^O - 10 * 2^N == the affine '
        'constant of u(O) = 0||W*(O), every odd O in 3..29',
        ok,
    )
    ok = all(
        (-28 * 3**o + affine(map_word_tight(o))[1]) % (1 << ((3 * o + 3) // 2)) == 0
        and (-28 * 3**o + affine(map_word_tight(o))[1]) // (1 << ((3 * o + 3) // 2))
        == -10
        for o in range(3, 30, 2)
    )
    checker.check(
        "TL0 anchor image: -28's N-step image under u(O) is exactly "
        '-10 at every odd O in 3..29, and c_u(17) = 2273747284 '
        "(L307's BR-K constant reproduced)",
        ok and affine(map_word_tight(17))[1] == 2273747284,
    )
    checker.check(
        'TL0 control: the perturbed constant 29 * 3^O - 10 * 2^N fails at O = 3',
        affine(map_word_tight(3))[1] != 29 * 3**3 - 10 * (1 << 6),
    )


# ----------------------------------------------------------------------
# 2. TL1: the periodic-schedule kill data
# ----------------------------------------------------------------------


def tl1_block() -> None:
    """Compute tl1 block."""
    words = realized_words()
    counts = {}
    for cell, _ in words:
        counts[cell] = counts.get(cell, 0) + 1
    checker.check(
        'TL1 realized-word census: 6 tight (odd O = 19..29) + '
        '13/14/15 census words at (24,38)/(26,41)/(28,44) = 48 words '
        "(own enumerator vs L298's committed counts)",
        len(words) == 48
        and [counts[c] for c in CENSUS_REALIZED] == [13, 14, 15]
        and all(counts[c] == 1 for c in tight_cells()),
    )
    denoms = {}
    ok_super = ok_sign = ok_nonint = True
    for (o, n), u in words:
        ok_super &= 3**o > (1 << n)
        core = core_of(u)
        ok_sign &= core < 0
        ok_nonint &= core.denominator > 1
        denoms.setdefault((o, n), set()).add(core.denominator)
    checker.check(
        'TL1 every realized cell supercritical: 3^O > 2^N by exact '
        "compare at all 48 words' cells",
        ok_super,
    )
    checker.check(
        "TL1 every realized word's core NEGATIVE and NON-INTEGRAL "
        '(reduced denominator > 1) -- no positive integral orbit '
        'eventually reads any single realized word forever',
        ok_sign and ok_nonint,
    )
    checker.check(
        'TL1 denominators pinned: the (19, 30) core is -a/b with '
        'b = 88519643 = 3^19 - 2^30 (already reduced); (28, 44) '
        'carries six distinct reduced denominators, min '
        '20403885755 = (3^28 - 2^44)/259',
        denoms[(19, 30)] == {88519643}
        and 88519643 == 3**19 - (1 << 30)
        and len(denoms[(28, 44)]) == 6
        and min(denoms[(28, 44)]) == 20403885755
        and 20403885755 * 259 == 3**28 - (1 << 44),
    )
    u19, u21 = map_word_tight(19), map_word_tight(21)
    u24 = [0, *list(structured_words(24, 38, full_ok)[0])]
    comps = [u19 + u21, u19 + u24, u21 + u24 + u19]
    checker.check(
        'TL1 composite schedules (tight x tight, tight x census, '
        'triple): supercritical totals 3^(O_U) > 2^(N_U), negative '
        'cores',
        all(core_of(u) < 0 and 3 ** sum(u) > (1 << len(u)) for u in comps),
    )
    core17 = core_of(map_word_tight(17))
    checker.check(
        'TL1 positive control: the killed subcritical (17, 27) '
        "word's core is POSITIVE, in (447, 448) -- the sign really "
        'is criticality',
        447 < core17 < 448,
    )


# ----------------------------------------------------------------------
# 3. TL2: the consecutive re-entry toll
# ----------------------------------------------------------------------

R_LADDER = [
    2147483620,
    1352969444040638436,
    2288172341768721888184369124,
    2609089237756255878737628047870001124,
]


def toll_data(odd_count: Any) -> Any:
    """(a, b): the tight cell's core -a/b in lowest terms (b odd); supercritical scope, core < 0."""
    core = core_of(map_word_tight(odd_count))
    if not (core < 0):
        raise AssertionError('check failed: core < 0')
    return -core.numerator, core.denominator


def tl2_block() -> None:
    """Compute tl2 block."""
    ok = True
    for o, n in tight_cells():
        a, b = toll_data(o)
        ok &= residue_of_rational(Fraction(-a, b), n + 2) == (1 << (n + 1)) - 28
    checker.check(
        'TL2 m = 1 rung == BR0 price: residue(-a/b) mod 2^(N+1) is '
        '2^(N+1) - 28 at every tight O in 19..29',
        ok,
    )
    u3 = map_word_tight(3)
    core3 = core_of(u3)
    target = tuple(u3 + u3 + [0])
    r2_pred = residue_of_rational(core3, 13)
    hits = [x for x in range(1, 1 << 13) if word_of(x, 13) == target]
    a3, b3 = core3.numerator, core3.denominator  # core POSITIVE here
    floor3 = -(-((1 << 13) - a3) // b3)
    checker.check(
        'TL2 O = 3 brute (cell-agnostic machinery): the unique member '
        'below 2^13 reading (u(3))^2 || 0 is 2660 == the congruence '
        'prediction, clearing the floor ceil((2^13 - 116)/37) = 219',
        hits == [r2_pred]
        and (a3, b3) == (116, 37)
        and r2_pred == 2660
        and floor3 == 219
        and r2_pred >= floor3,
    )
    o, n = 19, 30
    a, b = toll_data(o)
    checker.check(
        'TL2 (19, 30) core data: a = 21805902836, b = 88519643, gcd(a, b) = 1',
        (a, b) == (21805902836, 88519643) and gcd(a, b) == 1,
    )
    ok = True
    rungs = []
    for m in range(1, 5):
        depth = m * n + 1
        rm = residue_of_rational(Fraction(-a, b), depth)
        quot, rem = divmod(b * rm + a, 1 << depth)
        ok &= rem == 0 and quot >= 1 and b * rm >= (1 << depth) - a
        rungs.append(rm)
    checker.check(
        'TL2 (19, 30) toll ladder m = 1..4: the floor identity '
        'b r_m + a == k 2^(mN+1), k >= 1, at every rung, with the '
        'rungs pinned exactly (r_1 = 2^31 - 28 = 2147483620, r_2 = '
        '1352969444040638436, r_3 ~ 2^91, r_4 ~ 2^121)',
        ok and rungs == R_LADDER and rungs[0] == (1 << 31) - 28,
    )
    print(
        '    (19,30) toll rungs: '
        + ', '.join(f'm = {m}: ~2^{r.bit_length() - 1}' for m, r in enumerate(rungs, 1))
    )
    ok = True
    for m in range(1, 4):
        rm = rungs[m - 1]
        end = orbit(rm, m * n)[m * n]
        ok &= b * end < (1 << ((m + 1) * n + 1)) - a
    checker.check(
        'TL2 no self-funding at the rungs: b A^m(r_m) < '
        "2^((m+1)N+1) - a for m = 1..3 at (19, 30) -- the m-block's "
        "end value sits below the (m+1)-block's entry floor, exact "
        'integers',
        ok,
    )
    r2 = rungs[1]
    u19 = map_word_tight(19)
    target2 = tuple(u19 + u19 + [0])
    x_mid = orbit(r2, n)[n]
    checker.check(
        "TL2 direct double entry at (19, 30): r_2's 61 letters == "
        '(0||W*(19))^2 || 0 letter for letter AND both entry points '
        '== -28 mod 2^31',
        word_of(r2, 2 * n + 1) == target2
        and (r2 + 28) % (1 << (n + 1)) == 0
        and (x_mid + 28) % (1 << (n + 1)) == 0,
    )
    checker.check(
        'TL2 control: r_2 + 1 (the class -27 mod 2^31) fails the letter string',
        word_of(r2 + 1, 2 * n + 1) != target2,
    )


# ----------------------------------------------------------------------
# 4. TL3: price-vs-growth brackets
# ----------------------------------------------------------------------


def tl3_block() -> None:
    """Compute tl3 block."""
    checker.check(
        'TL3 per-segment gain < 1 bit at every realized tight cell: '
        '3^O < 2^(N+1), odd O = 19..29 exact',
        all(3**o < (1 << (n + 1)) for o, n in tight_cells()),
    )
    checker.check(
        'TL3 floor-cell gain brackets: 3^152 < 2^241 (gain < 1/8 '
        'bit) and 3^171 > 2^271 (gain > 1/9 bit)',
        3**152 < (1 << 241) and 3**171 > (1 << 271),
    )
    ok = all(0 < 28 * 3**o - 10 * (1 << n) <= 28 * 3**o for o, n in tight_cells())
    o, n = 19, 30
    x0 = (1 << (n + 1)) - 28
    x_n = orbit(x0, n)[n]
    checker.check(
        'TL3 growth bracket: 0 < c_u <= 28 * 3^O at every tight '
        'cell; in vivo at (19, 30): 2^30 x_30 - 3^19 x_0 == c_u on '
        'the minimal member',
        ok and (1 << n) * x_n - 3**o * x0 == 28 * 3**o - 10 * (1 << n),
    )
    checker.check(
        'TL3 relative excess < 2^-25 at the floor: 28 * 2^25 < '
        '2^31 - 28 (so c_u / (3^O x_0) < 28/x_0 < 2^-25); the '
        'deficit ledger 30 * 8 = 240 (one re-entry deepens the toll '
        'by 30 bits, pays back < 1/8 bit)',
        28 * (1 << 25) < (1 << 31) - 28 and 30 * 8 == 240,
    )


# ----------------------------------------------------------------------
# 5. SG: the second germ (instrument blindness)
# ----------------------------------------------------------------------


def sg_block() -> None:
    """Compute sg block."""
    cap = 20001 if arguments.quick else 100001
    checker.check(
        f'SG shift exclusion: min(v_2(x+1), v_2(x+7)) <= 1, '
        f'exhaustive x <= {cap} (algebra: (x+7) - (x+1) = 6, '
        'v_2(6) = 1)',
        all(min(v_shift(x, 1), v_shift(x, 7)) <= 1 for x in range(1, cap + 1)),
    )
    deep7 = [x for x in range(64) if (x + 7) % 32 == 0]
    deep1 = [x for x in range(64) if (x + 1) % 32 == 0]
    checker.check(
        'SG interlock at depth 5 (mod 64): deep-(-7) residues read '
        'v_2(x+1) = 1 and deep-(-1) residues read v_2(x+7) = 1',
        all(v2(x + 1) == 1 for x in deep7) and all(v2(x + 7) == 1 for x in deep1),
    )
    ok = True
    for _o, n in tight_cells():
        x0 = (1 << (n + 1)) - 28
        x2 = x0 // 4
        ok &= x0 % 4 == 0 and x2 % 2 == 1
        ok &= v_shift(x2, 7) == n - 1 and v_shift(x2, 1) == 1
        ok &= v_shift(x0, 1) == 0 and v_shift(x0 // 2, 1) == 0
        xg2 = (x0 + 5 * (1 << (n + 1))) // 4
        ok &= v_shift(xg2, 7) >= n - 1 and v_shift(xg2, 1) == 1
    checker.check(
        'SG tight entries: v_2(x_2 + 7) = N - 1 >= 29 exact on the '
        'minimal member (>= N - 1 generic), v_2(x_2 + 1) = 1 '
        'EXACTLY, v = 0 at offsets 0 and 1 -- germ(-1) reads the '
        'shallowest possible odd arrival',
        ok,
    )
    ok = True
    for (_o, n), u in realized_words():
        ok &= lift((*u, 0)) == residue_of_rational(core_of(u), n + 1)
    checker.check(
        'SG lift == core residue mod 2^(N+1) for all 48 realized '
        'words (the congruence machinery ties to the enumerator)',
        ok,
    )


# ----------------------------------------------------------------------
# 6. S5 data legs (horizon-capped; registration data, not theory)
# ----------------------------------------------------------------------


def s5_grids() -> Any:
    """Compute s5 grids."""
    if arguments.quick:
        return (
            [31, 61, 121],
            [0, 1, 5],
            [31, 61],
            [0, 1],
            [2, 6],
            [31, 61],
            [2, 6],
            [1, 5],
        )
    return (
        [31, 61, 121, 181, 241],
        [0, 1, 2, 5, 17, (1 << 40) + 3],
        [31, 61, 121],
        [0, 1, 5],
        [2, 6, 12],
        [31, 61, 121],
        [2, 6],
        [1, 5, 11],
    )


def s5_block() -> None:
    """Compute s5 block."""
    (anchor_t, anchor_w, j1_t, j1_w, j1_k, jx_t, jx_k, jx_w) = s5_grids()
    ok = True
    for x in [*list(range(3, 400, 2)), (1 << 61) - 29, (1 << 31) - 28]:
        ok &= d37_capped(x, HORIZON) == max(
            3 * v_shift(x, 7), d37_capped(t_map(x), HORIZON - 1) - 2
        )
    checker.check(
        f'S5 recursion identity D3_7(x) = max(3 v_2(x+7), '
        f'D3_7(Tx) - 2) on odd samples + corridor-class members '
        f'(horizon {HORIZON})',
        ok,
    )
    checker.check(
        'S5 control: mixing shifts (v_2(x+5) head, D3_7 tail) breaks '
        'the identity on small odds',
        any(
            d37_capped(x, HORIZON)
            != max(3 * v_shift(x, 5), d37_capped(t_map(x), HORIZON - 1) - 2)
            for x in range(3, 60, 2)
        ),
    )
    ok = True
    n_members = 0
    for t in anchor_t:
        for w in anchor_w:
            x = (1 << t) * (2 * w + 1) - 1
            pts = orbit(x, t // 2)
            ok &= all(v_shift(p, 7) == 1 for p in pts)
            n_members += 1
    checker.check(
        f'S5 anchor family x_0 = 2^t (2w+1) - 1: v_2(x_j + 7) = 1 at '
        f'EVERY climb point j <= t/2, all {n_members} grid members '
        f'(t up to {anchor_t[-1]}; symbolic: x_j == -1 mod 2^(t-j), '
        'the exclusion pins the +7 read)',
        ok,
    )
    ok = True
    responses = []
    for t in anchor_t:
        for w in anchor_w:
            x = (1 << t) * (2 * w + 1) - 1
            big_k = t // 2
            x_k = orbit(x, big_k)[big_k]
            d0 = d37_capped(x, HORIZON)
            dk = d37_capped(x_k, HORIZON - big_k)
            ok &= d0 == max(3, dk - 2 * big_k)
            responses.append(dk - d0)
    checker.check(
        f'S5 anchor window response: D3_7(x_0) == max(3, D3_7(x_K) '
        f'- 2K) on all {n_members} grid members (horizon {HORIZON})',
        ok,
    )
    print(
        f'    anchor +7 window responses (data, horizon {HORIZON}): '
        f'min {min(responses)}, max {max(responses)}, head floor 3 '
        f'binds on {sum(1 for r in responses if r < 0)} members'
    )
    ok = True
    n_j1 = 0
    for t in j1_t:
        for w in j1_w:
            for big_k in j1_k:
                x_k = (1 << t) * (2 * w + 1) - 1
                x0 = (1 << big_k) * x_k
                pts = orbit(x0, big_k)
                ok &= all(v_shift(p, 7) == 0 for p in pts[:big_k])
                ok &= d37_capped(x0, HORIZON) == max(
                    0, d37_capped(x_k, HORIZON - big_k) - 2 * big_k
                )
                n_j1 += 1
    checker.check(
        f'S5 JUMP_X1 (even approach x_0 = 2^K x_K): v_2(x_j + 7) = 0 '
        f'on the evens and D3_7(x_0) == max(0, D3_7(x_K) - 2K), '
        f'{n_j1} grid members',
        ok,
    )
    ok = True
    z_reads = []
    for t in jx_t:
        for big_k in jx_k:
            for wt in jx_w:
                x0, x_k, _w = jump_x_member(t, big_k, wt)
                pts = orbit(x0, big_k)
                z = pts[big_k - 1]
                ok &= all(v_shift(p, 7) == 0 for p in pts[:big_k] if p % 2 == 0)
                ok &= z % 2 == 1 and d37_capped(x0, HORIZON) == max(
                    0,
                    3 * v_shift(z, 7) - 2 * (big_k - 1),
                    d37_capped(x_k, HORIZON - big_k) - 2 * big_k,
                )
                z_reads.append(v_shift(z, 7))
    checker.check(
        f'S5 JUMP_X (K-1 evens + one odd pre-image z): evens read '
        f'v_2(x_j + 7) = 0 and D3_7(x_0) == max(0, 3 v_2(z+7) - '
        f'2(K-1), D3_7(x_K) - 2K), {len(z_reads)} grid members; '
        "the odd pre-image's +7 read is UNPINNED",
        ok,
    )
    print(
        f'    JUMP_X odd pre-image v_2(z+7) spectrum (data): '
        f'{sorted(set(z_reads))} -- the second germ can surface at '
        'jump pre-images'
    )


tl0_block()
tl1_block()
tl2_block()
tl3_block()
sg_block()
s5_block()
sys.exit(checker.finish())
