#!/usr/bin/env python3
"""CONVERGE 135.1 addendum: the exact reach of the dossier's own Chernoff constant.

The dossier records delta2 = 199/200.  That number is NOT the source's
Chernoff exponent: it is the corpus's own conversion of the certified
nats-form bound r <= e^{-1/200} into base two, done as
e^{-N/200} <= 2^{-N/200}, which throws away the factor 1/ln 2 = 1.4427.

This script establishes, in exact integer arithmetic:

  1. r^20 = A = 10^20/(9^9 * 11^11) is exactly the OPTIMAL Chernoff tilt
     at the dossier's threshold q >= 11N/20 (tilt y = theta/(1-theta) = 11/9),
     so no better exponent exists at that threshold;
  2. the largest usable integer q with r <= 2^{-1/q}: q = 139 holds and
     q = 138 fails, so the sharp integer-denominator exponent from the
     recorded threshold is delta2* = 138/139, not 199/200;
  3. the weaker but purely dossier-internal route (its own printed
     certificates r <= e^{-1/200} and ln 2 < 7/10) already gives 139/140;
  4. every downstream consumer still closes at 138/139: the collapse
     coefficient 8, the k^{4/5} small-n term, the b1 geometric certificate;
  5. the hard ceiling: delta1 = 1/20 caps the emptied strip at (1, 20/19)
     no matter how far the Chernoff exponent is pushed.

Standard library only, no floating point in any load-bearing check.
"""

from __future__ import annotations

import json
import sys
from fractions import Fraction

A_NUM, A_DEN = 10**20, 9**9 * 11**11
A = Fraction(A_NUM, A_DEN)
out: dict[str, object] = {}

# ---- 1. optimal tilt identity -------------------------------------------
theta = Fraction(11, 20)
y = theta / (1 - theta)
tilt_form = (Fraction(1, 2) * (1 + y)) ** 20 / y ** (theta * 20)
out["optimal_tilt"] = {
    "theta": str(theta),
    "y_equals_theta_over_1_minus_theta": str(y),
    "A_equals_((1+y)/2)^20 / y^(11)": tilt_form == A,
    "A": f"{A_NUM}/{A_DEN}",
}

# ---- 2. sharp integer q with r <= 2^{-1/q}, i.e. A^q <= 2^{-20} ----------
def r_le_two_pow_minus_1_over(q: int) -> bool:
    """A^q <= 2^-20  <=>  10^(20q) * 2^20 <= (9^9*11^11)^q."""
    return A_NUM**q * (1 << 20) <= A_DEN**q


sweep = {q: r_le_two_pow_minus_1_over(q) for q in range(135, 143)}
sharp_q = min(q for q, ok in sweep.items() if ok)
out["sharp_exponent"] = {
    "q_sweep_A^q_le_2^-20": {str(k): v for k, v in sweep.items()},
    "sharp_q": sharp_q,
    "sharp_delta2": str(Fraction(sharp_q - 1, sharp_q)),
    "sharp_strip_sup": str(Fraction(sharp_q, sharp_q - 1)),
    "recorded_delta2": "199/200",
    "recorded_strip_sup": "200/199",
    "q_minus_one_fails": not sweep[sharp_q - 1],
}

# ---- 3. dossier-internal route (only its own printed certificates) ------
# b2 certifies r <= e^{-1/200} and ln 2 < 7/10.  Then
# e^{-1/200} = 2^{-1/(200 ln 2)} <= 2^{-1/140} because 200*(7/10) = 140.
out["dossier_internal_route"] = {
    "200_times_7_over_10": str(200 * Fraction(7, 10)),
    "delta2_from_own_certificates": "139/140",
    "strip_sup_from_own_certificates": "140/139",
    "needs_only_b2_printed_certificates": True,
}

# ---- 4. downstream consumers at the sharpened exponent -------------------
sharp_beta = Fraction(sharp_q - 1, sharp_q)
consumers = {
    "collapse_needs_19/20_le_beta": Fraction(19, 20) <= sharp_beta,
    "small_n_term_needs_4/5_le_beta": Fraction(4, 5) <= sharp_beta,
    "summability_needs_beta_lt_1": sharp_beta < 1,
    # b1's geometric certificate at the new exponent: 2^{-j/139} <= (277/278)^j
    "b1_certificate_2*277^139_ge_278^139": 2 * 277**sharp_q >= 278**sharp_q,
    # and the 139/140 variant's certificate, for the conservative route
    "b1_certificate_2*279^140_ge_280^140": 2 * 279**140 >= 280**140,
}
out["downstream_consumers"] = {k: bool(v) for k, v in consumers.items()}

# ---- 5. the delta1 ceiling ----------------------------------------------
delta1 = Fraction(1, 20)
out["strip_ceiling"] = {
    "one_minus_delta1": str(1 - delta1),
    "binding_exponent_is_max(1-delta1, delta2)": str(max(1 - delta1, sharp_beta)),
    "hard_strip_sup_ceiling": str(1 / (1 - delta1)),
    "sharpened_strip_is_below_ceiling": Fraction(sharp_q, sharp_q - 1) < 1 / (1 - delta1),
}

# ---- 6. crossing chart at the sharpened exponent ------------------------
def violation_bits(c: Fraction, j: int, beta: Fraction) -> int:
    e = (j - 2) * c.denominator // c.numerator - 3
    shift = beta.numerator * j // beta.denominator + 1
    return (e + 1) - ((8 * (j + 1)).bit_length() + shift)


chart = []
for c in (
    Fraction(200, 199),   # old critical exponent -> now strictly inside
    Fraction(1006, 1000),
    Fraction(1007, 1000),
    Fraction(sharp_q, sharp_q - 1),   # new critical exponent
    Fraction(1008, 1000),             # outside the new strip
):
    chart.append(
        {
            "c": str(c),
            "inside_old_strip": c < Fraction(200, 199),
            "inside_new_strip": c < Fraction(sharp_q, sharp_q - 1),
            "violation_bits_old_beta_J1e8": violation_bits(c, 10**8, Fraction(199, 200)),
            "violation_bits_new_beta_J1e8": violation_bits(c, 10**8, sharp_beta),
        }
    )
out["crossing_chart"] = chart

json.dump(out, sys.stdout, indent=2)
print()
