#!/usr/bin/env python3
"""Evidence for L298 (the floor word).

What this checks (exact integer arithmetic in every verdict path;
q = 3, T(x) = (3x+1)/2 for odd x, x/2 for even x):

1. WD0 collapse in vivo: on every realized segment of a fresh orbit
   battery (four convergent seeds, windowed to points >= 41), the
   word-derived profile (v, D3, pd at every offset) equals the
   orbit-computed truth, offset by offset; a perturbed-recursion
   control fails as it must.
2. WD1 uniqueness, dual method: an exhaustive position-set
   enumeration and an independent run-placement backtracking agree,
   and both leave exactly W*(O) at ramp-tight cells -- brute force
   at the tight cells up to O = 13 (quick) plus the full
   C(26,17) = 3,124,550-word brute at (17, 27) and the
   C(29,19) = 10,015,005-word full-wall brute at (19, 30) (full
   mode; run-once-recorded in output/); uniqueness under the ramp
   set alone at every odd O in 1..29.
3. The funded tight ladder, exact: dead at EVERY odd O <= 15, alive
   at O = 17..23, slope certificate 15376 > 13448 (upward closure).
4. WD2 threading at the ladder cells (17,27), (19,30), (21,33),
   (23,36): D3 values 1/4/{3,6}, start coast closes, first pd at
   offset 2 with v = 1, gaps in {1,2}, quanta in {1,5}, telescope
   Sum Q = 2N exact, pd-saturation.
5. WD3 census (N <= 45 loud): alive cells exactly the tight ladder
   plus {(22,35), (24,38), (26,41), (27,43), (28,44)}; floor
   (17,27); tight counts all 1; branching opens at (22,35) = 12;
   slack-1 counts 12/13/14/15 (arithmetic in O); (27,43) = 117.

Runtime: --quick ~1 s; full (default) ~2 min (the two big brutes).
"""

import sys
from itertools import combinations

from tools import Checker, evidence_parser, v2

arguments = evidence_parser(
    'Verify L298 (the floor word): profile collapse, tight-cell '
    'uniqueness, wall threading, and the multiplicity census.'
).parse_args()
checker = Checker()


def t_map(x):
    return (3 * x + 1) // 2 if x % 2 else x // 2


def v(x):
    """v(x) = v_2(x + 1)."""
    return v2(x + 1) if (x + 1) % 2 == 0 else 0


def d3(x):
    """D3(x) = max_k (3 v_2(x_k+1) - 2k), certified stopping (the
    majorant argument of the d1 engine stratum's evaluator)."""
    best = 3 * v(x)
    point, majorant_scale, k = x, x + 1, 0
    while True:
        k += 1
        point = t_map(point)
        majorant_scale *= 3
        term = 3 * v(point) - 2 * k
        if term > best:
            best = term
        if 3 * majorant_scale.bit_length() - 5 * k <= best:
            return best
        if k > 100000:
            raise RuntimeError(f'D3 evaluator cap reached at x = {x}')


# ----------------------------------------------------------------------
# the word side: profile collapse, constraint sets, enumerators
# ----------------------------------------------------------------------

def word_profile(w):
    """WD0: (vv, D, pd) of a segment with interior word w (0/1 list
    on offsets 1..N-1); vv/D on offsets 0..N, pd = offsets with
    D = 3 vv. The backward recursion starts from 0 at the end coast."""
    n_steps = len(w) + 1
    vv = [0] * (n_steps + 1)
    i = 0
    while i < len(w):
        if w[i] == 1:
            a = i
            while i < len(w) and w[i] == 1:
                i += 1
            run_length = i - a               # entry depth L, descending
            for j in range(run_length):
                vv[a + 1 + j] = run_length - j
        else:
            i += 1
    depth = [0] * (n_steps + 1)              # end coast: D3 = 0
    for j in range(n_steps - 1, -1, -1):
        depth[j] = max(3 * vv[j], depth[j + 1] - 2)
    pd = [j for j in range(n_steps + 1) if depth[j] == 3 * vv[j]]
    return vv, depth, pd


def run_list(w):
    """maximal 1-runs as (entry offset k, length L), 1-based offsets."""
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


def ramp_ok(w):
    """the M = 2 ramp constraint set: offset-1 even; maximal 1-runs
    <= 2; every run entry (k, L) has 3L <= 2k."""
    if w and w[0] == 1:
        return False
    return all(L <= 2 and 3 * L <= 2 * k for k, L in run_list(w))


def full_ok(w):
    """ramp set + the WD0-collapsed committed walls: start coast
    closes (D[0] = 0); no interior coast; first-pd pin
    v = floor(2k/3); pd-gaps <= 3; hop quanta >= 0 with telescope
    Sum Q = 2N (identities under WD0, verified anyway)."""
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
    if any(b - a > 3 for a, b in zip(pd, pd[1:])):
        return False
    quanta = [2 * (b - a) - 3 * (vv[b] - vv[a]) for a, b in zip(pd, pd[1:])]
    return min(quanta) >= 0 and sum(quanta) == 2 * n_steps


def wstar(odd_count):
    """W*(O) = 0 1 (011)^((O-1)/2), odd O >= 1."""
    return [0, 1] + [0, 1, 1] * ((odd_count - 1) // 2)


def funded_cell(odd_count, n_steps):
    """FR1(b) cell arithmetic, exact."""
    return 41 ** odd_count * (1 << n_steps) <= 124 ** odd_count


def brute_words(odd_count, n_steps, pred):
    """exhaustive position-set enumeration over C(N-1, O)."""
    m = n_steps - 1
    out = []
    for ones in combinations(range(m), odd_count):
        w = [0] * m
        for i in ones:
            w[i] = 1
        if pred(w):
            out.append(tuple(w))
    return out


def max_odds(cap):
    """capacity of cap consecutive offsets under the runs <= 2
    grammar (pattern (110)^*)."""
    return 2 * (cap // 3) + min(cap % 3, 2)


def structured_words(odd_count, n_steps, pred):
    """independent method: backtracking over run placements (lengths
    1 or 2, separated by an even, entry cone 3L <= 2k), capacity
    pruned; disjoint code path from brute_words."""
    m = n_steps - 1
    out = []

    def place(pos, left, acc):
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
                if run_length <= left and pos + run_length - 1 <= m \
                        and 3 * run_length <= 2 * pos:
                    place(pos + run_length + 1, left - run_length,
                          acc + [(pos, run_length)])

    place(1, odd_count, [])
    return out


# ----------------------------------------------------------------------
# 1. WD0 collapse in vivo, on this file's own battery
# ----------------------------------------------------------------------

def battery():
    """fresh deterministic battery: T-orbits of four convergent
    seeds, windowed to the prefix with all points >= 41."""
    windows = []
    for seed in (27, 703, 26623, 9663):
        xs = [seed]
        while xs[-1] != 1 and len(xs) < 2000:
            xs.append(t_map(xs[-1]))
        top = next(k for k, x in enumerate(xs) if x < 41) - 1
        windows.append((xs, top))
    return windows


def wd0_block():
    n_segments = n_offsets = 0
    ok = ok_control = True
    for xs, top in battery():
        coasts = [k for k in range(top + 1) if d3(xs[k]) == 0]
        for s, e in zip(coasts, coasts[1:]):
            wseg = [xs[j] % 2 for j in range(s + 1, e)]
            vv, depth, pd = word_profile(wseg)
            pdset = set(pd)
            for j in range(s, e + 1):
                if v(xs[j]) != vv[j - s] or d3(xs[j]) != depth[j - s]:
                    ok = False
                if ((j - s) in pdset) != (d3(xs[j]) == 3 * v(xs[j])):
                    ok = False
                n_offsets += 1
            n_segments += 1
            # control: the perturbed recursion max(3v, D - 1) must
            # break somewhere on a segment with a nonempty interior
            if e - s >= 2:
                bad = [0] * (e - s + 1)
                for j in range(e - s - 1, -1, -1):
                    bad[j] = max(3 * vv[j], bad[j + 1] - 1)
                if bad == depth:
                    ok_control = False
    checker.check(
        'WD0 collapse == orbit truth on every realized segment '
        f'({n_segments} segments, {n_offsets} offsets; v, D3, pd all '
        'exact; perturbed-recursion control breaks)',
        ok and ok_control and n_segments == 27 and n_offsets == 302)


# ----------------------------------------------------------------------
# 2./3. WD1 uniqueness (dual method) + the funded ladder boundary
# ----------------------------------------------------------------------

def wd1_block():
    # uniqueness under the ramp set alone, every odd O in 1..29
    checker.check(
        'WD1 tight-cell uniqueness at every odd O in 1..29 (ramp set '
        'alone, funding unused; structured enumeration)',
        all(structured_words(O, (3 * O + 3) // 2, ramp_ok)
            == [tuple(wstar(O))] for O in range(1, 30, 2)))
    # dual-method agreement: brute == structured at tight cells
    # within the quick brute fence (full mode extends to (17, 27))
    ok_dual = True
    for odd_count in (5, 9, 13):
        n_steps = (3 * odd_count + 3) // 2
        for pred in (ramp_ok, full_ok):
            ok_dual &= brute_words(odd_count, n_steps, pred) \
                == structured_words(odd_count, n_steps, pred)
    checker.check(
        'WD1 dual method: brute == structured at the tight cells '
        'O = 5, 9, 13 (both constraint sets; disjoint code paths)',
        ok_dual)
    if not arguments.quick:
        w17 = tuple(wstar(17))
        brute_ramp = brute_words(17, 27, ramp_ok)
        brute_full = brute_words(17, 27, full_ok)
        checker.check(
            'WD1 full brute at (17, 27): ramp-set survivors of '
            f'C(26, 17) = 3,124,550 words == {{W*(17)}} '
            f'({len(brute_ramp)} survivor(s))',
            brute_ramp == [w17])
        checker.check(
            'WD1 full brute at (17, 27): full-wall survivors == '
            f'{{W*(17)}} ({len(brute_full)} survivor(s))',
            brute_full == [w17])
        checker.check(
            'WD1 structured == brute at (17, 27), both sets',
            structured_words(17, 27, ramp_ok) == brute_ramp
            and structured_words(17, 27, full_ok) == brute_full)
        brute_19 = brute_words(19, 30, full_ok)
        checker.check(
            'WD1 full brute at (19, 30): full-wall survivors of '
            f'C(29, 19) = 10,015,005 words == {{W*(19)}} '
            f'({len(brute_19)} survivor(s))',
            brute_19 == [tuple(wstar(19))])
    # the funded tight ladder, exact boundary + slope certificate
    checker.check(
        'funded tight ladder: DEAD at every odd O <= 15, ALIVE at '
        'O = 17..23 (124^O vs 41^O 2^((3O+3)/2) exact); slope '
        'certificate 15376 > 13448 (upward closure)',
        all(not funded_cell(O, (3 * O + 3) // 2)
            for O in range(1, 16, 2))
        and all(funded_cell(O, (3 * O + 3) // 2)
                for O in (17, 19, 21, 23))
        and 124 ** 2 > 41 ** 2 * 2 ** 3)


# ----------------------------------------------------------------------
# 4. WD2 threading, exact values at the ladder cells
# ----------------------------------------------------------------------

def wd2_block():
    ok = True
    for odd_count in (17, 19, 21, 23):
        n_steps = (3 * odd_count + 3) // 2
        w = wstar(odd_count)
        vv, depth, pd = word_profile(w)
        inner = [j for j in pd if 0 < j < n_steps]
        gaps = [b - a for a, b in zip(pd, pd[1:])]
        quanta = [2 * (b - a) - 3 * (vv[b] - vv[a])
                  for a, b in zip(pd, pd[1:])]
        ok &= (depth[0] == 0
               and all(depth[j] > 0 for j in range(1, n_steps))
               and depth[1] == 1
               and bool(inner) and inner[0] == 2 and vv[2] == 1
               and max(vv[j] for j in pd) <= 2
               and set(gaps) <= {1, 2} and set(quanta) <= {1, 5}
               and min(quanta) >= 0 and sum(quanta) == 2 * n_steps
               and all(j in pd for j in range(1, n_steps)
                       if w[j - 1] == 1))
    checker.check(
        'WD2 W*(O) threads every wall at (17,27), (19,30), (21,33), '
        '(23,36): D3(1) = 1, start coast closes, first pd at offset '
        '2 with v = 1, gaps in {1,2}, quanta in {1,5}, telescope '
        'Sum Q = 2N exact, pd-saturated', ok)


# ----------------------------------------------------------------------
# 5. WD3 census (N <= 45 loud)
# ----------------------------------------------------------------------

def wd3_block():
    cap = 45
    alive = [(O, N) for N in range(2, cap + 1)
             for O in range(0, (2 * N - 3) // 3 + 1)
             if funded_cell(O, N)]
    tight = [(O, N) for (O, N) in alive if 3 * O == 2 * N - 3]
    nontight = [(O, N) for (O, N) in alive if 3 * O < 2 * N - 3]
    counts = {cell: len(structured_words(cell[0], cell[1], full_ok))
              for cell in alive}
    checker.check(
        'WD3 census alive cells (N <= 45 loud): tight ladder '
        '(17,27)..(29,45) plus non-tight (22,35), (24,38), (26,41), '
        '(27,43), (28,44); floor == (17, 27)',
        tight == [(17, 27), (19, 30), (21, 33), (23, 36), (25, 39),
                  (27, 42), (29, 45)]
        and nontight == [(22, 35), (24, 38), (26, 41), (27, 43),
                         (28, 44)]
        and min(alive, key=lambda c: (c[1], c[0])) == (17, 27))
    checker.check(
        'WD3 census: every tight cell counts EXACTLY ONE full-wall '
        'word; branching first opens at (22, 35) with 12 words',
        all(counts[c] == 1 for c in tight) and counts[(22, 35)] == 12)
    checker.check(
        'WD3 census: slack-1 counts 12/13/14/15 (arithmetic in O); '
        'first slack-2 cell (27, 43) jumps to 117',
        [counts[c] for c in ((22, 35), (24, 38), (26, 41), (28, 44))]
        == [12, 13, 14, 15] and counts[(27, 43)] == 117)
    print(f'[data] WD3 full-wall word counts on alive cells '
          f'(N <= {cap}): {sorted(counts.items())}')


wd0_block()
wd1_block()
wd2_block()
wd3_block()
sys.exit(checker.finish())
