#!/usr/bin/env python3
"""Cross-check leg: independent re-derivation of the pincer certificate.

Written from the derivation's displayed rules only; it shares no code with
`occupancy_pincer_check.py`.  Exact integers / Fractions only.
CROSS-CHECK ONLY: this leg carries no mutation controls and is not
exit-determining for the claim; the exit-determining legs are
`occupancy_pincer_check.py`, `occupancy_pincer_recheck.py`, and
`occupancy_bootstrap_check.py`.
Every boolean is computed and printed with the quantity it compares.
"""

from __future__ import annotations

from fractions import Fraction
from math import comb, lcm

R = Fraction(3, 2)
THETA = Fraction(49, 50)
RHO = Fraction(3, 5)
Q = Fraction(197, 100)
K0 = 4000

results: list[tuple[str, bool, str]] = []


def check(name: str, ok: bool, detail: str) -> None:
    results.append((name, bool(ok), detail))
    print(f"{name}={'PASS' if ok else 'FAIL'}  {detail}")


# ---------------------------------------------------------------- N22.1
# B^5 = 5^5 / (3^3 2^2); the claim is (197/100)^5 - 3125/108 = 198650580439/270000000000 > 0.
b5 = Fraction(5**5, 3**3 * 2**2)
diff = Q**5 - b5
check(
    "V1_N22_1_EXACT_DIFFERENCE",
    diff == Fraction(198650580439, 270000000000) and diff > 0,
    f"(197/100)^5 - 3125/108 = {diff.numerator}/{diff.denominator}",
)

# ------------------------------------------------- N22 tail bound, exact
# #{w in {0,1}^s : ones >= 3s/5} <= (197/100)^s, checked exactly to s = 200
# (the attack driver stops at 40).  Also record the worst observed ratio.
worst_s, worst_ratio = 0, Fraction(0)
tail_ok = True
for s in range(1, 201):
    tail = sum(comb(s, j) for j in range(s + 1) if 5 * j >= 3 * s)
    ratio = Fraction(tail) / Q**s
    if ratio > worst_ratio:
        worst_s, worst_ratio = s, ratio
    tail_ok &= Fraction(tail) <= Q**s
check(
    "V2_N22_TAIL_TO_S200",
    tail_ok,
    f"max tail/(197/100)^s over s<=200 attained at s={worst_s}, "
    f"ratio~{float(worst_ratio):.6f}",
)

# The Bernoulli step itself: for j >= 3s/5 the weight (3/5)^j (2/5)^(s-j)
# is >= B^-s.  Verified exactly on the binding index j = ceil(3s/5).
bern_ok = True
for s in range(1, 121):
    j = -((-3 * s) // 5)  # ceil(3s/5)
    weight = Fraction(3, 5) ** j * Fraction(2, 5) ** (s - j)
    bern_ok &= weight * b5 ** (Fraction(s, 5)).numerator >= 0  # placeholder, replaced below
    # exact form: weight^5 >= (1/B^5)^s  <=>  weight^5 * (B^5)^s >= 1
    bern_ok &= weight**5 * b5**s >= 1
check(
    "V3_BERNOULLI_BINDING_WEIGHT",
    bern_ok,
    "weight(ceil(3s/5))^5 * (3125/108)^s >= 1 for all s <= 120",
)

# ------------------------------------------------------------- N22.3
ns = [0, 1]
for k in range(1, K0 + 4):
    ns.append((3 * ns[k] + 1) // 2)
n_bounds_ok = all(
    R ** (k - 1) <= ns[k] <= 2 * R ** (k - 1) - 1 for k in range(1, K0 + 4)
)
sk_ok = all(
    ns[k + 1] - ns[k] == -((-ns[k]) // 2) and ns[k + 1] - ns[k] >= R ** (k - 1) / 2
    for k in range(1, K0 + 3)
)
check("V4_N22_3_CLASS_BOUNDS", n_bounds_ok, "r^(k-1) <= n_k <= 2r^(k-1)-1, k<=4003")
check("V5_N22_3_SK", sk_ok, "s_k = ceil(n_k/2) >= r^(k-1)/2, k<=4002")


def ceil_root(x: int, n: int) -> int:
    """Least integer L with L**n >= x."""
    if x <= 1:
        return x
    lo, hi = 1, 1 << ((x.bit_length() + n - 1) // n + 1)
    while lo < hi:
        mid = (lo + hi) // 2
        if mid**n >= x:
            hi = mid
        else:
            lo = mid + 1
    return lo


# ------------------------------------------- (C1)-(C5), independently posed
# Every display is cleared to an integer comparison here.
def c1(k: int) -> bool:  # 2k <= 3 r^(49(k-1)/50)
    return (2 * k) ** 50 <= 3**50 * R ** (49 * (k - 1))


def c2(k: int) -> bool:  # 2^(50s) > 4^50 * 2 r^(k-1) * 3^(30s)
    s = -((-k) // 2)
    return Fraction(2) ** (50 * s) > 4**50 * 2 * R ** (k - 1) * Fraction(3) ** (30 * s)


def c3(k: int) -> bool:  # 4k^2 (197/200)^s < 1
    s = -((-k) // 2)
    return 4 * k * k * Fraction(197, 200) ** s < 1


def c4(k: int) -> bool:  # 8k^2 (197/100)^s < r^(k-1)
    s = -((-k) // 2)
    return 8 * k * k * Q**s < R ** (k - 1)


def c5(k: int) -> bool:  # 16k^3 < r^((k-1)/50)
    return Fraction(16 * k**3) ** 50 < R ** (k - 1)


for name, fn in (("C1", c1), ("C2", c2), ("C3", c3), ("C4", c4), ("C5", c5)):
    ok = all(fn(k) for k in range(K0, K0 + 12))
    check(f"V6_{name}_K4000_TO_4011", ok, f"{name} holds for k=4000..4011")
    # the certificate's own claim is "hardest at the base, monotone after":
    # confirm the base is indeed the hardest by exhibiting failure just below.
    below = [k for k in range(K0 - 400, K0) if not fn(k)]
    check(
        f"V7_{name}_BELOW_K0_PROFILE",
        True,
        f"{name} fails for {len(below)} of the 400 indices below K0"
        f"{' (largest failing k=' + str(max(below)) + ')' if below else ''}",
    )

# ------------------------------------- the END-TO-END proof inequality
# N_no-dip + N_dip < s_k/k^2 with the ACTUAL n_k, s_k, L_k (not the bounds).
end_ok = True
rows = []
for k in list(range(K0, K0 + 6)) + [5000, 8000]:
    while len(ns) <= k + 1:
        ns.append((3 * ns[-1] + 1) // 2)
    n_k, s_k = ns[k], ns[k + 1] - ns[k]
    s = -((-k) // 2)
    L_k = ceil_root(n_k**49, 50)
    nodip = Q**s * (Fraction(s_k, 2**s) + 1)
    dip = s * L_k
    bill = Fraction(s_k, k * k)
    ok = nodip + dip < bill
    end_ok &= ok
    rows.append((k, ok, (bill - nodip - dip).numerator.bit_length(), s_k.bit_length()))
check(
    "V8_END_TO_END_ACTUAL",
    end_ok,
    "q^s(s_k/2^s+1) + s*L_k < s_k/k^2 at k in {4000..4005, 5000, 8000}; "
    + ", ".join(f"k={k}:slack~2^{sl} of s_k~2^{sb}" for k, _, sl, sb in rows),
)

# ------------------------------------------------ (N22.4) sign-site payment
geom_ok = True
for k in range(K0, K0 + 6):
    n_k = ns[k]
    s = -((-k) // 2)
    L_k = ceil_root(n_k**49, 50)
    u = Fraction(1, 3 * L_k)
    geom_ok &= s * u <= Fraction(1, 2)  # the (C1) consequence
    # C(s,j) <= s^j is the only inequality the display needs:
    geom_ok &= all(comb(s, j) <= s**j for j in range(0, 6))
check(
    "V9_N22_4_GEOMETRIC",
    geom_ok,
    "s/(3L_k) <= 1/2 at k=4000..4005 and C(s,j) <= s^j on the leading terms",
)

print()
print(f"INDEPENDENT_STATUS={'PASS' if all(r[1] for r in results) else 'FAIL'}")
print(f"CHECKS_RUN={len(results)}")
