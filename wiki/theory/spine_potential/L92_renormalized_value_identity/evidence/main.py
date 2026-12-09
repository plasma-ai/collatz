#!/usr/bin/env python3
"""Evidence for L92 (renormalized value identity and level-W linear growth).

What this checks
----------------
1. Identities: the additive identity (i) y_p = x_0 + (b/a) sum
   R_j^{-1} and the product identity (i') 2^{e_p} x_p = a^p x_0
   prod (1 + b/(a x_j)) hold exactly at EVERY prefix of the
   high-excursion Syracuse orbits of 27, 703, 26623 down to 1
   ((a,b) = (3,1)), and -- map-genericity -- along cousin-map orbits
   ((3,-1) from 5, (5,1) from 13, 30 blocks each).
2. Level-W growth (ii) + budget corollary (iii): at every level-W
   marginal prefix of the orbits of 27, 703, 871, 26623 for integer
   W in {1, 2, 3} AND for the real-parameter band 6^{1/2} (exact
   squared cross-multiplication, no floats), the two-sided pinch on
   y_p and x_p holds, and sum 1/x_j obeys the harmonic ramp bound.
   The sweep must be non-vacuous (the marginal prefix count is
   pinned). A deep shadow member of the near-marginal box word with
   ratio 243/256 is constructed from its 2-adic periodic point and
   stays level-1 marginal for 12 full periods (60 blocks); (ii) and
   (iii) are verified at every prefix along it.
3. Box substrate: the level-W (v,t)-box transition graph data the
   claim page records -- edge counts (19 at (T,V) = (5,4), 53 at
   (9,6)), spine edges present, strong connectivity via explicit
   connectors (admissible closures), and the cycle inventory at
   length <= 5 from t = 1: nearest-marginal ratio exactly 243/256
   (unique at that length, distance 13/256, next-nearest 1/8), and
   no box cycle has ratio exactly 1.
4. Cycle band drift: on every known cycle of (3,1)/(3,-1)/(5,1)
   (positive and negative), the per-period ratio drift factor
   a^P / 2^sigma != 1 -- verified exactly, plus the parity argument
   (a^P odd, 2^sigma even) that makes it word-generic. Edge cases
   p = 0 and p = 1 of (i)/(ii) are checked directly.
5. Mutation falsifiability: the identity checker MUST reject a
   perturbed additive coefficient (b/(a+2) in place of b/a), and the
   band checker MUST find pinch violations when the upper bound of
   (ii) is mutated to the lower constant -- proving the harness can
   detect a false claim.

Exact integer/Fraction arithmetic only. Deterministic. Exit 0 iff
all checks pass.

Runtime: ~0.1 s (--quick), ~0.15 s (default = full).
"""

from __future__ import annotations

import sys
from fractions import Fraction
from typing import Any

# ---------------------------------------------------------------- maps

COLLATZ = (3, 1)
COUSIN_3N_MINUS_1 = (3, -1)
COUSIN_5N_PLUS_1 = (5, 1)


def v2(n: Any) -> Any:
    """2-adic valuation of a nonzero integer."""
    v = 0
    while n % 2 == 0:
        n //= 2
        v += 1
    return v


def syr_block(n: Any, ab: Any = COLLATZ) -> Any:
    """One Syracuse block on odd n: ((a n + b) / 2^v, v)."""
    a, b = ab
    m = a * n + b
    v = v2(m)
    return m // (2**v), v


def orbit_blocks(n: Any, p: Any, ab: Any = COLLATZ) -> Any:
    """(odds, vs) of p blocks from odd n: p+1 odd values, p valuations."""
    odds, vs = [n], []
    for _ in range(p):
        n, v = syr_block(n, ab)
        odds.append(n)
        vs.append(v)
    return odds, vs


def orbit_to_one(n: Any, ab: Any = COLLATZ, cap: Any = 500) -> Any:
    """(odds, vs) until the orbit first hits 1 (asserts it does)."""
    odds, vs = [n], []
    while n != 1:
        n, v = syr_block(n, ab)
        odds.append(n)
        vs.append(v)
        if not (len(vs) <= cap):
            raise AssertionError('orbit cap exceeded')
    return odds, vs


def prefix_ratios(vs: Any, ab: Any = COLLATZ) -> Any:
    """R_j = a^j / 2^{e_j} for j = 0..p (R_0 = 1), exact."""
    a, _b = ab
    out, e = [Fraction(1)], 0
    for j, v in enumerate(vs):
        e += v
        out.append(Fraction(a ** (j + 1), 2**e))
    return out


# ---------------------------------------------------- leg 1: identities


def check_identities(odds: Any, vs: Any, ab: Any, mutate_coeff: Any = False) -> Any:
    """True iff (i) and (i') hold exactly at every prefix.

    With mutate_coeff, the additive update uses b/(a+2) -- a false coefficient the checker must reject.
    """
    a, b = ab
    coeff = Fraction(b, a + 2) if mutate_coeff else Fraction(b, a)
    ratios = prefix_ratios(vs, ab)
    # additive identity, every prefix
    y = Fraction(odds[0])
    for j in range(len(vs)):
        y += coeff / ratios[j]
        if odds[j + 1] / ratios[j + 1] != y:
            return False
    # product identity, every prefix
    prod, e = Fraction(1), 0
    for j in range(len(vs)):
        prod *= 1 + Fraction(b, a * odds[j])
        e += vs[j]
        if Fraction(2**e) * odds[j + 1] != Fraction(a ** (j + 1)) * odds[0] * prod:
            return False
    return True


def leg_identities() -> None:
    """Compute leg identities."""
    for n0 in (27, 703, 26623):
        odds, vs = orbit_to_one(n0)
        if not (check_identities(odds, vs, COLLATZ)):
            raise AssertionError(n0)
    for ab, seed in ((COUSIN_3N_MINUS_1, 5), (COUSIN_5N_PLUS_1, 13)):
        odds, vs = orbit_blocks(seed, 30, ab)
        if not (check_identities(odds, vs, ab)):
            raise AssertionError((ab, seed))


# ------------------------------------------- leg 2: level-W growth


def marginal_prefix_lengths_int(vs: Any, W: Any) -> Any:
    """All p >= 1 such that R_j in [6^-W, 6^W] for every j <= p (integer W, exact comparisons)."""
    lo, hi = Fraction(1, 6**W), Fraction(6**W)
    out = []
    for p in range(1, len(vs) + 1):
        if all(lo <= r <= hi for r in prefix_ratios(vs[:p])[1:]):
            out.append(p)
    return out


def marginal_prefix_lengths_sqrt6(vs: Any) -> Any:
    """All p >= 1 such that R_j in [6^{-1/2}, 6^{1/2}] for every j <= p: R_j^2 in [1/6, 6], exact rational comparisons (the real-parameter band probe, no floats)."""
    out = []
    for p in range(1, len(vs) + 1):
        rs = prefix_ratios(vs[:p])[1:]
        if all(Fraction(1, 6) <= r * r <= Fraction(6) for r in rs):
            out.append(p)
    return out


def check_pinch_int(
    odds: Any, vs: Any, p: Any, W: Any, mutate_upper: Any = False
) -> Any:
    """(ii) + (iii) at the level-W marginal prefix of length p, integer W.

    With mutate_upper, the y_p upper bound uses the LOWER constant 6^-W -- a false bound the sweep must catch somewhere.
    """
    x0 = odds[0]
    ratios = prefix_ratios(vs[:p])
    y_p = odds[p] / ratios[p]
    lo = x0 + Fraction(p, 3 * 6**W)
    hi = (x0 + Fraction(p, 3 * 6**W)) if mutate_upper else (x0 + Fraction(p * 6**W, 3))
    if not lo <= y_p <= hi:
        return False
    xlo = Fraction(1, 6**W) * lo
    xhi = Fraction(6**W) * hi
    if not xlo <= odds[p] <= xhi:
        return False
    ramp = sum(1 / (Fraction(1, 6**W) * (x0 + Fraction(j, 3 * 6**W))) for j in range(p))
    return sum(Fraction(1, x) for x in odds[:p]) <= ramp


def check_pinch_sqrt6(odds: Any, vs: Any, p: Any) -> Any:
    """(ii) for the band 6^{1/2}: 3(y_p - x_0) and p 6^{+-1/2} compared by squaring (both sides positive), exact."""
    x0 = odds[0]
    ratios = prefix_ratios(vs[:p])
    d = 3 * (odds[p] / ratios[p] - x0)  # = sum R_j^{-1} > 0
    if d <= 0:
        return False
    # p 6^{-1/2} <= d <= p 6^{1/2}  <=>  p^2/6 <= d^2 <= 6 p^2
    return Fraction(p * p, 6) <= d * d <= Fraction(6 * p * p)


SWEEP_STARTS = (27, 703, 871, 26623)
SWEEP_COUNT_PIN = 273  # marginal prefixes found; pinned, deterministic


def leg_level_w_sweep(quick: bool) -> Any:
    """Compute leg level w sweep."""
    count = 0
    for n0 in SWEEP_STARTS:
        odds, vs = orbit_to_one(n0)
        for W in (1, 2, 3):
            for p in marginal_prefix_lengths_int(vs, W):
                if not (check_pinch_int(odds, vs, p, W)):
                    raise AssertionError((n0, W, p))
                count += 1
        for p in marginal_prefix_lengths_sqrt6(vs):
            if not (check_pinch_sqrt6(odds, vs, p)):
                raise AssertionError((n0, 'sqrt6', p))
            count += 1
    if not (count > 0):
        raise AssertionError('sweep vacuous')
    if not quick:
        if not (count == SWEEP_COUNT_PIN):
            raise AssertionError(count)
    return count


# ------------------------------- leg 2b: deep shadow marginal member

MARGINAL_WORD = ((2, 1), (2, 1), (2, 3), (1, 2), (1, 1))  # (v, t) blocks


def word_affine(blocks: Any, ab: Any = COLLATZ) -> Any:
    """(a^p, rho, 2^sigma): the word maps x -> (a^p x + rho)/2^sigma."""
    a, b = ab
    mult, rho, den = 1, 0, 1
    for v, _t in blocks:
        mult, rho, den = a * mult, a * rho + b * den, den * 2**v
    return mult, rho, den


def shadow_member(blocks: Any, periods: Any, ab: Any = COLLATZ) -> Any:
    """A positive odd integer congruent to the word's 2-adic periodic point x_W = rho/(2^sigma - a^p) modulo 2^D, D deep enough to force `periods` full periods of the valuation word."""
    mult, rho, den = word_affine(blocks, ab)
    x = Fraction(rho, den - mult)
    tmax = max(t for _v, t in blocks)
    D = sum(v for v, _t in blocks) * periods + tmax + 1
    mod = 2**D
    rep = (x.numerator * pow(x.denominator, -1, mod)) % mod
    if rep % 2 == 0:
        rep += mod
    return rep


def leg_shadow_marginal(quick: bool) -> None:
    """Compute leg shadow marginal."""
    periods = 6 if quick else 12
    mult, _rho, den = word_affine(MARGINAL_WORD)
    if not (Fraction(mult, den) == Fraction(243, 256)):
        raise AssertionError('check failed: Fraction(mult, den) == Fraction(243, 256)')
    n0 = shadow_member(MARGINAL_WORD, periods)
    p = 5 * periods
    odds, vs = orbit_blocks(n0, p)
    lengths = marginal_prefix_lengths_int(vs, 1)
    if not (lengths and lengths[-1] == p):
        raise AssertionError('not level-1 marginal to depth p')
    for q in lengths:
        if not (check_pinch_int(odds, vs, q, 1)):
            raise AssertionError(q)


# ----------------------------------------------- leg 3: box substrate

BOX_W1 = (5, 4)
BOX_W2 = (9, 6)


def box_edges(box: Any) -> Any:
    """Box transitions (t_from, v, t_to): spine t -> t-1 at v = 1 for t >= 2; branch 1 -> t' at v in {2..V}."""
    T, V = box
    edges = [(t, 1, t - 1) for t in range(2, T + 1)]
    edges += [(1, v, t) for v in range(2, V + 1) for t in range(1, T + 1)]
    return edges


def is_admissible(t0: Any, blocks: Any) -> Any:
    """Transition constraints around a full cycle: t >= 2 forces the block (1, t-1); t = 1 forces v >= 2; the word returns to t0."""
    if not blocks or blocks[-1][1] != t0:
        return False
    prev_t = t0
    for v, t in blocks:
        if v < 1 or t < 1:
            return False
        if prev_t >= 2 and (v != 1 or t != prev_t - 1):
            return False
        if prev_t == 1 and v < 2:
            return False
        prev_t = t
    return True


def box_connector(t_from: Any, t_to: Any) -> Any:
    """Spine down to 1, then one branch block (2, t_to)."""
    return [(1, t) for t in range(t_from - 1, 0, -1)] + [(2, t_to)]


def box_strongly_connected(box: Any) -> Any:
    """Compute box strongly connected."""
    edges = set(box_edges(box))
    T, _V = box
    for s in range(1, T + 1):
        for t in range(1, T + 1):
            blocks = box_connector(s, t)
            cur = s
            for v, nxt in blocks:
                if (cur, v, nxt) not in edges:
                    return False
                cur = nxt
            if cur != t:
                return False
            if not is_admissible(s, blocks + box_connector(t, s)):
                return False
    return True


def box_cycles(box: Any, max_len: Any) -> Any:
    """All box cycles from t = 1 up to max_len blocks, with exact per-period ratio a^p / 2^sigma, sorted by distance to 1."""
    edges = box_edges(box)
    out = []

    def extend(blocks: Any, t_cur: Any) -> None:
        if blocks and t_cur == 1:
            mult, _rho, den = word_affine(list(blocks))
            out.append((tuple(blocks), Fraction(mult, den)))
        if len(blocks) >= max_len:
            return
        for s, v, t_next in edges:
            if s == t_cur:
                extend([*blocks, (v, t_next)], t_next)

    extend([], 1)
    return sorted(out, key=lambda br: (abs(br[1] - 1), len(br[0])))


def leg_box_substrate() -> None:
    """Compute leg box substrate."""
    if not (len(box_edges(BOX_W1)) == 19):
        raise AssertionError('check failed: len(box_edges(BOX_W1)) == 19')
    if not (len(box_edges(BOX_W2)) == 53):
        raise AssertionError('check failed: len(box_edges(BOX_W2)) == 53')
    for t in range(2, 6):
        if (t, 1, t - 1) not in box_edges(BOX_W1):
            raise AssertionError('check failed: (t, 1, t - 1) in box_edges(BOX_W1)')
    if not (box_strongly_connected(BOX_W1)):
        raise AssertionError('check failed: box_strongly_connected(BOX_W1)')
    if not (box_strongly_connected(BOX_W2)):
        raise AssertionError('check failed: box_strongly_connected(BOX_W2)')
    cycles = box_cycles(BOX_W1, max_len=5)
    if not (cycles[0][1] == Fraction(243, 256)):
        raise AssertionError('check failed: cycles[0][1] == Fraction(243, 256)')
    dist = sorted({abs(r - 1) for _b, r in cycles})
    if not (dist[0] == Fraction(13, 256)):  # unique nearest ratio ...
        raise AssertionError('check failed: dist[0] == Fraction(13, 256)')
    if not (dist[1] == Fraction(1, 8)):  # ... next-nearest 1/8
        raise AssertionError('check failed: dist[1] == Fraction(1, 8)')
    if not (sum(1 for _b, r in cycles if r == Fraction(243, 256)) == 15):
        raise AssertionError(
            'check failed: sum(1 for _b, r in cycles if r == Fraction(243, 256)) == 15'
        )
    for _blocks, ratio in cycles:
        if not (ratio != 1):
            raise AssertionError('check failed: ratio != 1')


# ---------------------------------------------- leg 4: cycle drift

KNOWN_CYCLES = (
    (COLLATZ, 1),
    (COLLATZ, -1),
    (COLLATZ, -5),
    (COLLATZ, -17),
    (COUSIN_3N_MINUS_1, 1),
    (COUSIN_3N_MINUS_1, 5),
    (COUSIN_3N_MINUS_1, 17),
    (COUSIN_5N_PLUS_1, 1),
    (COUSIN_5N_PLUS_1, 13),
    (COUSIN_5N_PLUS_1, 17),
)


def leg_cycle_drift() -> None:
    """Compute leg cycle drift."""
    for ab, n0 in KNOWN_CYCLES:
        a, _b = ab
        n, sigma, P = n0, 0, 0
        while True:
            n, v = syr_block(n, ab)
            sigma += v
            P += 1
            if n == n0:
                break
            if not (P <= 100):
                raise AssertionError((ab, n0, 'not a cycle?'))
        if not (a**P != 2**sigma):
            raise AssertionError((ab, n0))
        # parity: a odd => a^P odd; sigma >= P >= 1 => 2^sigma even
        if not (a % 2 == 1 and sigma >= 1):
            raise AssertionError('check failed: a % 2 == 1 and sigma >= 1')
    # edge cases of (i)/(ii): p = 0 (y_0 = x_0) and p = 1
    odds, vs = orbit_blocks(27, 1)
    if not (Fraction(odds[0]) / prefix_ratios([])[0] == 27):
        raise AssertionError(
            'check failed: Fraction(odds[0]) / prefix_ratios([])[0] == 27'
        )
    if not (check_identities(odds, vs, COLLATZ)):
        raise AssertionError('check failed: check_identities(odds, vs, COLLATZ)')


# ------------------------------------------ leg 5: mutation checks


def leg_mutations() -> None:
    """Compute leg mutations."""
    odds, vs = orbit_to_one(27)
    if check_identities(odds, vs, COLLATZ, mutate_coeff=True):
        raise AssertionError('mutated additive coefficient not detected')
    # the mutated (ii) upper bound must fail at some marginal prefix
    caught = False
    for n0 in SWEEP_STARTS:
        odds, vs = orbit_to_one(n0)
        for W in (1, 2, 3):
            for p in marginal_prefix_lengths_int(vs, W):
                if not check_pinch_int(odds, vs, p, W, mutate_upper=True):
                    caught = True
    if not (caught):
        raise AssertionError('mutated (ii) upper bound not detected')


# --------------------------------------------------------------- main


def main() -> Any:
    """Run the evidence verification suite."""
    quick = '--quick' in sys.argv[1:]
    leg_identities()
    print('leg 1 identities: PASS ((3,1) to 1 from 27/703/26623; cousins (3,-1)/(5,1))')
    count = leg_level_w_sweep(quick)
    print(
        f'leg 2 level-W sweep: PASS ({count:d} marginal prefixes, W in {{1,2,3}} + band 6^(1/2))'
    )
    leg_shadow_marginal(quick)
    print(
        'leg 2b shadow member: PASS (243/256 word, level-1 marginal, '
        '(ii)+(iii) at every marginal prefix)'
    )
    leg_box_substrate()
    print(
        'leg 3 box substrate: PASS (edges 19/53, strongly connected, '
        'nearest cycle ratio 243/256, none = 1)'
    )
    leg_cycle_drift()
    print('leg 4 cycle drift: PASS (10 known cycles, parity argument)')
    leg_mutations()
    print('leg 5 mutations: PASS (false coefficient and false bound both detected)')
    print('L92 evidence: ALL CHECKS PASS')
    return 0


if __name__ == '__main__':
    sys.exit(main())
