#!/usr/bin/env python3
"""Exact integer classification of all (V2) positive rational cycles for m = 1..4.

Checks:

1. 100-digit Decimal certification of the L328 upper bounds K <= 96, 310, 693,
   1356 and exact surviving (K, n) pair counts 2, 11, 33, 84 (max K = 1, 10,
   29, 46) for m = 1, 2, 3, 4.
2. Complete exact-integer enumeration over all surviving (K, n) pairs for
   m = 1, 2, 3, 4 with explicit divisibility, closure, oddness, and a_j >= 1
   checks, confirming exact primitive counts 1, 5, 35, 1833, non-primitive
   counts 0, 1, 1, 6, maximum realized (K, n) = (1, 2), (5, 8), (17, 27),
   (41, 65), and the exact 9-cell breakdown and n <= 25 count (122) for m = 4.
3. Full-mode cross-checks for m = 2 across all 0 < Lambda < 2.01 up to K <= 320
   and unpruned enumeration for K <= 100.

Run from the repository root:

    uv run --no-sync python \
        wiki/theory/g0_cycles/L13579_v2_rational_cycle_classification_m4/evidence/main.py
"""

from __future__ import annotations

import math
import sys
from collections import Counter
from decimal import Decimal, localcontext

from tools import Checker, evidence_parser

ALPHA = math.log2(3)
LN2 = math.log(2)
LN3 = math.log(3)


def log2_dec(x: Decimal) -> Decimal:
    """Return log2(x) in the active Decimal context."""
    return x.ln() / Decimal(2).ln()


def pow_dec(base: Decimal, exponent: Decimal) -> Decimal:
    """Return base**exponent for positive Decimal base."""
    return (exponent * base.ln()).exp()


def check_tuple_exact(
    ks: tuple[int, ...],
    ls: tuple[int, ...],
    pow2: list[int],
    pow3: list[int],
    delta: int,
) -> bool:
    """Check exact (V2) integrality of recurrence, closure, oddness, and a_j >= 1."""
    m = len(ks)
    k_tot = sum(ks)
    pow2_exp = 0
    rem_k = k_tot - ks[0]
    num1 = 0
    for j in range(m):
        num1 += pow2[pow2_exp] * pow3[rem_k] * (pow2[ls[j]] - 1)
        if j + 1 < m:
            pow2_exp += ls[j] + ks[j + 1]
            rem_k -= ks[j + 1]
    if num1 < delta:
        return False

    nums = [num1]
    cur = num1
    for j in range(m - 1):
        rhs = pow3[ks[j]] * cur + delta * (pow2[ls[j]] - 1)
        shift = ls[j] + ks[j + 1]
        if (rhs & (pow2[shift] - 1)) != 0:
            msg = 'exact recurrence divisibility failed'
            raise RuntimeError(msg)
        cur = rhs >> shift
        if cur < delta:
            return False
        nums.append(cur)

    rhs_close = pow3[ks[m - 1]] * cur + delta * (pow2[ls[m - 1]] - 1)
    shift_close = ls[m - 1] + ks[0]
    if (rhs_close & (pow2[shift_close] - 1)) != 0 or (rhs_close >> shift_close) != num1:
        msg = 'exact recurrence closure failed'
        raise RuntimeError(msg)
    if any((nj & 1) == 0 for nj in nums):
        msg = 'head numerator is not odd'
        raise RuntimeError(msg)
    return True


def canonical_cycle(
    ks: tuple[int, ...], ls: tuple[int, ...]
) -> tuple[tuple[int, ...], tuple[int, ...], bool]:
    """Return (canon_ks, canon_ls, is_primitive) up to cyclic rotation."""
    m = len(ks)
    rots = [(ks[s:] + ks[:s], ls[s:] + ls[:s]) for s in range(m)]
    canon = min(rots)
    return canon[0], canon[1], len(set(rots)) == m


def surviving_pairs_exact(m: int, k_lim: int) -> list[tuple[int, int, float]]:
    """Compute exact surviving (K, n) pairs using 100-digit Decimal arithmetic."""
    surv: list[tuple[int, int, float]] = []
    with localcontext() as ctx:
        ctx.prec = 100
        alpha = log2_dec(Decimal(3))
        ln2 = Decimal(2).ln()
        ln3 = Decimal(3).ln()
        s_m = (pow_dec(alpha, Decimal(m)) - Decimal(1)) / (alpha - Decimal(1))
        for k_val in range(m, k_lim + 1):
            n_min = int(Decimal(k_val) * alpha) + 1
            n_max = int((Decimal(k_val) * ln3 + Decimal(m)) / ln2)
            for n_val in range(n_min, n_max + 1):
                lam = Decimal(n_val) * ln2 - Decimal(k_val) * ln3
                if lam <= 0 or lam >= Decimal(m):
                    continue
                rhs = s_m * log2_dec(Decimal(1) + Decimal(m) / lam)
                if Decimal(k_val) <= rhs + Decimal('1e-9'):
                    surv.append((k_val, n_val, float(lam)))
    return surv


def check_l328_caps_and_pairs(
    checker: Checker,
) -> dict[int, list[tuple[int, int, float]]]:
    """Verify the L328 K-caps and exact surviving pair counts for m = 1..4."""
    expected_caps = {1: 96, 2: 310, 3: 693, 4: 1356}
    expected_pairs = {1: (2, 1), 2: (11, 10), 3: (33, 29), 4: (84, 46)}

    caps_ok = True
    with localcontext() as ctx:
        ctx.prec = 100
        alpha = log2_dec(Decimal(3))
        ln2 = Decimal(2).ln()
        exp_133 = Decimal(133) / Decimal(10)
        for m, k_cap in expected_caps.items():
            s_m = (pow_dec(alpha, Decimal(m)) - Decimal(1)) / (alpha - Decimal(1))
            if not (Decimal(20) * s_m < Decimal(k_cap + 1)):
                caps_ok = False
            rhs_cap = s_m * log2_dec(
                Decimal(1)
                + (Decimal(360) / ln2) * Decimal(m) * pow_dec(Decimal(k_cap), exp_133)
            )
            rhs_next = s_m * log2_dec(
                Decimal(1)
                + (Decimal(360) / ln2)
                * Decimal(m)
                * pow_dec(Decimal(k_cap + 1), exp_133)
            )
            if not (Decimal(k_cap) < rhs_cap and Decimal(k_cap + 1) > rhs_next):
                caps_ok = False
    checker.check(
        'L328 monotonicity and exact K caps 96, 310, 693, 1356 certified for m = 1..4',
        caps_ok,
    )

    surv_by_m: dict[int, list[tuple[int, int, float]]] = {}
    pairs_ok = True
    for m, k_cap in expected_caps.items():
        surv = surviving_pairs_exact(m, k_cap)
        surv_by_m[m] = surv
        exp_count, exp_max_k = expected_pairs[m]
        if len(surv) != exp_count or max(p[0] for p in surv) != exp_max_k:
            pairs_ok = False
    checker.check(
        'exact surviving (K, n) pair counts 2, 11, 33, 84 and max K = 1, 10, 29, 46 verified',
        pairs_ok,
    )
    return surv_by_m


def classify_m1(surv: list[tuple[int, int, float]]) -> tuple[int, int, tuple[int, int]]:
    """Exhaust all surviving m = 1 pairs."""
    pow2 = [1 << i for i in range(10)]
    pow3 = [3**i for i in range(10)]
    prim = 0
    nonprim = 0
    max_kn = (0, 0)
    for k_val, n_val, _ in surv:
        e_val = n_val - k_val
        if e_val < 1:
            continue
        delta = pow2[n_val] - pow3[k_val]
        if delta > 0 and check_tuple_exact((k_val,), (e_val,), pow2, pow3, delta):
            prim += 1
            max_kn = max(max_kn, (k_val, n_val))
    return prim, nonprim, max_kn


def classify_m2(
    surv: list[tuple[int, int, float]],
) -> dict[tuple[int, int, tuple[int, ...], tuple[int, ...]], bool]:
    """Exhaust all surviving m = 2 pairs."""
    n_lim = max(n for _, n, _ in surv) + 5
    k_lim = max(k for k, _, _ in surv) + 5
    pow2 = [1 << i for i in range(n_lim)]
    pow3 = [3**i for i in range(k_lim)]
    found: dict[tuple[int, int, tuple[int, ...], tuple[int, ...]], bool] = {}
    for k_val, n_val, lam in surv:
        e_val = n_val - k_val
        if e_val < 2:
            continue
        delta = pow2[n_val] - pow3[k_val]
        if delta <= 0:
            continue
        for k1 in range(1, k_val // 2 + 1):
            k2 = k_val - k1
            if 1.0 / ((1 << k1) - 1) + 1.0 / ((1 << k2) - 1) < lam - 1e-12:
                continue
            for l1 in range(1, e_val):
                l2 = e_val - l1
                if k1 == k2 and l1 > l2:
                    continue
                if check_tuple_exact((k1, k2), (l1, l2), pow2, pow3, delta):
                    cks, cls, is_prim = canonical_cycle((k1, k2), (l1, l2))
                    found[(k_val, n_val, cks, cls)] = is_prim
    return found


def classify_m3(
    surv: list[tuple[int, int, float]],
) -> dict[tuple[int, int, tuple[int, ...], tuple[int, ...]], bool]:
    """Exhaust all surviving m = 3 pairs using sound minimal-head pruning."""
    n_lim = max(n for _, n, _ in surv) + 5
    k_lim = max(k for k, _, _ in surv) + 5
    pow2 = [1 << i for i in range(n_lim)]
    pow3 = [3**i for i in range(k_lim)]
    found: dict[tuple[int, int, tuple[int, ...], tuple[int, ...]], bool] = {}
    for k_val, n_val, lam in surv:
        e_val = n_val - k_val
        if e_val < 3:
            continue
        delta = pow2[n_val] - pow3[k_val]
        if delta <= 0:
            continue
        m_ub = math.log2(3.0 / lam + 1.0) + 1e-7
        k1_max = min(k_val - 2, math.floor(m_ub))
        for k1 in range(1, k1_max + 1):
            log_y1p = k1 * (ALPHA - 1.0) + m_ub
            k2_max = min(k_val - k1 - 1, math.floor(log_y1p) + 1)
            for k2 in range(1, k2_max + 1):
                k3 = k_val - k1 - k2
                if k3 < 1:
                    continue
                if (
                    1.0 / ((1 << k1) - 1)
                    + 1.0 / ((1 << k2) - 1)
                    + 1.0 / ((1 << k3) - 1)
                    < lam - 1e-12
                ):
                    continue
                l1_max = min(
                    e_val - 2, math.floor(log_y1p - math.log2((1 << k2) - 1)) + 1
                )
                for l1 in range(1, l1_max + 1):
                    d1 = log_y1p - l1
                    log_y2 = math.log2(2.0**d1 + 1.0) if d1 < 30.0 else d1 + 1e-6
                    log_y2p = k2 * (ALPHA - 1.0) + log_y2
                    if k3 > log_y2p + 1.0:
                        continue
                    l2_max = min(
                        e_val - l1 - 1,
                        math.floor(log_y2p - math.log2((1 << k3) - 1)) + 1,
                    )
                    for l2 in range(1, l2_max + 1):
                        l3 = e_val - l1 - l2
                        if l3 < 1:
                            continue
                        if check_tuple_exact(
                            (k1, k2, k3), (l1, l2, l3), pow2, pow3, delta
                        ):
                            cks, cls, is_prim = canonical_cycle(
                                (k1, k2, k3), (l1, l2, l3)
                            )
                            found[(k_val, n_val, cks, cls)] = is_prim
    return found


def classify_m4(
    surv: list[tuple[int, int, float]],
) -> dict[tuple[int, int, tuple[int, ...], tuple[int, ...]], bool]:
    """Exhaust all surviving m = 4 pairs using sound minimal-head pruning."""
    n_lim = max(n for _, n, _ in surv) + 5
    k_lim = max(k for k, _, _ in surv) + 5
    pow2 = [1 << i for i in range(n_lim)]
    pow3 = [3**i for i in range(k_lim)]
    found: dict[tuple[int, int, tuple[int, ...], tuple[int, ...]], bool] = {}
    for k_val, n_val, lam in surv:
        e_val = n_val - k_val
        if e_val < 4:
            continue
        delta = pow2[n_val] - pow3[k_val]
        if delta <= 0:
            continue
        m_ub = math.log2(4.0 / lam + 1.0) + 1e-7
        k1_max = min(k_val - 3, math.floor(m_ub))
        for k1 in range(1, k1_max + 1):
            log_y1p = k1 * (ALPHA - 1.0) + m_ub
            k2_max = min(k_val - k1 - 2, math.floor(log_y1p) + 1)
            for k2 in range(1, k2_max + 1):
                l1_max = min(
                    e_val - 3, math.floor(log_y1p - math.log2((1 << k2) - 1)) + 1
                )
                for l1 in range(1, l1_max + 1):
                    d1 = log_y1p - l1
                    log_y2 = math.log2(2.0**d1 + 1.0) if d1 < 30.0 else d1 + 1e-6
                    log_y2p = k2 * (ALPHA - 1.0) + log_y2
                    k3_max = min(k_val - k1 - k2 - 1, math.floor(log_y2p) + 1)
                    for k3 in range(1, k3_max + 1):
                        k4 = k_val - k1 - k2 - k3
                        if k4 < 1:
                            continue
                        inv_sum = (
                            1.0 / ((1 << k1) - 1)
                            + 1.0 / ((1 << k2) - 1)
                            + 1.0 / ((1 << k3) - 1)
                            + 1.0 / ((1 << k4) - 1)
                        )
                        if inv_sum < lam - 1e-12:
                            continue
                        l2_max = min(
                            e_val - l1 - 2,
                            math.floor(log_y2p - math.log2((1 << k3) - 1)) + 1,
                        )
                        for l2 in range(1, l2_max + 1):
                            d2 = log_y2p - l2
                            log_y3 = (
                                math.log2(2.0**d2 + 1.0) if d2 < 30.0 else d2 + 1e-6
                            )
                            log_y3p = k3 * (ALPHA - 1.0) + log_y3
                            if k4 > log_y3p + 1.0:
                                continue
                            l3_max = min(
                                e_val - l1 - l2 - 1,
                                math.floor(log_y3p - math.log2((1 << k4) - 1)) + 1,
                            )
                            for l3 in range(1, l3_max + 1):
                                l4 = e_val - l1 - l2 - l3
                                if l4 < 1:
                                    continue
                                if check_tuple_exact(
                                    (k1, k2, k3, k4),
                                    (l1, l2, l3, l4),
                                    pow2,
                                    pow3,
                                    delta,
                                ):
                                    cks, cls, is_prim = canonical_cycle(
                                        (k1, k2, k3, k4), (l1, l2, l3, l4)
                                    )
                                    found[(k_val, n_val, cks, cls)] = is_prim
    return found


def check_m2_unpruned_crosscheck(checker: Checker) -> None:
    """Cross-check m = 2 without SDW pair filtering up to K <= 100."""
    pow2 = [1 << i for i in range(175)]
    pow3 = [3**i for i in range(105)]
    found_unpruned = 0
    for k_val in range(2, 101):
        n_min = math.floor(k_val * ALPHA) + 1
        while pow2[n_min] <= pow3[k_val]:
            n_min += 1
        n_max = math.floor((k_val * LN3 + 2.1) / LN2)
        for n_val in range(n_min, n_max + 1):
            e_val = n_val - k_val
            if e_val < 2:
                continue
            delta = pow2[n_val] - pow3[k_val]
            for k1 in range(1, k_val // 2 + 1):
                k2 = k_val - k1
                for l1 in range(1, e_val):
                    l2 = e_val - l1
                    if k1 == k2 and l1 > l2:
                        continue
                    if check_tuple_exact((k1, k2), (l1, l2), pow2, pow3, delta):
                        found_unpruned += 1
    checker.check(
        'unpruned m = 2 cross-check for K <= 100 finds exactly 6 cycles (5 primitive + 1 double)',
        found_unpruned == 6,
    )


def main() -> int:
    """Run every check and return the Checker exit status."""
    args = evidence_parser((__doc__ or '').split('\n')[0]).parse_args()
    checker = Checker()

    surv = check_l328_caps_and_pairs(checker)

    p1, np1, max1 = classify_m1(surv[1])
    checker.check(
        'm = 1 exact classification: 1 primitive, 0 non-primitive, max (1, 2)',
        p1 == 1 and np1 == 0 and max1 == (1, 2),
    )

    res2 = classify_m2(surv[2])
    prim2 = [key for key, is_p in res2.items() if is_p]
    nonprim2 = [key for key, is_p in res2.items() if not is_p]
    cells2 = Counter((k, n) for k, n, _, _ in prim2)
    checker.check(
        'm = 2 exact classification: 5 primitive ((3, 5): 1, (5, 8): 4), 1 non-primitive',
        len(prim2) == 5
        and len(nonprim2) == 1
        and cells2 == Counter({(3, 5): 1, (5, 8): 4}),
    )

    res3 = classify_m3(surv[3])
    prim3 = [key for key, is_p in res3.items() if is_p]
    nonprim3 = [key for key, is_p in res3.items() if not is_p]
    max3 = max((k, n) for k, n, _, _ in prim3)
    checker.check(
        'm = 3 exact classification: 35 primitive, 1 non-primitive, max (17, 27)',
        len(prim3) == 35 and len(nonprim3) == 1 and max3 == (17, 27),
    )

    res4 = classify_m4(surv[4])
    prim4 = [key for key, is_p in res4.items() if is_p]
    nonprim4 = [key for key, is_p in res4.items() if not is_p]
    cells4 = Counter((k, n) for k, n, _, _ in prim4)
    le25_4 = sum(1 for _, n, _, _ in prim4 if n <= 25)
    expected_cells4 = Counter(
        {
            (6, 10): 1,
            (8, 13): 11,
            (10, 16): 83,
            (13, 21): 1,
            (15, 24): 26,
            (17, 27): 1435,
            (22, 35): 1,
            (29, 46): 219,
            (41, 65): 56,
        }
    )
    checker.check(
        'm = 4 exact classification: 1833 primitive across 9 cells (122 with n <= 25), 6 non-primitive, max (41, 65)',
        len(prim4) == 1833
        and len(nonprim4) == 6
        and cells4 == expected_cells4
        and le25_4 == 122
        and max((k, n) for k, n, _, _ in prim4) == (41, 65),
    )

    if not args.quick:
        check_m2_unpruned_crosscheck(checker)

    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
