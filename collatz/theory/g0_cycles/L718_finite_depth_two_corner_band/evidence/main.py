#!/usr/bin/env python3
"""Exact depth-two certificate count on corner band r = 20 (lead, tier 0).

The lead covers the alpha-test firing candidates ``x = 2^21 v - 1`` of corner
band ``r = 20`` by disjoint residue classes of the phase ``v``.  The classes
fix the crossing profile far enough to decide the depth-two alpha test.
It counts every class exactly at the integer endpoints and proves that the threshold
``H_2`` of L620(B) holds on every candidate of the band.  This program
re-derives each step from the definitions, with exact integers and
``Fraction`` in every decision:

  1. BAND      -- ``v_min``, ``v_max`` and the population from the pinned
                  tie-audited edges ``b_20``, ``b_21`` (L369); the population
                  must equal L369's certified count 537,027,836,109.
  2. RESIDUES  -- the closed-form residue classes of Lemma 1 contain exactly
                  the phases whose profile they describe, checked on a
                  deterministic grid of phases inside and outside the band.
  3. TREE      -- the fire-leaf partition, every class computed two ways
                  (closed form and lift-by-testing) with equality at every
                  node; a separate bounded rectangular enumeration accounts
                  for every candidate as firing or surviving; the exact
                  totals ``C_1`` and ``C_2`` match the recorded witnesses.
  4. BRUTE     -- direct per-candidate evaluation on sub-intervals at both
                  band endpoints and in the interior must equal the tree
                  restricted to the same sub-interval.
  5. THRESHOLD -- exact integer bit-length bounds for ``g, d, h, e`` over the
                  band, hence ``D_2 + 2 E_2 <= (K - 20)/2`` on every fire
                  leaf, so ``H_2`` holds and the certificate fires exactly on
                  ``alpha_2 > 1``; ``alpha_2 = 1`` is impossible by parity.
  6. FORTY     -- the forty-cylinder worked instance is a sub-family of the
                  leaves and its count is 171,492,287,507 exactly.
  7. IDENTITY  -- on small cells with ``Delta > 0``, the depth-two partial sum
                  computed from the letter word equals the closed form and the
                  displacement identity of L620(B); the sum never exceeds the
                  full excess; whenever ``alpha_2 > 1`` and ``H_2`` hold the
                  kill follows; and instances with ``alpha_2 > 1`` but a
                  failing threshold are counted, showing the threshold is
                  load-bearing at small ``K - r``.
  8. HAAR      -- the Haar column of the same tree: the capped partial sum
                  ``shat_2`` (``g <= 90``, ``h <= 140``) recomputed by this
                  program's own enumeration, for the comparison table only.

``--quick`` shrinks the brute-force blocks to 2*10^5 phases each; the default
run uses 10^6 per block.  ``--control split-automatic`` and
``--control small-K`` and ``--control omit-upper`` are planted defects and
must exit 1.  No random
sampling; no Python ``assert`` statements.  Runtime about ten seconds
(full), about three seconds (quick).
"""

from __future__ import annotations

import sys
import time
from collections.abc import Callable
from fractions import Fraction

from tools import Checker, evidence_parser

Q = Fraction(2, 3)
R = 20
K_CELL = 205_632_218_873_398_596_256
A_CELL = 325_919_355_854_421_968_365
B_20 = 11_238_380_378_094_678_391_265  # floor(F(1 + q^20)), L369 tie-audited
B_21 = 11_237_254_149_094_126_013_277  # floor(F(1 + q^21)), L369 tie-audited
N_20_CERTIFIED = 537_027_836_109  # L369 band form, r = 20
C_1_RECORDED = 230_153_615_701  # this lead's recorded depth-one count
C_2_RECORDED = 452_598_119_648  # this lead's recorded depth-two count
FORTY_RECORDED = 171_492_287_507  # two_crossing_band_kill worked instance
FORTY = {(0, 1): (1, 2, 3), (1, 1): (1,), (2, 2): (1, 2, 3, 4, 5), (3, 2): (1,)}
SIGMA_2_DISPLAY = '0.157216648326405'  # L620's truncated display (tier 0)
G_CAP, H_CAP = 90, 140  # L620's caps for shat_2


def v2(n: int) -> int:
    """Return the 2-adic valuation of a nonzero integer."""
    return (n & -n).bit_length() - 1


def profile(v: int, r: int = R) -> tuple[int, int, int, int]:
    """Return the depth-two crossing profile (g, d, h, e) of x = 2^(r+1) v - 1."""
    g = v2(v)
    s = r + 1 + g
    u = v >> g
    t = 3**s * u - 1
    d = v2(t)
    y = t >> d
    h = v2(y + 1)
    up = (y + 1) >> h
    return g, d, h, v2(3**h * up - 1)


def alpha1(g: int, d: int) -> Fraction:
    """Return the depth-one alpha of the profile."""
    return (2**d - 1) * Q ** (1 + g)


def alpha2(g: int, d: int, h: int, e: int) -> Fraction:
    """Return the depth-two alpha of the profile."""
    return alpha1(g, d) + 2**d * (2**e - 1) * Q ** (1 + g + h)


def dmax(g: int) -> int:
    """Return the largest first jump surviving the alpha-one test at delay g."""
    d = 1
    while (2 ** (d + 1) - 1) * 2 ** (g + 1) <= 3 ** (g + 1):
        d += 1
    return d


def e_threshold_by_definition(g: int, d: int, h: int) -> int:
    """Return the least e >= 1 with alpha_2 > 1 by direct rational search."""
    e = 1
    while alpha2(g, d, h, e) <= 1:
        e += 1
    return e


def e_threshold(g: int, d: int, h: int) -> int:
    """Return the least e >= 1 with alpha_2 > 1 (alpha_1 <= 1 assumed), exactly.

    Clearing the denominator 3^(1+g+h): alpha_2 > 1 iff
    (2^e - 1) B > T - A with A = (2^d - 1) 2^(1+g) 3^h, B = 2^d 2^(1+g+h),
    T = 3^(1+g+h); with m = (T - A) // B this is 2^e >= m + 2, so
    e_0 = bit_length(m + 1).  Leg 3 checks this against the definition on
    every leaf.
    """
    a = (2**d - 1) * 2 ** (1 + g) * 3**h
    b = 2**d * 2 ** (1 + g + h)
    t = 3 ** (1 + g + h)
    return ((t - a) // b + 1).bit_length()


def class_count(c: int, m: int, lo: int, hi: int) -> int:
    """Return #{v in [lo, hi] : v == c mod m}."""
    return (hi - c) // m - (lo - 1 - c) // m


# ------------------------------------------------------------ Lemma 1 residues
def class_g(g: int) -> tuple[int, int]:
    """Return (residue, modulus) of {v : v_2(v) = g}."""
    return 2**g, 2 ** (g + 1)


def class_d_ge(g: int, k: int, r: int = R) -> tuple[int, int]:
    """Return the class {v_2(v) = g, d >= k}: u == 3^(-s) mod 2^k."""
    s = r + 1 + g
    return 2**g * pow(3, -s, 2**k), 2 ** (g + k)


def class_h_ge(g: int, k: int, m: int, r: int = R) -> tuple[int, int]:
    """Return the class {g, d = k, h >= m}: 3^s u == 1 - 2^k mod 2^(k+m)."""
    s = r + 1 + g
    mod = 2 ** (k + m)
    return 2**g * ((pow(3, -s, mod) * (1 - 2**k)) % mod), 2 ** (g + k + m)


def class_e_ge(g: int, k: int, m: int, n: int, r: int = R) -> tuple[int, int]:
    """Return the class {g, d = k, h = m, e >= n}: u' == 3^(-m) mod 2^n."""
    s = r + 1 + g
    mod = 2 ** (k + m + n)
    target = (2**m * pow(3, -m, 2**n)) % 2 ** (m + n)  # y + 1 mod 2^(m+n)
    return 2**g * ((pow(3, -s, mod) * (1 + 2**k * (target - 1))) % mod), 2 ** (
        g + k + m + n
    )


def in_class(v: int, cm: tuple[int, int]) -> bool:
    """Return whether v lies in the class (residue, modulus)."""
    return (v - cm[0]) % cm[1] == 0


def band_bounds(lo: int, hi: int) -> dict[str, int]:
    """Bound every actual profile in the positive phase interval.

    Put X = 3^(21+g) (v/2^g).  For each realized g, X <= t1 < 2^(b+1),
    where b = bit_length(t1)-1.  Since d >= 1, y+1 <= 2^b, so d,h <= b.
    Also y+1 <= X and 2^b (3^h u') <= 3^b X <= t3.  Thus
    3^h u' < 2^e_bound and e <= e_bound (a deliberately loose bound).
    These bounds concern all candidates, including the unbounded d/e tails
    represented by individual fire leaves.
    """
    g_max = max(
        g for g in range(hi.bit_length()) if class_count(*class_g(g), lo, hi) > 0
    )
    t1 = max(3 ** (R + 1 + g) * (hi >> g) for g in range(g_max + 1))
    d_bound = t1.bit_length() - 1
    t3 = 3**d_bound * t1
    e_bound = t3.bit_length() - d_bound
    return {
        'g_max': g_max,
        'd_bound': d_bound,
        'e_bound': e_bound,
        't1': t1,
        't3': t3,
        'worst': d_bound + e_bound + 2 * (1 + g_max + d_bound),
        'horizon': R + 1 + g_max + d_bound,
    }


def lift(c: int, m: int, pred: Callable[[int], bool]) -> tuple[int, int]:
    """Refine the class (c mod m) to the lift (mod 2m) on which pred holds.

    Sound when pred is constant on each lift; the caller supplies a predicate
    that depends only on v mod 2m inside the class.
    """
    return (c if pred(c) else c + m), 2 * m


# -------------------------------------------------------------- the partition
def fire_leaves(lo: int, hi: int, *, split_automatic: bool = False) -> dict:
    """Return the depth-two fire partition of the phases in [lo, hi].

    Each leaf is a residue class on which the depth-two alpha test fires;
    the separate band bound supplies H_2 for its members in the band:
    either a whole tail ``{g, d >= k}`` with ``alpha_1(g, k) > 1`` or a tail
    ``{g, d, h, e >= e_0}``.  Every class is computed by the closed form and
    by lift-by-testing; any disagreement is recorded.  ``split_automatic``
    plants the defect of splitting the automatic events d >= 1, h >= 1 and
    e >= 1 (a control that must be caught by the brute-force leg).
    """
    leaves, mismatches, nodes = [], 0, 0
    c1 = c2 = survivors = 0
    g = 0
    while 2**g <= hi:
        cg = class_g(g)
        if class_count(*cg, lo, hi) == 0:
            g += 1
            continue
        ck, k = cg, 0
        while True:
            k += 1
            closed = class_d_ge(g, k)
            if k >= 2 or split_automatic:
                ck = lift(*ck, lambda w, k=k: profile(w)[1] >= k)
            else:
                ck = cg
            nodes += 1
            if not split_automatic and ck != closed:
                mismatches += 1
            n_ge = class_count(*ck, lo, hi)
            if n_ge == 0:
                break
            if alpha1(g, k) > 1:
                c1 += n_ge
                c2 += n_ge
                leaves.append(
                    {
                        'kind': 'd_tail',
                        'g': g,
                        'd': k,
                        'h': None,
                        'e0': None,
                        'c': ck[0],
                        'M': ck[1],
                        'n': n_ge,
                    }
                )
                break
            ck1 = lift(*ck, lambda w, k=k: profile(w)[1] >= k + 1)
            if n_ge - class_count(*ck1, lo, hi) == 0:
                continue
            cd = lift(*ck, lambda w, k=k: profile(w)[1] == k)  # exact d = k
            cm, m = cd, 0
            while True:
                m += 1
                closed = class_h_ge(g, k, m)
                if m >= 2 or split_automatic:
                    cm = lift(*cm, lambda w, m=m: profile(w)[2] >= m)
                else:
                    cm = cd
                nodes += 1
                if not split_automatic and cm != closed:
                    mismatches += 1
                n_hge = class_count(*cm, lo, hi)
                if n_hge == 0:
                    break
                cm1 = lift(*cm, lambda w, m=m: profile(w)[2] >= m + 1)
                if n_hge - class_count(*cm1, lo, hi) == 0:
                    continue
                ch = lift(*cm, lambda w, m=m: profile(w)[2] == m)  # exact h = m
                e0 = e_threshold(g, k, m)
                ce = ch
                for n in range(1, e0 + 1):
                    if n >= 2 or split_automatic:
                        ce = lift(*ce, lambda w, n=n: profile(w)[3] >= n)
                    nodes += 1
                closed = class_e_ge(g, k, m, e0)
                if not split_automatic and ce != closed:
                    mismatches += 1
                n_e = class_count(*ce, lo, hi)
                c2 += n_e
                survivors += class_count(*ch, lo, hi) - n_e
                leaves.append(
                    {
                        'kind': 'e_tail',
                        'g': g,
                        'd': k,
                        'h': m,
                        'e0': e0,
                        'c': ce[0],
                        'M': ce[1],
                        'n': n_e,
                    }
                )
        g += 1
    return {
        'leaves': leaves,
        'C1': c1,
        'C2': c2,
        'survivors': survivors,
        'nodes': nodes,
        'mismatches': mismatches,
    }


def bounded_recount(lo: int, hi: int, bounds: dict[str, int]) -> dict:
    """Recount by closed-form classes on a bounded rectangular grid.

    This uses no binary lifting and no empty-tail stopping.  For every g up
    to the proven band bound, split off its d-tail; then visit every
    1 <= d <= dmax(g), 1 <= h <= h_bound.  The e-threshold splits each
    exact (g,d,h) class into firing and surviving members.  The profile
    bounds justify exhaustion of all candidates.
    """
    c1 = c2 = survivors = 0
    partition_ok = True
    for g in range(bounds['g_max'] + 1):
        one = class_count(*class_d_ge(g, dmax(g) + 1), lo, hi)
        c1 += one
        c2 += one
        covered = one
        for d in range(1, dmax(g) + 1):
            for h in range(1, bounds['d_bound'] + 1):
                whole = class_count(*class_e_ge(g, d, h, 1), lo, hi)
                passed = class_count(*class_e_ge(g, d, h, e_threshold(g, d, h)), lo, hi)
                c2 += passed
                survivors += whole - passed
                covered += whole
                partition_ok &= 0 <= passed <= whole
        partition_ok &= covered == class_count(*class_g(g), lo, hi)
    return {'C1': c1, 'C2': c2, 'survivors': survivors, 'partition_ok': partition_ok}


def word_profile(v: int, horizon: int) -> tuple[int, int, int, int] | None:
    """Locate the first two non-one letters by direct odd-map iteration."""
    x = 2 ** (R + 1) * v - 1
    crossings = []
    for j in range(1, horizon + 1):
        t = 3 * x + 1
        a = v2(t)
        x = t >> a
        if a > 1:
            crossings.append((j, a - 1))
            if len(crossings) == 2:
                (s, d), (j2, e) = crossings
                return s - (R + 1), d, j2 - s, e
    return None


def brute(lo: int, hi: int) -> tuple[int, int]:
    """Return (C_1, C_2) on [lo, hi] by evaluating every phase directly."""
    c1 = c2 = 0
    for v in range(lo, hi + 1):
        g, d, h, e = profile(v)
        if alpha1(g, d) > 1:
            c1 += 1
            c2 += 1
        elif alpha2(g, d, h, e) > 1:
            c2 += 1
    return c1, c2


# ----------------------------------------------------------- small-cell leg
def letters(x: int, count: int) -> list[int]:
    """Return the first ``count`` odd-map letters of the orbit of odd x."""
    word = []
    for _ in range(count):
        t = 3 * x + 1
        a = v2(t)
        word.append(a)
        x = t >> a
    return word


def small_cell_leg() -> dict:
    """Check the depth-two identity and certificate on small cells.

    The displacement identity, the word/closed-form agreement, the bound
    P_2 <= S(w) - N and the conditional certificate are algebra in
    (K, r, profile) and need no band membership, so they are checked on
    x = 2^(r+1) v - 1 for every 1 <= v <= 40, 1 <= r <= K - 3, 14 <= K <= 40.
    The one step that uses the band, x <= b_r  =>  x Delta - N <= N q^r, is
    checked on every first-order candidate of small real cells (Delta > 0)
    whose bands hold at most 2000 candidates.
    """
    ident = closed = bounded = certified = band_ok = True
    seen = threshold_fail = band_seen = 0
    for k in range(14, 41):
        ncell = 3**k - 2**k
        for r in range(1, k - 2):
            for v in range(1, 41):
                g, d, h, e = profile(v, r)
                s = r + 1 + g
                if s + h >= k:
                    continue
                x = 2 ** (r + 1) * v - 1
                word = letters(x, k)
                cj, excess_full, p2_word = 0, 0, 0
                dd = d + e
                for j in range(k):
                    dj = cj - j
                    excess_full += 3 ** (k - 1 - j) * 2**j * (2**dj - 1)
                    p2_word += 3 ** (k - 1 - j) * 2**j * (2 ** min(dj, dd) - 1)
                    cj += word[j]
                g_first = 2**s * 3 ** (k - s) - 2**k  # G(j_1)
                g_second = 2 ** (s + h) * 3 ** (k - s - h) - 2**k  # G(j_2)
                p2_closed = (2**d - 1) * g_first + 2**d * (2**e - 1) * g_second
                al = alpha2(g, d, h, e)
                rhs = 2**k * (Fraction(3, 2) ** (k - r) * (al - 1) - (2**dd - 1 - Q**r))
                closed &= p2_word == p2_closed
                ident &= p2_word - ncell * Q**r == rhs
                bounded &= p2_word <= excess_full
                thresh = Fraction(3, 2) ** (k - r) >= (2**dd - 1) * 3 ** (1 + g + h)
                if al > 1 and thresh:
                    certified &= p2_word > ncell * Q**r
                if al > 1 and not thresh and p2_word <= ncell * Q**r:
                    threshold_fail += 1
                seen += 1
    for k in range(14, 91):
        a = (3**k).bit_length()
        delta, ncell = 2**a - 3**k, 3**k - 2**k
        if delta <= 0:
            continue
        f = Fraction(ncell, delta)
        for r in range(1, k - 2):
            hi = (f * (1 + Q**r)).numerator // (f * (1 + Q**r)).denominator
            lo = (f * (1 + Q ** (r + 1))).numerator // (
                f * (1 + Q ** (r + 1))
            ).denominator
            if (hi - lo) // 2 ** (r + 1) > 2000:
                continue
            first = (
                lo + 1 + ((-(lo + 2)) % 2 ** (r + 1))
            )  # least x > lo with x == -1 mod 2^(r+1)
            for x in range(first, hi + 1, 2 ** (r + 1)):
                band_ok &= x * delta - ncell <= ncell * Q**r
                band_seen += 1
    return {
        'seen': seen,
        'closed': closed,
        'ident': ident,
        'bounded': bounded,
        'certified': certified,
        'threshold_fail': threshold_fail,
        'band_ok': band_ok,
        'band_seen': band_seen,
    }


# ------------------------------------------------------------------ Haar column
def shat_2(g_cap: int, h_cap: int) -> Fraction:
    """Return the capped Haar survival sum for alpha_2 <= 1 (L620's shat_2)."""
    total = Fraction(0)
    for g in range(g_cap + 1):
        for d in range(1, dmax(g) + 1):
            for h in range(1, h_cap + 1):
                e0 = e_threshold(g, d, h)
                total += Fraction(1, 2 ** (g + 1 + d + h)) * (
                    1 - Fraction(1, 2 ** (e0 - 1))
                )
    return total


def truncated(x: Fraction, digits: int) -> str:
    """Return the decimal expansion of x truncated (not rounded) to digits."""
    scaled = (x * 10**digits).numerator // (x * 10**digits).denominator
    text = str(scaled).rjust(digits + 1, '0')
    return text[:-digits] + '.' + text[-digits:]


def main() -> None:
    """Run the lead's checks and exit through the harness."""
    parser = evidence_parser(__doc__)
    parser.add_argument(
        '--control',
        choices=['split-automatic', 'small-K', 'omit-upper'],
        help='plant a defect; the run must then exit 1',
    )
    args = parser.parse_args()
    started = time.monotonic()
    checker = Checker()
    k_cell = 500 if args.control == 'small-K' else K_CELL

    # 1. BAND
    print('1. band geometry from the pinned edges')
    v_min = -(-(B_21 + 2) // 2 ** (R + 1))
    v_max = (B_20 + 1) // 2 ** (R + 1)
    n_20 = v_max - v_min + 1
    checker.check(
        "first-order population equals L369's certified count",
        n_20 == N_20_CERTIFIED,
        f'{n_20}',
    )
    checker.check(
        'band endpoints map to the phase interval',
        2 ** (R + 1) * v_min - 1 > B_21
        and 2 ** (R + 1) * v_max - 1 <= B_20
        and 2 ** (R + 1) * (v_min - 1) - 1 <= B_21
        and 2 ** (R + 1) * (v_max + 1) - 1 > B_20,
    )
    print(f'    v_min = {v_min}, v_max = {v_max}, N_20 = {n_20}')
    bounds = band_bounds(v_min, v_max)

    # 2. RESIDUES
    print('2. Lemma 1: closed-form residue classes against the definitions')
    grid = (
        list(range(1, 5_001))
        + list(range(v_min, v_min + 5_000))
        + list(range(v_max - 4_999, v_max + 1))
    )
    ok = True
    for v in grid:
        g, d, h, e = profile(v)
        ok &= in_class(v, class_g(g)) and not in_class(v, class_g(g + 1))
        ok &= all(
            in_class(v, class_d_ge(g, k)) for k in range(1, d + 1)
        ) and not in_class(v, class_d_ge(g, d + 1))
        ok &= all(
            in_class(v, class_h_ge(g, d, m)) for m in range(1, h + 1)
        ) and not in_class(v, class_h_ge(g, d, h + 1))
        ok &= all(
            in_class(v, class_e_ge(g, d, h, n)) for n in range(1, e + 1)
        ) and not in_class(v, class_e_ge(g, d, h, e + 1))
    checker.check(f'residue classes match the profile on {len(grid)} phases', ok)

    # 3. TREE
    print('3. the fire-leaf partition and the exact totals')
    tree_hi = v_max - 1 if args.control == 'omit-upper' else v_max
    tree = fire_leaves(
        v_min, tree_hi, split_automatic=args.control == 'split-automatic'
    )
    leaves = tree['leaves']
    if args.control == 'split-automatic':
        print('    [skip] class-comparison mismatch accounting disabled in this control')
    else:
        checker.check(
            'closed-form and lift-by-testing classes agree at every node',
            tree['mismatches'] == 0,
            f'{tree["mismatches"]} mismatches',
        )
    nonzero = [L for L in leaves if L['n'] > 0]
    checker.check(
        'all retained leaf classes are pairwise disjoint (no phase counted twice)',
        all(
            not any(
                (a['c'] - b['c']) % min(a['M'], b['M']) == 0 for b in leaves[i + 1 :]
            )
            for i, a in enumerate(leaves)
        ),
    )
    checker.check(
        'integer e_0 formula agrees with the rational definition on every leaf',
        all(
            e_threshold_by_definition(L['g'], L['d'], L['h']) == L['e0']
            for L in leaves
            if L['kind'] == 'e_tail'
        ),
    )
    checker.check(
        'depth-one count C_1 equals the recorded witness',
        tree['C1'] == C_1_RECORDED,
        f'{tree["C1"]}',
    )
    checker.check(
        'depth-two count C_2 equals the recorded witness',
        tree['C2'] == C_2_RECORDED,
        f'{tree["C2"]}',
    )
    flat = bounded_recount(v_min, v_max, bounds)
    checker.check(
        'bounded rectangular recount agrees with the adaptive construction',
        flat['partition_ok']
        and all(flat[key] == tree[key] for key in ('C1', 'C2', 'survivors')),
    )
    checker.check(
        'firing and surviving counts account for every band candidate',
        tree['C2'] + tree['survivors'] == n_20
        and flat['C2'] + flat['survivors'] == n_20,
        f'firing {tree["C2"]}, surviving {tree["survivors"]}, total {n_20}',
    )
    checker.check(
        'retained, occupied, and singleton cylinder counts match',
        len(leaves) == 3685
        and len(nonzero) == 1594
        and sum(L['n'] == 1 for L in leaves) == 260,
    )
    witness_ok = True
    witnesses = set()
    for leaf in nonzero:
        first = v_min + (leaf['c'] - v_min) % leaf['M']
        last = v_max - (v_max - leaf['c']) % leaf['M']
        witness_ok &= (last - first) // leaf['M'] + 1 == leaf['n']
        for v in (first, last):
            witnesses.add(v)
            p = word_profile(v, bounds['horizon'])
            witness_ok &= p == profile(v)
            if p is None:
                continue
            g, d, h, e = p
            witness_ok &= g == leaf['g'] and alpha2(g, d, h, e) > 1
            if leaf['kind'] == 'd_tail':
                witness_ok &= d >= leaf['d']
            else:
                witness_ok &= d == leaf['d'] and h == leaf['h'] and e >= leaf['e0']
    checker.check(
        f'first and last members of every occupied cylinder match direct odd-map walks ({len(witnesses)} phases)',
        witness_ok,
    )
    print(
        f'    C_1 = {tree["C1"]}, C_2 = {tree["C2"]}, survivors = {n_20 - tree["C2"]}'
    )
    print(
        f'    fire leaves: {len(leaves)} ({len(nonzero)} nonempty in the band), '
        f'nodes visited: {tree["nodes"]}, max modulus 2^{max(L["M"] for L in leaves).bit_length() - 1}'
    )

    # 4. BRUTE
    print('4. brute force against the tree on sub-intervals')
    block = 200_000 if args.quick else 1_000_000
    blocks = [
        (v_min, v_min + block - 1),
        (v_max - block + 1, v_max),
        (v_min + n_20 // 2, v_min + n_20 // 2 + block - 1),
    ]
    if not args.quick:
        blocks += [
            (v_min + n_20 // 5, v_min + n_20 // 5 + block - 1),
            (v_min + 4 * (n_20 // 5), v_min + 4 * (n_20 // 5) + block - 1),
        ]
    for lo, hi in blocks:
        b = brute(lo, hi)
        t = fire_leaves(lo, hi, split_automatic=args.control == 'split-automatic')
        checker.check(
            f'brute force equals tree on [{lo}, {hi}]',
            b == (t['C1'], t['C2']),
            f'brute {b} tree {(t["C1"], t["C2"])}',
        )

    # 5. THRESHOLD
    print('5. Lemma 5: the threshold H_2 holds on every candidate of the band')
    g_max, d_bound, e_bound = (bounds[key] for key in ('g_max', 'd_bound', 'e_bound'))
    checker.check(
        'exact band-wide bit bounds (g_max, d/h bound, e bound)',
        (g_max, d_bound, e_bound) == (39, 108, 172)
        and bounds['t1'] == 413186619708532335653827840410147
        and bounds['t1'] < 2**109
        and bounds['t3'] < 2**280,
        f'g_max={g_max} d_bound={d_bound} e_bound={e_bound}',
    )
    half = (k_cell - R) // 2
    worst = bounds['worst']
    checker.check(
        'D_2 + 2 E_2 <= (K - 20)/2 on every candidate, including both unbounded tails',
        worst <= half,
        f'worst {worst} vs {half}',
    )
    checker.check(
        'both crossings occur strictly before K',
        bounds['horizon'] == 168 and bounds['horizon'] < k_cell,
    )
    checker.check('(3/2)^2 > 2, so (3/2)^(K-20) > 2^((K-20)/2)', 9 > 8)
    parity = all(
        (
            (2 ** L['d'] - 1) * 2 ** (1 + L['g']) * 3 ** L['h']
            + 2 ** L['d'] * (2 ** L['e0'] - 1) * 2 ** (1 + L['g'] + L['h'])
        )
        % 2
        == 0
        and 3 ** (1 + L['g'] + L['h']) % 2 == 1
        for L in leaves
        if L['kind'] == 'e_tail'
    )
    checker.check('alpha_2 = 1 is impossible (even numerator, odd denominator)', parity)
    checker.check(
        'alpha_2 > 1 on every leaf at its threshold e_0 and alpha_1 > 1 on every d-tail',
        all(
            alpha2(L['g'], L['d'], L['h'], L['e0']) > 1
            for L in leaves
            if L['kind'] == 'e_tail'
        )
        and all(alpha1(L['g'], L['d']) > 1 for L in leaves if L['kind'] == 'd_tail'),
    )
    checker.check(
        'e_0 is the least firing e on every e-tail leaf',
        all(
            alpha2(L['g'], L['d'], L['h'], L['e0'] - 1) <= 1
            for L in leaves
            if L['kind'] == 'e_tail' and L['e0'] > 1
        ),
    )
    print(
        f'    g_max = {g_max}, d,h <= {d_bound}, e <= {e_bound}, worst D_2 + 2E_2 <= {worst}'
    )

    # 6. FORTY
    print('6. the forty-cylinder worked instance as a sub-family')
    forty = [
        L
        for L in leaves
        if L['kind'] == 'e_tail'
        and (L['g'], L['d']) in FORTY
        and L['h'] in FORTY[(L['g'], L['d'])]
    ]
    forty_count = sum(L['n'] for L in forty)
    checker.check(
        'forty cylinders appear as ten whole (g, d, h) leaves with e_0 = 1',
        len(forty) == 10 and all(L['e0'] == 1 for L in forty),
    )
    checker.check(
        'forty-family count equals the worked instance',
        forty_count == FORTY_RECORDED,
        f'{forty_count}',
    )
    forty_mass = sum(Fraction(1, L['M']) for L in forty)
    family_refinements = []
    for gd in FORTY:
        family = [L for L in forty if (L['g'], L['d']) == gd]
        period = max(L['M'] for L in family)
        family_refinements.append(sum(period // L['M'] for L in family))
    checker.check(
        'ten cylinders have mass 327/1024 and refine to (7,1,31,1) classes by family',
        forty_mass == Fraction(327, 1024)
        and family_refinements == [7, 1, 31, 1]
        and sum(2**11 // L['M'] for L in forty) == 654,
    )
    checker.check(
        'forty-family endpoint discrepancy is below the ten-cylinder bound',
        abs(forty_count - n_20 * forty_mass) < len(forty),
    )
    print(
        f'    forty-family = {forty_count}; share of C_2 = {truncated(Fraction(forty_count, tree["C2"]), 6)}..., '
        f'share of C_2 - C_1 = {truncated(Fraction(forty_count, tree["C2"] - tree["C1"]), 6)}...'
    )

    # 7. IDENTITY
    print('7. depth-two identity and certificate on small cells (own word-based code)')
    cell = small_cell_leg()
    checker.check(
        f'word-based P_2 equals the closed form on {cell["seen"]} instances',
        cell['closed'],
    )
    checker.check(
        'displacement identity P_2 - N q^r = 2^K((3/2)^(K-r)(alpha_2 - 1) - (beta_2 - q^r))',
        cell['ident'],
    )
    checker.check('P_2 never exceeds the full excess S(w) - N', cell['bounded'])
    checker.check(
        'alpha_2 > 1 with H_2 implies P_2 > N q^r on every instance', cell['certified']
    )
    checker.check(
        'small cells exhibit alpha_2 > 1 with a failing threshold and no kill',
        cell['threshold_fail'] > 0,
        f'{cell["threshold_fail"]}',
    )
    checker.check(
        f'band membership gives x Delta - N <= N q^r on {cell["band_seen"]} real-cell candidates',
        cell['band_ok'] and cell['band_seen'] > 0,
    )
    print(
        f'    algebra instances: {cell["seen"]}; alpha-only reading fails on {cell["threshold_fail"]} of them'
    )

    # 8. HAAR
    print('8. Haar column: capped partial sum shat_2 (comparison only)')
    haar_cutoff = ((K_CELL - R) // 2 - 2) // 6
    checker.check(
        'Haar cutoff G supplies the stated uniform threshold box',
        haar_cutoff == 17136018239449883019
        and 6 * haar_cutoff + 2 <= (K_CELL - R) // 2,
    )
    s2 = shat_2(G_CAP, H_CAP)
    lo_b, hi_b = s2 + Fraction(1, 2**95), s2 + Fraction(1, 2**91) + Fraction(1, 2**140)
    checker.check(
        "this program's shat_2 bracket reproduces L620's truncated display",
        truncated(lo_b, 15) == SIGMA_2_DISPLAY
        and truncated(hi_b, 15) == SIGMA_2_DISPLAY,
        f'{truncated(lo_b, 18)} .. {truncated(hi_b, 18)}',
    )
    haar_c2_lo, haar_c2_hi = n_20 * (1 - hi_b), n_20 * (1 - lo_b)
    mass = sum(Fraction(1, L['M']) for L in leaves)
    checker.check(
        'the Haar alpha-test prediction exceeds C_2 by strictly between 9 and 10',
        tree['C2'] + 9 < haar_c2_lo <= haar_c2_hi < tree['C2'] + 10,
    )
    print(
        f'    shat_2 = {truncated(s2, 18)}...; '
        f'N_20 (1 - sigma_2) truncates to {truncated(haar_c2_lo, 3)}...; '
        f'C_2 = {tree["C2"]}'
    )
    print(
        f'    Haar mass of all retained alpha-test cylinders = {truncated(mass, 15)}...; '
        f'sum |n_L - N_20/M_L| = {truncated(sum(abs(L["n"] - Fraction(n_20, L["M"])) for L in leaves), 3)}...'
    )

    print(f'finite_band_depth2 checks completed in {time.monotonic() - started:.2f}s')
    sys.exit(checker.finish())


if __name__ == '__main__':
    main()
