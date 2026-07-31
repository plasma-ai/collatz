#!/usr/bin/env python3
"""Exact price of a non-enumerative unit-shift overlap bound."""
from fractions import Fraction
from math import comb
import json

# The 46 signed-state coordinates and the elementary upper bound on the
# number of source configurations are both fixed by the (7,5) exemplar.
N = 46
SOURCE_CONFIGURATION_BOUND = 32_444
X = Fraction(1, 160_000)  # exp(-4*pi) < exp(-12) < X
VECTORS = {1: 2*N, 2: 4*comb(N, 2), 3: 8*comb(N, 3)}

# As in certificate_probe.py, split the norm >= 4 tail into {0,+/-1}
# vectors of support >= 4 and vectors with some coordinate of size >= 2.
tail01 = (1 + 2*X)**N - sum(
    Fraction(comb(N, r)) * (2*X)**r for r in range(4)
)
theta_hi = 1 + 2*X/(1-X)
tail_big = N * (2*X**4/(1-X**5)) * theta_hi**(N-1)

# Leave the norm-one pair mass M1 as the sole structural input.  Bound all
# norm-two and norm-three pair counts, and every tail pair count, merely by
# the total number of source configurations.
other = SOURCE_CONFIGURATION_BOUND * (
    VECTORS[2]*X**2 + VECTORS[3]*X**3 + tail01 + tail_big
)
threshold = (1-other)/X
# Largest integer M1 satisfying M1*X + other < 1 (strictly).
max_m1 = (threshold.numerator - 1)//threshold.denominator
uniform_per_shift = max_m1//VECTORS[1]
assert VECTORS[1]*uniform_per_shift <= max_m1
assert Fraction(VECTORS[1]*uniform_per_shift)*X + other < 1
assert Fraction(VECTORS[1]*(uniform_per_shift+1))*X + other >= 1

out = {
    "arithmetic": "exact rational",
    "dimension": N,
    "source_configuration_bound": SOURCE_CONFIGURATION_BOUND,
    "gaussian_majorant_x": [X.numerator, X.denominator],
    "vectors_by_norm_sq": VECTORS,
    "non_unit_contribution_upper": {
        "numerator": str(other.numerator),
        "denominator": str(other.denominator),
        "decimal": f"{float(other):.18g}",
    },
    "max_total_unit_shift_pair_mass": max_m1,
    "sufficient_uniform_overlap_bound_for_each_of_92_shifts": uniform_per_shift,
    "trivial_total_unit_shift_pair_mass": SOURCE_CONFIGURATION_BOUND*VECTORS[1],
    "improvement_factor_needed_over_trivial":
        f"{float(Fraction(SOURCE_CONFIGURATION_BOUND*VECTORS[1], max_m1)):.12g}",
    "certificate_reduction": (
        "If every signed coordinate shift has at most 1730 source residues "
        "in its translated target window, then the s=1/2 theta aggregate is <1."
    ),
}
print(json.dumps(out, indent=2, sort_keys=True))
