#!/usr/bin/env python3
"""Evidence for L219 (the halo law).

What this checks
----------------
1. Theorem H exhaustively: both twins d in {+1, -1}, every word V of
   length A <= 8 (quick: 6), every integer y with |y| <= 40:
   v2(Delta(V) y - d C(V)) equals the agreement length of y's actual
   parity itinerary with V^infinity, in exact integers — the
   itinerary agrees for exactly v2 letters and departs at the next.
   The infinite case is handled by exact vanishing (D == 0 iff y is
   the fixed point x_d(V), whose itinerary then matches V
   cyclically), never by a cap.
2. Lemma R (residue normal form): V -> -d C(V) 3^{-k} mod 2^A is a
   bijection from all 2^A words onto Z/2^A, exhaustively for
   A <= 12 (quick: 10), both twins; and the class realizes the
   prefix — for A <= 6 (quick: 5), the two smallest nonnegative
   integers of each class have parity itineraries beginning with V.
3. Lemma F (realization): the rotation identity 2 C(rho V) = C(V)
   (v_0 = 0) / 2 C(rho V) = 3 C(V) + Delta(V) (v_0 = 1) exactly for
   every word A <= 12; and dynamically, the parity itinerary of
   x_d(V) (computed mod 2^{3A + 32}) equals V^infinity for 3A
   letters, both twins, every word A <= 8 (quick: 6).
4. The window-distance formula (walled door): on windows
   [1, 2^b - 1], ell_max(V) = b - 1 if x mod 2^b = 0, else b +
   (zero-run of bits of x from bit b), infinite exactly when x is a
   window integer (a cycle element). Verified against the direct
   maximum over the whole window: b = 12 with 200 seeded random
   24-letter words plus crafted zero-class and cycle-word cases
   (quick: b = 8, 60 words of length 16).
5. Proposition O witnesses (walled door): for s = 7..12, the window
   pairs {17} vs {17 + 2^s} (d = -1, V = 17's 11-letter word) and
   {1} vs {1 + 2^s} (d = +1, V = (1, 0)) have identical depth-s
   halo data — same residue mod 2^s, same truncated agreement —
   with opposite cycle truth (17 and 1 close exact orbits in A
   steps; the shifted points have agreement exactly s, hence are
   not fixed points). Fixed-point integrality is exact: C(V17) =
   2363 = 17 * 139, Delta(V17) = -139, x = 17.
6. O2 wild-prime legs (open door): the p = 5 counterexample exact —
   at (K, N) = (4, 7), pointed words (0,1,4,5) and (0,1,3,4) have
   identical run multisets and S_w = 125 = 5^3 vs 85 = 5 * 17; and
   the sweep: for every wild prime p <= 59 (quick: p <= 13), some
   same-cell pointed-word pair with identical run multisets and
   different v_p(S_w) exists within K <= 8, N <= 2K + 1 (witnesses
   re-derived from scratch, exact arithmetic).

Exact integer arithmetic only; no floats. Deterministic.
Exit 0 iff all checks pass.

Runtime: ~0.1 s (--quick), ~0.3 s (default = full; the cost is the
direct window maxima of leg 4 and the exhaustive legs 1 and 6).
"""

from __future__ import annotations

import random
import sys
from itertools import combinations, product
from typing import Any

from tools import Checker, evidence_parser
from tools.core.dyadic import v2, vp

# ---------------------------------------------------------------- frame


def step(y: Any, d: Any) -> Any:
    """One signed shortcut step T_d on an integer (any sign)."""
    return y // 2 if y % 2 == 0 else (3 * y + d) // 2


def C_of(V: Any) -> Any:
    """C(V) = sum_i v_i 3^{sigma_i} 2^i via the append recursion."""
    c = 0
    for i, v in enumerate(V):
        if v:
            c = 3 * c + (1 << i)  # append raises prior sigmas, adds 2^i
        # appending a 0 to the FRONT view is handled by the closed loop
    return c


def C_closed(V: Any) -> Any:
    """C(V) by the closed form (independent cross-check)."""
    return sum(V[i] * 3 ** sum(V[i + 1 :]) * (1 << i) for i in range(len(V)))


def agreement(y: Any, V: Any, d: Any, cap: Any) -> Any:
    """Letters of agreement of W(y) with V^infinity, capped at cap."""
    A = len(V)
    for i in range(cap):
        if y % 2 != V[i % A]:
            return i
        y = step(y, d)
    return cap


# ------------------------------------------------------- leg 1: Theorem H


def check_theorem_h(checker: Checker, a_max: Any) -> None:
    """Both twins, all words A <= a_max, all |y| <= 40: H exact."""
    tested = 0
    ok = True
    for A in range(1, a_max + 1):
        for V in product((0, 1), repeat=A):
            C = C_of(V)
            if not (C_closed(V) == C):
                raise AssertionError('check failed: C == C_closed(V)')
            Delta = (1 << A) - 3 ** sum(V)
            for d in (1, -1):
                for y in range(-40, 41):
                    D = Delta * y - d * C
                    if D == 0:
                        # infinite side: itinerary must match V cyclically
                        ok &= agreement(y, V, d, 8 * A) == 8 * A
                    else:
                        ell = v2(D)
                        ok &= agreement(y, V, d, ell + 1) == ell
                    tested += 1
    checker.check(
        f'Theorem H exhaustive: v2(Delta y - d C) = agreement length, '
        f'both twins, A <= {a_max}, |y| <= 40 ({tested} triples)',
        ok,
    )


# ------------------------------------------------ leg 2: residue normal form


def check_lemma_r(checker: Checker, a_max: Any, a_prefix: Any) -> None:
    """Bijectivity of V -> -d C 3^{-k} mod 2^A; prefix realization."""
    ok_bij = True
    for A in range(1, a_max + 1):
        Mod = 1 << A
        for d in (1, -1):
            images = {
                (-d * C_of(V) * pow(3, -sum(V), Mod)) % Mod
                for V in product((0, 1), repeat=A)
            }
            ok_bij &= len(images) == Mod
    ok_pre = True
    for A in range(1, a_prefix + 1):
        Mod = 1 << A
        for V in product((0, 1), repeat=A):
            for d in (1, -1):
                r = (-d * C_of(V) * pow(3, -sum(V), Mod)) % Mod
                for y in (r, r + Mod):  # two class representatives
                    ok_pre &= agreement(y, V, d, A) == A
    checker.check(
        f'Lemma R: word -> residue mod 2^A bijective (A <= {a_max}, '
        f'both twins); classes realize their prefix (A <= {a_prefix})',
        ok_bij and ok_pre,
    )


# ------------------------------------------------------ leg 3: realization


def check_lemma_f(checker: Checker, a_max: Any) -> None:
    """Rotation identity exact (A <= 12); itinerary of x_d(V) = V^inf."""
    ok_rot = True
    for A in range(1, 13):
        for V in product((0, 1), repeat=A):
            C = C_of(V)
            Delta = (1 << A) - 3 ** sum(V)
            rho = V[1:] + V[:1]
            if V[0] == 0:
                ok_rot &= 2 * C_of(rho) == C
            else:
                ok_rot &= 2 * C_of(rho) == 3 * C + Delta
    ok_dyn = True
    for A in range(1, a_max + 1):
        prec = 3 * A + 32
        Mod = 1 << prec
        for V in product((0, 1), repeat=A):
            C = C_of(V)
            for d in (1, -1):
                x = (d * C * pow((1 << A) - 3 ** sum(V), -1, Mod)) % Mod
                for i in range(3 * A):  # precision loss: 1 bit per step
                    ok_dyn &= x % 2 == V[i % A]
                    x = x // 2 if x % 2 == 0 else (3 * x + d) // 2
    checker.check(
        f'Lemma F: rotation identity exact (all words A <= 12); parity '
        f'itinerary of x_d(V) is V^infinity to 3A letters '
        f'(A <= {a_max}, both twins)',
        ok_rot and ok_dyn,
    )


# --------------------------------------- leg 4: window-distance formula


def ell_max_direct(V: Any, d: Any, b: Any) -> Any:
    """max_n in [1, 2^b - 1] of v2(Delta n - d C); None = infinite."""
    C, A = C_of(V), len(V)
    Delta = (1 << A) - 3 ** sum(V)
    best = -1
    for n in range(1, 1 << b):
        D = Delta * n - d * C
        if D == 0:
            return None
        best = max(best, v2(D))
    return best


def ell_max_formula(V: Any, d: Any, b: Any, prec_bits: Any) -> Any:
    """Zero-run formula from the bits of x = x_d(V); None = infinite."""
    C, A = C_of(V), len(V)
    Mod = 1 << prec_bits
    x = (d * C * pow((1 << A) - 3 ** sum(V), -1, Mod)) % Mod
    r_b = x & ((1 << b) - 1)
    if r_b == 0:
        return b - 1
    hi = x >> b
    if hi == 0:
        return None  # x = r_b is a window integer: cycle, infinite
    return b + v2(hi | (1 << (prec_bits - b)))


def check_window_formula(checker: Checker, quick: bool) -> None:
    """Formula vs direct maximum, random + crafted words."""
    b, wlen, n_words = (8, 16, 60) if quick else (12, 24, 200)
    rng = random.Random(20260723)
    words = [tuple(rng.randint(0, 1) for _ in range(wlen)) for _ in range(n_words)]
    # crafted zero-class cases: itinerary prefixes of n0 = 2^b * odd
    crafted = []
    for j in (1, 3, 5):
        y, V = j << b, []
        for _ in range(wlen):
            V.append(y % 2)
            y = step(y, 1)
        crafted.append((tuple(V), 1))
    ok = True
    for V in words:
        for d in (1, -1):
            ok &= ell_max_direct(V, d, b) == ell_max_formula(V, d, b, 64)
    for V, d in crafted:
        # x == 0 mod 2^b by construction: formula must return b - 1
        ok &= ell_max_formula(V, d, b, 64) == b - 1
        ok &= ell_max_direct(V, d, b) == b - 1
    # realized cycle word inside the window: both sides infinite
    v17 = (1, 1, 1, 1, 0, 1, 1, 1, 0, 0, 0)
    if not quick:
        ok &= ell_max_direct(v17, -1, b) is None
        ok &= ell_max_formula(v17, -1, b, 64) is None
    checker.check(
        f'window-distance formula == direct maximum on [1, 2^{b} - 1] '
        f'({len(words)} seeded {wlen}-letter words, both twins; zero-class '
        f'and cycle-word edge cases exact)',
        ok,
    )


# --------------------------------------------- leg 5: Prop O witnesses


def check_prop_o(checker: Checker) -> None:
    """Identical depth-s packages, opposite truth, both twins."""
    v17 = (1, 1, 1, 1, 0, 1, 1, 1, 0, 0, 0)
    C17, D17 = C_of(v17), (1 << 11) - 3**7
    ok = C17 == 2363 == 17 * 139 and D17 == -139
    ok &= -1 * C17 == D17 * 17  # x_{-1}(V17) = 17 exactly
    # 17 closes its orbit in 11 steps
    orb, y = [], 17
    for _ in range(11):
        orb.append(y)
        y = step(y, -1)
    ok &= y == 17 and len(set(orb)) == 11
    v10 = (1, 0)
    ok &= C_of(v10) == 1 and (1 << 2) - 3 == 1  # x_{+1} = 1, 2-cycle
    ok &= step(step(1, 1), 1) == 1
    for s in range(7, 13):
        for x, V, d, C, Delta in ((17, v17, -1, C17, D17), (1, v10, 1, 1, 1)):
            twin = x + (1 << s)
            # identical depth-s residues, identical truncated agreement
            ok &= x % (1 << s) == twin % (1 << s)
            ok &= min(agreement(x, V, d, s + 9), s) == s
            ok &= min(agreement(twin, V, d, s + 9), s) == s
            # opposite truth: exact vanishing vs agreement EXACTLY s
            ok &= Delta * x - d * C == 0
            D = Delta * twin - d * C
            ok &= D != 0 and v2(D) == s
    checker.check(
        'Prop O: depth-s packages of {17} vs {17 + 2^s} (d = -1) and '
        '{1} vs {1 + 2^s} (d = +1) identical for s = 7..12; truth '
        'differs (exact orbits close; shifted points agree exactly s)',
        ok,
    )


# ------------------------------------------------- leg 6: O2 wild primes


def run_multiset(w: Any, N: Any) -> Any:
    """Multiset of maximal constant runs of the pointed word's bits."""
    bits = [1 if i in set(w) else 0 for i in range(N)]
    runs, cur, ln = [], bits[0], 1
    for bb in bits[1:]:
        if bb == cur:
            ln += 1
        else:
            runs.append((cur, ln))
            cur, ln = bb, 1
    runs.append((cur, ln))
    return tuple(sorted(runs))


def S_of(w: Any, K: Any) -> Any:
    """Pointed-word sum S_w = sum_{i<K} 3^{K-1-i} 2^{s_i}."""
    return sum(3 ** (K - 1 - i) * 2**s for i, s in enumerate(w))


def check_o2(checker: Checker, p_max: Any) -> None:
    """P = 5 exact counterexample; sweep of all wild primes <= p_max."""
    wa, wb = (0, 1, 4, 5), (0, 1, 3, 4)
    ok = (
        run_multiset(wa, 7) == run_multiset(wb, 7)
        and S_of(wa, 4) == 125
        and S_of(wb, 4) == 85
        and vp(125, 5) == 3
        and vp(85, 5) == 1
    )
    primes = [
        p
        for p in (5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59)
        if p <= p_max
    ]
    found = set()
    for K in range(2, 9):
        for N in range(K + 1, 2 * K + 2):
            groups = {}
            for rest in combinations(range(1, N), K - 1):
                w = (0, *rest)
                groups.setdefault(run_multiset(w, N), []).append(S_of(w, K))
            for Ss in groups.values():
                if len(Ss) < 2:
                    continue
                for p in primes:
                    if p not in found and len({vp(S, p) for S in Ss}) > 1:
                        found.add(p)
        if len(found) == len(primes):
            break
    checker.check(
        f'O2: p = 5 counterexample exact at (4, 7) (S = 125 vs 85, equal '
        f'run multisets); every wild prime p <= {p_max} has a same-cell '
        f'equal-multiset pair with different v_p within K <= 8 '
        f'({len(found)}/{len(primes)} witnessed)',
        ok and len(found) == len(primes),
    )


# --------------------------------------------------------------- main


def main() -> Any:
    """Run the evidence verification suite."""
    arguments = evidence_parser(
        'Verify L219: the halo law v2(Delta y - d C) = word-agreement '
        'length, its lemmas, the window-distance formula, the '
        'depth-blindness witnesses, and the wild-prime O2 legs, in '
        'exact arithmetic.'
    ).parse_args()
    quick = arguments.quick
    checker = Checker()
    check_theorem_h(checker, 6 if quick else 8)
    check_lemma_r(checker, 10 if quick else 12, 5 if quick else 6)
    check_lemma_f(checker, 6 if quick else 8)
    check_window_formula(checker, quick)
    check_prop_o(checker)
    check_o2(checker, 13 if quick else 59)
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
