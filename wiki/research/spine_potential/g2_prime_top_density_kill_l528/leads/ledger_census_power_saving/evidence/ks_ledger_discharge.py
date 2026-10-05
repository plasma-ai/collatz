#!/usr/bin/env python3
"""Does the per-window census discharge L565's CONCLUSION outright?

L565's target is  sum_j j R_j 2^{-j} < infinity,  with R_j the level-j run
count = entry count into B_j = [2^j, 2^{j+1}) (L343(c)'s own parenthetical).

Chain under test:
  (1) each entry into B_j occurs at an odd point with value in B_j, and
      distinct entries carry distinct values on a divergent orbit
      (L325(a), tier 1: pairwise distinct values) -- so R_j <= V_j, with
      multiplicity exactly one and no allocation/disjointness needed;
  (2) V_j = #odd points in B_j <= N_j = #(orbit values in B_j);
  (3) WINDOW-FLOOR: N_j <= 8(j+1)2^{beta j} for j >= 29;
  (4) head j = 2..28: R_j <= 2^{j-1} (the odd integers of B_j);
  (5) hence sum_j j R_j 2^{-j} <= HEAD + 8 sum_{j>=29} j(j+1) r^j,
      r = 2^{-(1-beta)} < 1.

Exact closed form used for the tail:
  sum_{j>=J0} j(j+1) r^j
    = r^{J0} [ r(1+r)/(1-r)^3 + (2J0+1) r/(1-r)^2 + J0(J0+1)/(1-r) ],
which follows from sum_{j>=0} j(j+1)r^j = 2r/(1-r)^3 by shifting the index.

Negative control: FLOOR's summed form alone cannot buy the factor j.
"""

from __future__ import annotations

import json
import sys
from fractions import Fraction

out: dict[str, object] = {}


def jj1_tail(J0: int, r: Fraction) -> Fraction:
    """Exact sum_{j>=J0} j(j+1) r^j."""
    return r**J0 * (
        r * (1 + r) / (1 - r) ** 3
        + (2 * J0 + 1) * r / (1 - r) ** 2
        + Fraction(J0 * (J0 + 1)) / (1 - r)
    )


# closed-form self-check at J0 = 0 against the direct identity 2r/(1-r)^3
r_test = Fraction(1, 3)
out["closed_form_self_check"] = {
    "J0=0 closed form": str(jj1_tail(0, r_test)),
    "identity 2r/(1-r)^3": str(2 * r_test / (1 - r_test) ** 3),
    "agree": jj1_tail(0, r_test) == 2 * r_test / (1 - r_test) ** 3,
    "brute_force_first_400_terms": float(
        sum(Fraction(j * (j + 1)) * r_test**j for j in range(0, 400))
    ),
}

for beta, label, r in (
    (Fraction(199, 200), "199/200", Fraction(399, 400)),   # b1's own certificate
    (Fraction(138, 139), "138/139", Fraction(277, 278)),   # 2*277^139 >= 278^139
):
    head = sum(Fraction(j, 2) for j in range(2, 29))       # j * 2^{j-1} * 2^{-j}
    body = 8 * jj1_tail(29, r)
    total = head + body
    out[f"beta_{label}"] = {
        "r_upper_bracket_for_2^-(1-beta)": str(r),
        "head_j_2_to_28": str(head),
        "body_bound_8*sum_{j>=29}j(j+1)r^j": float(body),
        "ABSOLUTE_bound_on_sum_j_jR_j_2^-j": float(total),
        "converges": r < 1,
    }

# every polynomial moment is affordable, not just the factor j
moments = {}
for m in (1, 2, 3, 5):
    r = Fraction(277, 278)
    # sum_{j>=29} j^m (j+1) r^j <= (j^m factor) -- crude: bound j^m by
    # j(j+1)...  use the derivative trick numerically in floats instead.
    rf = float(r)
    moments[f"m={m}"] = sum((j**m) * (j + 1) * rf**j for j in range(29, 60_000))
out["polynomial_moments_8*sum_j^m(j+1)r^j"] = {
    k: 8 * v for k, v in moments.items()
}

# ---- negative control: FLOOR's summed form cannot buy the factor j -------
# L325(c)(5): FLOOR <=> sum_j V_j 2^{-j} < infinity.  Take V_j = 2^j/j^2:
#   sum_j V_j 2^{-j} = sum 1/j^2 = pi^2/6 - 1 < infinity   (FLOOR-admissible)
#   sum_j j V_j 2^{-j} = sum 1/j = infinity                (L565's target FAILS)
h = lambda n: sum(1.0 / j for j in range(2, n + 1))
out["negative_control_V_j_equals_2^j_over_j^2"] = {
    "sum_V_j_2^-j (= sum 1/j^2, j>=2)": sum(1.0 / (j * j) for j in range(2, 10**6)),
    "sum_j_V_j_2^-j at 1e5": h(10**5),
    "sum_j_V_j_2^-j at 1e6": h(10**6),
    "sum_j_V_j_2^-j at 1e7": h(10**7),
    "diverges_logarithmically": h(10**7) - h(10**6) > 2.0,
    "conclusion": (
        "FLOOR alone admits a V_j profile with sum_j V_j 2^-j finite and "
        "sum_j j V_j 2^-j infinite: the factor j is exactly what the "
        "per-window power saving buys, and what L565's five clauses were "
        "assembled to buy"
    ),
}

# and the census excludes that control profile outright
first = None
for j in range(29, 20001):
    if 8 * (j + 1) * (1 << (138 * j // 139)) < (1 << j) // (j * j):
        first = j
        break
out["census_cap_beats_the_control_profile_from_J"] = first

json.dump(out, sys.stdout, indent=2)
print()
