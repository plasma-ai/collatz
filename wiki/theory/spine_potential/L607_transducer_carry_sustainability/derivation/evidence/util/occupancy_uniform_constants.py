#!/usr/bin/env python3
"""Cross-check leg: the UNIFORM explicit constants the pincer gives (N23**).

The pincer's first-pass presentation bounded the offset discrepancy with an
orbit-dependent constant.  The counting proves more: because a
divergent orbit is injective, W_k <= V_k <= s_k for EVERY k, so the classes
below the certificate threshold contribute a bounded total, and the classes
above contribute a convergent tail.  Exact rational arithmetic throughout.
"""
from fractions import Fraction

R, LAM, K0, K2 = Fraction(3, 2), Fraction(199, 200), 4000, 4078

ns = [0, 1]
for _ in range(K2 + 10):
    ns.append((3 * ns[-1] + 1) // 2)

# ---- tier 1: k < K2, crude W_k <= s_k = ceil(n_k/2); d_i < 3/y_i <= 3/n_k
head = sum(Fraction(3 * (-((-ns[k]) // 2)), ns[k]) for k in range(1, K2))
# ---- tier 2: k >= K2, W_k <= V_k < s_k lam^k <= n_k lam^k
tail = 3 * LAM**K2 / (1 - LAM)
total = head + tail
print(f"HEAD_k_lt_K2  = {float(head):.6f}   (exact rational, {K2-1} terms)")
print(f"TAIL_k_ge_K2  = {float(tail):.6e}")
print(f"DRIFT_BOUND   = {float(total):.6f}")
print(f"DRIFT_BOUND_INTEGER_CEILING = {-((-total.numerator)//total.denominator)}")
# N16.1: |D_N + Drift_N| < 2, Drift_N nondecreasing in [0, total]
print(f"DISCREPANCY_BOUND |D_N| < {-((-total.numerator)//total.denominator) + 2}")

# ---- N23-only version (no bootstrap): tail = sum_{k>=K0} 3/k^2
tail23 = sum(Fraction(3, k * k) for k in range(K0, 200000))
head23 = sum(Fraction(3 * (-((-ns[k]) // 2)), ns[k]) for k in range(1, K0))
print(f"N23_ONLY_DRIFT_BOUND ~ {float(head23 + tail23):.6f} (tail truncated at 2e5, "
      f"true tail < {float(Fraction(3, K0 - 1)):.6f})")

# ---- the low-region occupation constant:
# #{t : x_t < n_(k+1)} <= (n_K2 - 1) + sum_{j=K2}^{k} s_j lam^j
#                      <= n_K2 + (4/3)(rlam/(rlam-1)) (r lam)^k
RL = R * LAM
occ_c = Fraction(4, 3) * RL / (RL - 1)
print(f"OCCUPATION: #(t : x_t < n_(k+1)) <= n_K2 + {occ_c} * (597/400)^k")
print(f"   (597/400)^k = r^k * lam^k, and (200/199)^100 > 3/2 gives lam^k <= r^(-k/100),")
print(f"   so the bound is n_K2 + {float(occ_c):.4f} * n_k^(1 - eta), eta > 1/100 exactly.")

# eta exactly: lam = r^(-eta) => eta = log(1/lam)/log(r); certify eta > 1/100
print(f"ETA_CERTIFICATE (200/199)^100 > 3/2 : {(Fraction(200,199)**100) > R}")
print(f"ETA_CERTIFICATE (200/199)^101 > 3/2 : {(Fraction(200,199)**101) > R}")
print(f"ETA_UPPER (200/199)^70 > 3/2 : {(Fraction(200,199)**70) > R}")
