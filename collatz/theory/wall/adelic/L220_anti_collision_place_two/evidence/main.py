#!/usr/bin/env python3
"""Evidence for L220 (perfect anti-collision at the place 2).

What this checks
----------------
1. Theorem AC exhaustively on whole strata, all pairs:
   v2(C(V) - C(W)) equals the first index at which V and W differ
   (= the agreement length of the periodizations) and is <= A - 1,
   on (9, 4) and (10, 6) (quick and full) and (12, 7) (full only);
   plus seeded big-A spot pairs (A = 200): flipping a 0 and a 1 of
   a random word at controlled positions moves C by exactly the
   predicted valuation.
2. Per-stratum injectivity and the exact second moment: on each
   stratum above, the residues C(V) mod 2^A are pairwise distinct
   (zero collisions), so the number of equal-residue ordered pairs
   is exactly N — the Parseval surrogate sum_r f(r)^2 = N pinning
   the L2 mass of the exponential sum at 2^A N.
3. The W1_2 display (scope corollary) on seeded samples: for random
   24-letter words and random integers n, both twins, D =
   (2^A - 3^k) n - d C(V) != 0 has v2(D) = agreement length of
   W(n) with V^infinity and |D| >= 2^{v2(D)} (agreement computed by
   iterating the map, exact integers).
4. The integrality-distance census at (A, k) = (24, 15) against the
   window [1, 4095], all C(24,15) = 1,307,504 words, exhaustive
   (full mode): the run-strata sizes are exactly (10, 630, 10920,
   76440, 252252, 420420, 360360, 154440, 30030, 2002) for m = 1..10
   one-runs; P(ell_max >= 13 | m) rounded to 4 decimals is exactly
   (0.0000, 0.3556, 0.4595, 0.4889, 0.5013, 0.5015, 0.5020, 0.5055,
   0.5042, 0.5594) — the bulk 4 <= m <= 9 within [0.4889, 0.5055]
   of the 0.5 null, m <= 3 low AND m = 10 high; the depth histogram
   has 327,708 words at t = 1 (null 326,876) and 173 at t = 12
   (null 160), with records to t = 21; and the bijection
   cross-check — words with full-period residue in the window vs
   window integers with 15-ones words — returns 330 = 330. Quick
   mode runs the same census structurally at (16, 10) against
   [1, 255] with internally recomputed combinatorial nulls (strata
   sizes C(k-1, m-1) C(A-k+1, m), total C(A, k), decision-free
   floor ell_max >= b - 1, bijection equality).

Exact integer arithmetic only (the 4-decimal comparisons are exact
integer rounding); no floats. Deterministic. Exit 0 iff all pass.

Runtime: ~0.1 s (--quick), ~2 s (default = full; the cost is the
exhaustive 1,307,504-word census of leg 4).
"""

import random
import sys
from itertools import combinations
from math import comb

from tools import Checker, evidence_parser
from tools.core.dyadic import v2

# ---------------------------------------------------------------- frame


def step(y, d):
    """One signed shortcut step T_d on an integer (any sign)."""
    return y // 2 if y % 2 == 0 else (3 * y + d) // 2


def C_of(V):
    """C(V) = sum_i v_i 3^{sigma_i} 2^i (append recursion)."""
    c = 0
    for i, v in enumerate(V):
        if v:
            c = 3 * c + (1 << i)
    return c


def first_diff(V, W):
    """First index where V, W differ = ell(V^inf, W^inf) for V != W."""
    for j, (a, b) in enumerate(zip(V, W)):
        if a != b:
            return j
    return len(V)


def agreement(y, V, d, cap):
    """Letters of agreement of W(y) with V^infinity, capped at cap."""
    A = len(V)
    for i in range(cap):
        if y % 2 != V[i % A]:
            return i
        y = step(y, d)
    return cap


def stratum(A, k):
    """All words of length A with k ones, as bit tuples."""
    for ones in combinations(range(A), k):
        word = [0] * A
        for i in ones:
            word[i] = 1
        yield tuple(word)


# ------------------------------------- legs 1 + 2: AC + second moment


def check_ac_strata(checker, full):
    """All pairs of whole strata: the valuation IS the word split."""
    cells = [(9, 4), (10, 6)] + ([(12, 7)] if full else [])
    ok = True
    pairs = 0
    for A, k in cells:
        words = list(stratum(A, k))
        Cs = [C_of(V) for V in words]
        for a in range(len(words)):
            for b in range(a + 1, len(words)):
                ell = first_diff(words[a], words[b])
                ok &= v2(Cs[a] - Cs[b]) == ell <= A - 1
                pairs += 1
        # injectivity mod 2^A + exact second moment (Parseval surrogate)
        residues = [c % (1 << A) for c in Cs]
        ok &= len(set(residues)) == len(words)
        counts = {}
        for r in residues:
            counts[r] = counts.get(r, 0) + 1
        ok &= sum(f * f for f in counts.values()) == len(words)
    # seeded big-A spot pairs: swap a 1 and a 0, first change at min pos
    rng = random.Random(20260723)
    A = 200
    for _ in range(40 if full else 10):
        V = [rng.randint(0, 1) for _ in range(A)]
        ones = [i for i in range(A) if V[i]]
        zeros = [i for i in range(A) if not V[i]]
        i1, i0 = rng.choice(ones), rng.choice(zeros)
        W = list(V)
        W[i1], W[i0] = 0, 1
        ok &= v2(C_of(tuple(V)) - C_of(tuple(W))) == min(i1, i0)
        pairs += 1
    checker.check(
        f'Theorem AC: v2(C(V) - C(W)) = word split index <= A - 1 on '
        f'all pairs of strata {cells} + seeded A = 200 swaps '
        f'({pairs} pairs); per-stratum injectivity mod 2^A and exact '
        f'second moment sum f^2 = N', ok)


# ----------------------------------------------- leg 3: W1_2 display


def check_w12(checker, full):
    """Scope corollary: v2(D) = agreement, |D| >= 2^agreement."""
    rng = random.Random(20260724)
    ok = True
    n_samples = 400 if full else 100
    for _ in range(n_samples):
        A = 24
        V = tuple(rng.randint(0, 1) for _ in range(A))
        C, k = C_of(V), sum(V)
        Delta = (1 << A) - 3 ** k
        d = rng.choice((1, -1))
        n = rng.randint(-10 ** 6, 10 ** 6)
        D = Delta * n - d * C
        if D == 0:
            continue
        ell = v2(D)
        ok &= agreement(n, V, d, ell + 1) == ell
        ok &= abs(D) >= 1 << ell
    checker.check(
        f'W1_2 display: v2(D) = agreement length and |D| >= '
        f'2^agreement on {n_samples} seeded (V, n, d) samples '
        f'(A = 24, |n| <= 10^6)', ok)


# ---------------------------------------------------- leg 4: the census


def census(A, k, b, prec):
    """Exhaustive stratum census against the window [1, 2^b - 1].

    Returns (total, strata sizes by m, ge13-equivalent counts by m
    at threshold b + 1, depth histogram {t: count}, words with
    full-period residue in window, window integers with k-ones word).
    """
    Delta = (1 << A) - 3 ** k
    Mod = 1 << prec
    invD = pow(Delta, -1, Mod)
    win = (1 << b) - 1
    pow3 = [3 ** i for i in range(k + 1)]
    tot_m, deep_m, hist = {}, {}, {}
    in_window = 0
    for ones in combinations(range(A), k):
        C = 0
        ones_after = 0
        for i in reversed(ones):
            C += pow3[ones_after] << i
            ones_after += 1
        x = (C * invD) % Mod          # x_{+1}(V) mod 2^prec
        low = x & win
        if low == 0:
            lmax = b - 1
        else:
            lmax = b + v2((x >> b) | (1 << (prec - b)))
        m = 1 + sum(1 for j in range(k - 1) if ones[j + 1] > ones[j] + 1)
        tot_m[m] = tot_m.get(m, 0) + 1
        if lmax >= b + 1:
            deep_m[m] = deep_m.get(m, 0) + 1
        hist[lmax - b] = hist.get(lmax - b, 0) + 1
        r_full = x & ((1 << A) - 1)
        if 0 < r_full <= win:
            in_window += 1
    rhs = 0
    for n in range(1, win + 1):
        y, w_ones = n, 0
        for _ in range(A):
            w_ones += y % 2
            y = step(y, 1)
        rhs += w_ones == k
    return tot_m, deep_m, hist, in_window, rhs


def round4(num, den):
    """Round num/den to 4 decimals, as an integer count of 1e-4."""
    return (num * 10 ** 4 * 2 + den) // (2 * den)


def check_census(checker, full):
    """Leg 4: the (24,15) census (full) / (16,10) structural (quick)."""
    if full:
        A, k, b = 24, 15, 12
        tot_m, deep_m, hist, in_win, rhs = census(A, k, b, 40)
        sizes = (10, 630, 10920, 76440, 252252, 420420, 360360,
                 154440, 30030, 2002)
        probs = (0, 3556, 4595, 4889, 5013, 5015, 5020, 5055, 5042,
                 5594)
        ok = tuple(tot_m[m] for m in range(1, 11)) == sizes
        ok &= all(round4(deep_m.get(m, 0), tot_m[m]) == probs[m - 1]
                  for m in range(1, 11))
        ok &= hist.get(1, 0) == 327708 and hist.get(12, 0) == 173
        ok &= max(hist) == 21
        ok &= in_win == rhs == 330
        label = (f'census (24, 15) vs [1, 4095], all '
                 f'{sum(tot_m.values())} words: strata sizes exact, '
                 f'P(ell_max >= 13 | m) matches the corrected table '
                 f'to 4 decimals (bulk at the 0.5 null, m <= 3 low, '
                 f'm = 10 high), t = 1 count 327708 / t = 12 count '
                 f'173 / records to t = 21, bijection 330 = 330')
    else:
        A, k, b = 16, 10, 8
        tot_m, deep_m, hist, in_win, rhs = census(A, k, b, 32)
        ok = sum(tot_m.values()) == comb(A, k)
        ok &= all(tot_m[m] == comb(k - 1, m - 1) * comb(A - k + 1, m)
                  for m in tot_m)
        ok &= min(hist) >= -1          # decision-free floor b - 1
        ok &= in_win == rhs            # bijection cross-check
        label = (f'census (16, 10) vs [1, 255], all '
                 f'{sum(tot_m.values())} words: strata sizes match '
                 f'C(k-1, m-1) C(A-k+1, m), ell_max >= b - 1 '
                 f'everywhere, bijection {in_win} = {rhs}')
    checker.check(label, ok)


# --------------------------------------------------------------- main


def main():
    arguments = evidence_parser(
        'Verify L220: perfect anti-collision at the place 2 (the '
        'valuation of C-differences is the word split), per-stratum '
        'injectivity with the exact second moment, the W1_2 scope '
        'corollary, and the (24, 15) integrality-distance census, in '
        'exact arithmetic.').parse_args()
    full = not arguments.quick
    checker = Checker()
    check_ac_strata(checker, full)
    check_w12(checker, full)
    check_census(checker, full)
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
