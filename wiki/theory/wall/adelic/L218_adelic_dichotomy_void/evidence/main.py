#!/usr/bin/env python3
"""Evidence for L218 (adelic dichotomy + certified void).

What this checks
----------------
1. Exhaustive census, both twins: every pointed word of every cell
   (K, N) with 1 <= K <= K_MAX, K <= N <= 2K + 1 (quick: K_MAX = 8;
   full: K_MAX = 10, 478,191 words / 75 cells). Per
   word, in exact integers: the canonical residue r_w = S_w
   Delta^{-1} mod M satisfies BOTH defining local congruences
   (mod 2^N against Delta^{-1}, mod 3^K against 2^{-N}); the
   dichotomy (|rhat| <= B forces S_w - rhat Delta = 0 exactly, sign
   = sign(Delta); |rhat| > B forces M | S_w - rhat Delta with
   nonzero quotient, |xi - rhat| >= M/|Delta|, |rhat| >=
   (M - S_w)/|Delta| > (2^K - 1) B); and the void: no |rhat| lands
   in (B, (2^K - 1) B). Per hit: the actual shortcut orbit of rhat
   follows the word's parity pattern and closes in N steps. The
   integer-point catalog equals EXACTLY the structural expectation
   (x = -1 at (K, K); x = +1 at (K, 2K); {-5, -7} at (2j, 3j); the
   seven 17-class rotations at (7, 11)) - 37 points at K_MAX = 10 -
   the realized 3n-1 twin cycles are FOUND, not excluded.
2. Adelic ledger balance for every realized cycle class: R =
   Delta/3^K decomposed place by place as exact Fractions; v2(R) =
   0 and v3(R) = -K; product over ALL places = 1 exactly; wild
   balance v_p(S_w) = v_p(Delta) + v_p(x) prime by prime (17-cycle:
   v_139(S) = 1, cofactor 17).
3. Void-width witnesses: at (2, 4), s = (0, 3): S = 11, Delta = 7,
   |rhat| = 19 lands STRICTLY between (2^K - 1) B = 108/7 and
   2^K B = 144/7 (the width is 2^K - 1, not 2^K); near-tightness at
   (8, 13), s = (0,1,2,3,6,8,10,11): 1 < |rhat|/((2^K - 1) B) <
   2^K/(2^K - 1) = 256/255, exact Fractions.
4. LTE ruler, exhaustive n <= 400 (quick 120): v2(3^n - 1), v2(3^n
   + 1), v3(2^n - 1) match the closed forms; ord_{2^k}(3) = 2^{k-2}
   for 3 <= k <= 12.
5. Word repulsion (Corollary A3): on the seven realized 17-class
   points at (7, 11), v2(x - x') equals the parity-word agreement
   length for every pair and is bounded by log2(2 max |x|); the
   cross-agreements with the -17 point are exactly v2(n + 17)
   (values 3, 2, 3, 1, 2, 1 for -25, -37, -41, -55, -61, -91).
6. Worked void example at (7, 11): min |rhat| over the 203
   non-cycle words is 32,183 vs B = 34992/139 - observed overshoot
   factor > 127 = 2^7 - 1, the certified floor.
7. Random large cells (deterministic seed): near-critical
   (N = round(K log2 3) + j, |j| <= 3) and generic words, K up to
   2000 (full adds K up to 20000 jumbo words): dichotomy + void +
   congruences exact, zero unexpected integer points.

Exact integer/Fraction arithmetic only; no floats. Deterministic.
Exit 0 iff all checks pass.

Runtime: ~0.3 s (--quick), ~16 s (default = full; the cost is the
exact-arithmetic census over all 478,191 pointed words at K <= 10).
"""

from __future__ import annotations

import random
import sys
from fractions import Fraction
from itertools import combinations
from typing import Any

from tools import Checker, evidence_parser
from tools.core.dyadic import v2, vp

# ---------------------------------------------------------------- frame


def pointed_words(K: Any, N: Any) -> Any:
    """All pointed words at (K, N): s_0 = 0 < s_1 < ... < s_{K-1} <= N-1."""
    for rest in combinations(range(1, N), K - 1):
        yield (0, *rest)


def S_of(w: Any, K: Any) -> Any:
    """S_w = sum_{i<K} 3^{K-1-i} 2^{s_i}."""
    return sum(3 ** (K - 1 - i) * 2**s for i, s in enumerate(w))


def residue_data(w: Any, K: Any, N: Any) -> Any:
    """(S, Delta, M, rhat, B) for the pointed word w at (K, N)."""
    S = S_of(w, K)
    Delta = 2**N - 3**K
    M = 2**N * 3**K
    r = S * pow(Delta, -1, M) % M
    rhat = r if 2 * r <= M else r - M
    B = Fraction(2 ** (N - K) * 3**K, abs(Delta))
    return S, Delta, M, rhat, B


def t_step_int(x: Any) -> Any:
    """One shortcut step on an integer (parity branch)."""
    return x // 2 if x % 2 == 0 else (3 * x + 1) // 2


def orbit_closes(x: Any, w: Any, N: Any) -> Any:
    """The T-orbit of x follows the pointed word w and returns in N steps (odd exactly at the positions of w)."""
    odd_positions = set(w)
    y = x
    for t in range(N):
        if (y % 2 != 0) != (t in odd_positions):
            return False
        y = t_step_int(y)
    return y == x


def parity_word(x: Any, length: Any) -> Any:
    """First `length` parities of the shortcut orbit of x."""
    bits = []
    for _ in range(length):
        bits.append(abs(x) % 2)
        x = t_step_int(x)
    return bits


def wild_primes(n: Any) -> Any:
    """Prime factorization {p: e} of |n| restricted to p >= 5."""
    n = abs(n)
    for p in (2, 3):
        while n % p == 0:
            n //= p
    out = {}
    p = 5
    while p * p <= n:
        while n % p == 0:
            out[p] = out.get(p, 0) + 1
            n //= p
        p += 2
    if n > 1:
        out[n] = out.get(n, 0) + 1
    return out


# ------------------------------------------------------------- checks


def check_word(S: Any, Delta: Any, M: Any, rhat: Any, B: Any, K: Any) -> Any:
    """The per-word dichotomy + void assertions.

    Returns rhat if the word is a hit (integer point), else None; raises on violation.
    """
    A = S - rhat * Delta
    # both defining local congruences of the canonical residue
    N2, K3 = M // 3**K, 3**K
    if not (rhat % N2 == S * pow(Delta, -1, N2) % N2):
        raise AssertionError('check failed: rhat % N2 == S * pow(Delta, -1, N2) % N2')
    if not (rhat % K3 == S * pow(N2, -1, K3) % K3):
        raise AssertionError('check failed: rhat % K3 == S * pow(N2, -1, K3) % K3')
    if abs(rhat) <= B:
        if not (A == 0):
            raise AssertionError('check failed: A == 0')
        if not (rhat != 0 and (rhat > 0) == (Delta > 0)):
            raise AssertionError(
                'check failed: rhat != 0 and (rhat > 0) == (Delta > 0)'
            )
        return rhat
    if not (A != 0 and A % M == 0):
        raise AssertionError('check failed: A != 0 and A % M == 0')
    # |xi - rhat| >= M/|Delta|  <=>  |A| >= M
    if not (abs(A) >= M):
        raise AssertionError('check failed: abs(A) >= M')
    if not (abs(rhat) >= Fraction(M - S, abs(Delta))):
        raise AssertionError('check failed: abs(rhat) >= Fraction(M - S, abs(Delta))')
    if not (Fraction(M - S, abs(Delta)) > (2**K - 1) * B):
        raise AssertionError(
            'check failed: Fraction(M - S, abs(Delta)) > (2 ** K - 1) * B'
        )
    # the void: |rhat| never lands in (B, (2^K - 1) B)
    if B < abs(rhat) < (2**K - 1) * B:
        raise AssertionError('check failed: not (B < abs(rhat) < (2 ** K - 1) * B)')
    return None


def expected_catalogue(K_max: Any) -> Any:
    """The structural integer-point catalog for the K <= K_max, N <= 2K + 1 envelope: {(K, N): sorted points}."""
    cat = {}
    for K in range(1, K_max + 1):
        cat[(K, K)] = [-1]
        if 2 * K <= 2 * K + 1:
            cat[(K, 2 * K)] = [1]
    for j in range(1, K_max // 2 + 1):
        cat[(2 * j, 3 * j)] = sorted(set(cat.get((2 * j, 3 * j), [])) | {-7, -5})
    if K_max >= 7:
        cat[(7, 11)] = [-91, -61, -55, -41, -37, -25, -17]
    return {cell: sorted(pts) for cell, pts in cat.items()}


def check_census(checker: Checker, K_max: Any) -> Any:
    """Leg 1: exhaustive census, catalog equality, orbit closure."""
    found = {}
    words = 0
    cells = 0
    for K in range(1, K_max + 1):
        for N in range(K, 2 * K + 2):
            Delta = 2**N - 3**K
            if Delta == 0:
                continue
            cells += 1
            for w in pointed_words(K, N):
                words += 1
                S, Delta, M, rhat, B = residue_data(w, K, N)
                hit = check_word(S, Delta, M, rhat, B, K)
                if hit is not None:
                    if not (orbit_closes(hit, w, N)):
                        raise AssertionError((K, N, w, hit))
                    found.setdefault((K, N), []).append(hit)
    found = {cell: sorted(pts) for cell, pts in found.items()}
    expected = expected_catalogue(K_max)
    checker.check(
        f'census K <= {K_max}: catalog is EXACTLY the known points',
        found == expected,
        f'{words} words, {cells} cells, '
        f'{sum(len(v) for v in found.values())} integer points',
    )
    n_points = sum(len(v) for v in found.values())
    if K_max == 10:
        checker.check(
            'census full scale: 478,191 words / 75 cells / 37 points',
            words == 478191 and cells == 75 and n_points == 37,
        )
    return words


def check_ledgers(checker: Checker) -> None:
    """Leg 2: exact adelic ledger balance for realized cycle classes."""
    classes = [
        ('+1 trivial', (1, 2), (0,), 1),
        ('twin -1', (1, 1), (0,), -1),
        ('twin -5', (2, 3), (0, 1), -5),
        ('twin -7', (2, 3), (0, 2), -7),
        ('twin -17', (7, 11), (0, 1, 2, 3, 5, 6, 7), -17),
    ]
    ok_all = True
    for name, (K, N), w, x in classes:
        S, Delta, _M, rhat, _B = residue_data(w, K, N)
        ok = rhat == x and x * Delta == S
        R = Fraction(Delta, 3**K)
        # v2(R) = 0, v3(R) = -K
        ok &= v2(R.numerator) == 0 and R.denominator % 2 != 0
        ok &= vp(R.denominator, 3) == K and R.numerator % 3 != 0
        # product over all places = 1: |R|_inf * prod_p p^{-v_p(R)}
        prod = abs(R) * Fraction(3**K)  # place 3 contributes 3^{+K}
        for p, e in wild_primes(Delta).items():
            prod *= Fraction(1, p**e)
            # wild balance v_p(S) = v_p(Delta) + v_p(x)
            ok &= vp(S, p) == e + (vp(x, p) if x % p == 0 else 0)
        ok &= prod == 1
        ok_all &= ok
        if not ok:
            checker.check(f'ledger balance {name}', False)
    checker.check(
        'adelic ledgers balance exactly (all realized classes)',
        ok_all,
        '17-cycle wild: v_139(2363) = 1, cofactor 17',
    )
    # the named 17-cycle wild reading
    checker.check(
        '17-cycle wild ledger: v_139(S) = 1 = v_139(Delta) + v_139(x)',
        vp(2363, 139) == 1 and 2363 // 139 == 17,
    )


def check_void_witnesses(checker: Checker) -> None:
    """Leg 3: the width is 2^K - 1, not 2^K."""
    S, Delta, _M, rhat, B = residue_data((0, 3), 2, 4)
    checker.check(
        'width witness (2,4) s=(0,3): |rhat| = 19 strictly inside ((2^K-1)B, 2^K B)',
        (S, Delta, abs(rhat)) == (11, 7, 19) and (2**2 - 1) * B < 19 < 2**2 * B,
    )
    _S, _D, _M, rhat, B = residue_data((0, 1, 2, 3, 6, 8, 10, 11), 8, 13)
    ratio = Fraction(abs(rhat)) / ((2**8 - 1) * B)
    checker.check(
        'near-tightness (8,13): 1 < |rhat|/((2^K-1)B) < 256/255',
        1 < ratio < Fraction(256, 255),
        f'ratio = {ratio} ~ {float(ratio):.5f}',
    )


def check_lte(checker: Checker, n_max: Any) -> None:
    """Leg 4: the LTE ruler in closed form."""
    ok = True
    for n in range(1, n_max + 1):
        ok &= v2(3**n - 1) == (1 if n % 2 else v2(n) + 2)
        ok &= v2(3**n + 1) == (2 if n % 2 else 1)
        ok &= vp(2**n - 1, 3) == (1 + vp(n, 3) if n % 2 == 0 else 0)
    checker.check(f'LTE ruler exhaustive n <= {n_max}', ok)
    checker.check(
        'ord_(2^k)(3) = 2^(k-2) for 3 <= k <= 12',
        all(
            pow(3, 2 ** (k - 2), 2**k) == 1 and pow(3, 2 ** (k - 3), 2**k) != 1
            for k in range(3, 13)
        ),
    )


def check_repulsion(checker: Checker) -> None:
    """Leg 5: Corollary A3 on the realized 17-class points."""
    pts = [-17, -25, -37, -41, -55, -61, -91]
    ok = True
    for i, x in enumerate(pts):
        for y in pts[i + 1 :]:
            agree = v2(x - y)
            word_x = parity_word(x, agree + 1)
            word_y = parity_word(y, agree + 1)
            ok &= word_x[:agree] == word_y[:agree]
            ok &= word_x[agree] != word_y[agree]
            # 2^agreement <= |x - y| <= 2 max |.|
            ok &= 2**agree <= abs(x - y) <= 2 * max(abs(x), abs(y))
    checker.check(
        "A3 word repulsion: v2(x - x') = word agreement, "
        'bounded by log2(2 max), all 17-class pairs',
        ok,
    )
    cross = {n: v2(n + 17) for n in (-25, -37, -41, -55, -61, -91)}
    checker.check(
        'cross-agreements with -17 are v2(n + 17) = 3,2,3,1,2,1',
        list(cross.values()) == [3, 2, 3, 1, 2, 1],
    )


def check_worked_void(checker: Checker) -> None:
    """Leg 6: the (7, 11) worked example."""
    K, N = 7, 11
    miss_floor = None
    hits = 0
    for w in pointed_words(K, N):
        _S, _D, _M, rhat, B = residue_data(w, K, N)
        if abs(rhat) <= B:
            hits += 1
        else:
            miss_floor = abs(rhat) if miss_floor is None else min(miss_floor, abs(rhat))
    checker.check(
        '(7,11): 7 cycle words; min miss |rhat| = 32,183; overshoot '
        'factor > 127 = 2^7 - 1',
        hits == 7
        and miss_floor == 32183
        and Fraction(miss_floor) / Fraction(2**4 * 3**7, 139) > 127,
    )


LOG2_3_NUM, LOG2_3_DEN = 1054, 665  # convergent of log2 3 (word-length pick)


def check_random_cells(checker: Checker, quick: bool) -> None:
    """Leg 7: random large-cell spot checks, deterministic seed."""
    rng = random.Random(20260723)
    n_nc, n_gen, k_hi = (20, 20, 300) if quick else (200, 200, 2000)
    trials = []
    for _ in range(n_nc):
        K = rng.randint(11, k_hi)
        N = (K * LOG2_3_NUM + LOG2_3_DEN // 2) // LOG2_3_DEN + rng.randint(-3, 3)
        trials.append((K, max(N, K + 1)))
    for _ in range(n_gen):
        K = rng.randint(11, k_hi)
        trials.append((K, rng.randint(K + 1, 2 * K)))
    if not quick:
        for _ in range(2):
            K = rng.randint(20000, 40000)
            N = (K * LOG2_3_NUM + LOG2_3_DEN // 2) // LOG2_3_DEN
            trials.append((K, N))
    unexpected = 0
    for K, N in trials:
        w = (0, *tuple(sorted(rng.sample(range(1, N), K - 1))))
        S, Delta, M, rhat, B = residue_data(w, K, N)
        hit = check_word(S, Delta, M, rhat, B, K)
        if hit is not None:
            unexpected += 1
    checker.check(
        f'random large cells ({len(trials)} words, K to '
        f'{max(K for K, _ in trials)}): dichotomy + void exact, '
        'zero unexpected integer points',
        unexpected == 0,
    )


# --------------------------------------------------------------- main


def main() -> Any:
    """Run the evidence verification suite."""
    arguments = evidence_parser(
        'Verify L218: the adelic dichotomy, the certified void of '
        'relative width 2^K - 1, the ledger balance, and the '
        'word-repulsion corollary, in exact arithmetic.'
    ).parse_args()
    quick = arguments.quick
    checker = Checker()
    check_census(checker, 8 if quick else 10)
    check_ledgers(checker)
    check_void_witnesses(checker)
    check_lte(checker, 120 if quick else 400)
    check_repulsion(checker)
    check_worked_void(checker)
    check_random_cells(checker, quick)
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
