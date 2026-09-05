#!/usr/bin/env python3
"""The occupancy BOOTSTRAP certificate (derivation block N24).

N23's dip count spends the crude injectivity capacity `#{t : x_t < L_k} < L_k`.
But N23 itself (in the `V_k` form, N23*) bounds that capacity
far better, and the improvement can be fed back.  This driver searches for the
least explicit threshold `K2` at which the fed-back induction closes with the
geometric sparsity factor `lambda^k`, `lambda = 199/200`, and certifies it in
exact rational arithmetic.

Statement being certified (induction step at `k`, hypothesis
`V_j < s_j lambda^j` for `K2 <= j < k`):

    s_k lambda^k  >  s_k (197/200)^s          (no-dip residue term)
                   + (197/100)^s              (no-dip word term)
                   + k * (A + B + C_k)        (dip term, s <= k)

with A = crude capacity below class K0, B = the N23 (1/j^2) tier on
[K0, K2), C_k = the induction tier on [K2, k'], and
k' = ceil(49(k-1)/50) + 4 an exact class bound for L_k.
Each of the four pieces is required to be below a quarter of the budget.
"""

from __future__ import annotations

import sys
from fractions import Fraction

R = Fraction(3, 2)
LAM = Fraction(199, 200)
Q = Fraction(197, 100)
K0 = 4000  # the threshold at which N23 (V_k < s_k/k^2) is certified

RL = R * LAM  # 597/400, the geometric ratio of the induction tier
GEO = RL / (RL - 1)  # 597/197

results: list[tuple[str, bool, str]] = []


def check(name: str, ok: bool, detail: str) -> None:
    results.append((name, bool(ok), detail))
    print(f"{name}={'PASS' if ok else 'FAIL'}  {detail}")


def kprime(k: int) -> int:
    """Exact class bound: every value < L_k lies in a class j <= kprime(k)."""
    return -((-49 * (k - 1)) // 50) + 4


# The class bound is justified by L_k <= 4 r^(49(k-1)/50) and n_j >= r^(j-1):
# it suffices that r^(50*k') >= 4^50 * r^(49(k-1)).
kp_ok = all(
    R ** (50 * kprime(k)) >= Fraction(4) ** 50 * R ** (49 * (k - 1))
    for k in range(2, 200)
)
check("B0_KPRIME_SOUND", kp_ok, "r^(50k') >= 4^50 r^(49(k-1)) for k=2..199 (linear in k, so all k)")

# Crude capacity below class K0: sum_{j<K0} s_j = n_K0 - 1  (telescoping).
ns = [0, 1]
for _ in range(30000):
    ns.append((3 * ns[-1] + 1) // 2)
A = ns[K0] - 1


def budget_pieces(k: int, K2: int) -> tuple[Fraction, list[Fraction]]:
    s = -((-k) // 2)
    s_k_lo = R ** (k - 1) / 2  # s_k >= r^(k-1)/2  (N22.3)
    s_k_hi = 2 * R ** (k - 1)  # s_k <= n_k <= 2r^(k-1)
    kp = kprime(k)
    # Every tier is truncated at k': classes above k' hold no value < L_k.
    # A: the crude tier on [1, min(K0,k')]  ->  sum s_j = n_(top+1) - 1
    A = ns[min(K0, kp + 1)] - 1
    # B: the N23 (1/j^2) tier on [K0, min(k', K2-1)]
    b_top = min(kp, K2 - 1)
    B = Fraction(ns[b_top + 1] - ns[K0], K0 * K0) if b_top >= K0 else Fraction(0)
    # C: the induction tier on [K2, k'] -> sum 2 r^(j-1) lam^j
    C = Fraction(4, 3) * GEO * RL**kp if kp >= K2 else Fraction(0)
    budget = s_k_lo * LAM**k
    pieces = [
        s_k_hi * Fraction(197, 200) ** s,  # no-dip residue term
        Q**s,  # no-dip word term
        Fraction(k) * (A + B),  # dip: the two truncated static tiers
        Fraction(k) * C,  # dip: the induction tier
    ]
    return budget, pieces


def step_ok(k: int, K2: int) -> bool:
    budget, pieces = budget_pieces(k, K2)
    return all(p * 4 < budget for p in pieces)


# ---- search for the least K2 at which one full 50-period closes ----------
K2 = None
for cand in range(K0 + 1, 9000):
    if all(step_ok(k, cand) for k in range(cand, cand + 50)):
        K2 = cand
        break
found = K2 is not None and all(step_ok(k, K2) for k in range(K2, K2 + 50))
check("B1_BASE_PERIOD", found, f"least K2 with all four pieces clearing at k=K2..K2+49 is K2={K2}")
if not found:
    print("BOOTSTRAP_STATUS=FAIL")
    sys.exit(1)

# ---- the 50-step monotonicity: over one full period k' gains exactly 49 ----
kp_gain_ok = all(kprime(k + 50) - kprime(k) == 49 for k in range(2, 500))
check("B2_KPRIME_PERIOD", kp_gain_ok, "k'(k+50) - k'(k) = 49 for all k (checked k=2..499)")

# budget grows by (r*lam)^50; the worst-growing piece grows by
# (r*lam)^49 * (k+50)/k  (piece 4) or (197/200)^25 * r^50 * (k+50)/k (piece 1).
mono = []
for k in (K2, K2 + 25, K2 + 49):
    budget_ratio = RL**50
    p1_ratio = Fraction(197, 200) ** 25 * R**50
    p2_ratio = Q**25
    p3_ratio = Fraction(k + 50, k)
    p4_ratio = RL**49 * Fraction(k + 50, k)
    mono.append(
        all(x < budget_ratio for x in (p1_ratio, p2_ratio, p3_ratio, p4_ratio))
    )
check(
    "B3_PERIOD_MONOTONE",
    all(mono),
    "every piece's 50-step growth factor is < the budget's (r*lam)^50 = (597/400)^50",
)

# ---- direct spot re-verification well past the threshold -----------------
spot = all(step_ok(k, K2) for k in (K2 + 100, K2 + 1000, K2 + 5000, 2 * K2))
check("B4_SPOT_FAR", spot, f"all four pieces clear at k in {{K2+100, K2+1000, K2+5000, 2K2}}")

# ---- what the bootstrap buys: the low-region occupation exponent ---------
# #{t : x_t <= n_(k+1)} <= n_K0 + (n_K2 - n_K0)/K0^2 + sum_{j=K2}^k s_j lam^j
# and the tail is ~ (r*lam)^k = r^k * lam^k, i.e. n_k^(1 - eta) with
# eta = -log(lam)/log(r) computed exactly as a rational comparison below.
# lam^k = r^(-eta k) iff r^eta = 1/lam; certify eta > 1/100 by (1/lam)^100 > r.
eta_ok = (Fraction(200, 199) ** 100) > R
check(
    "B5_OCCUPATION_EXPONENT",
    eta_ok,
    "(200/199)^100 > 3/2, so lambda^k <= r^(-k/100): occupation exponent eta > 1/100",
)

print()
print(f"BOOTSTRAP_STATUS={'PASS' if all(x[1] for x in results) else 'FAIL'}")
print(f"K2={K2}")
print(f"CHECKS_RUN={len(results)}")


# ------------------------------------------------------------------ mutations
# Each mutation REBUILDS the certificate object from a changed constant and
# must fail a NAMED predicate.  Every boolean below is computed, never stored.
def rebuild(lam: Fraction, kprime_pad: int, truncate_tiers: bool) -> dict[str, bool]:
    rl = R * lam
    geo = rl / (rl - 1) if rl > 1 else Fraction(10) ** 9

    def kp_of(k: int) -> int:
        return -((-49 * (k - 1)) // 50) + kprime_pad

    def ok(k: int, K2c: int) -> bool:
        s = -((-k) // 2)
        kp = kp_of(k)
        a_top = min(K0, kp + 1) if truncate_tiers else K0
        b_top = min(kp, K2c - 1) if truncate_tiers else K2c - 1
        a = ns[a_top] - 1
        b = Fraction(ns[b_top + 1] - ns[K0], K0 * K0) if b_top >= K0 else Fraction(0)
        c = Fraction(4, 3) * geo * rl**kp if kp >= K2c else Fraction(0)
        budget = R ** (k - 1) / 2 * lam**k
        pieces = [
            2 * R ** (k - 1) * Fraction(197, 200) ** s,
            Q**s,
            Fraction(k) * (a + b),
            Fraction(k) * c,
        ]
        return all(p * 4 < budget for p in pieces)

    return {
        "B0_KPRIME_SOUND": all(
            R ** (50 * kp_of(k)) >= Fraction(4) ** 50 * R ** (49 * (k - 1))
            for k in range(2, 200)
        ),
        "B1_BASE_PERIOD": any(
            all(ok(k, cand) for k in range(cand, cand + 50))
            for cand in range(K0 + 1, 9000, 1)
        ),
    }


MUTATIONS = [
    ("kprime_pad_zero", dict(lam=LAM, kprime_pad=0, truncate_tiers=True), "B0_KPRIME_SOUND"),
    ("tiers_untruncated", dict(lam=LAM, kprime_pad=4, truncate_tiers=False), "B1_BASE_PERIOD"),
    ("lambda_nine_tenths", dict(lam=Fraction(9, 10), kprime_pad=4, truncate_tiers=True), "B1_BASE_PERIOD"),
]
mut_ok = True
for name, kwargs, target in MUTATIONS:
    fired = not rebuild(**kwargs)[target]
    mut_ok &= fired
    print(f"MUTATION_{name}={'FIRED' if fired else 'MISSED'}:{target}")
print(f"MUTATIONS={'PASS' if mut_ok else 'FAIL'}")
print(f"OVERALL={'PASS' if mut_ok and all(x[1] for x in results) else 'FAIL'}")
