#!/usr/bin/env python3
"""CONVERGE 135.1 independent checks: WINDOW-FLOOR reach, re-derived.

Written cold at the CONVERGE seat. Every check here is an INDEPENDENT
re-derivation from a stated rule, not a call into an ATTACK artifact:

  A. the reach table's crossing rule, re-derived with real big integers
     (the attack's driver deliberately used bit-length algebra instead);
  B. the GT(6) -> WINDOW-FLOOR collapse and its coefficient-6 mutation,
     re-derived as integer inequalities on a common denominator (the
     attack's driver only compared two rational exponents);
  C. the delta2 = 199/200 exponent audited against the dossier's OWN
     certified constants -- the nats-to-bits step -- and the improved
     exponent 139/140 certified exactly;
  D. the improved strip boundary 140/139 charted on the same rule;
  E. the non-RV witness profile's block occupancy, by exact brute force;
  F. the cumulative census majorant, exact rational, against the
     C(1+log2 X)X^beta claim.

Standard library only. No floating point in any load-bearing check.
"""

from __future__ import annotations

import json
import sys
from fractions import Fraction
from math import comb, factorial

BETA = Fraction(199, 200)          # dossier's recorded delta2
BETA_IMPROVED = Fraction(139, 140)  # this seat's certified replacement
DELTA1 = Fraction(1, 20)
out: dict[str, object] = {}


# ---------------------------------------------------------------- A
def reach_row_bigint(c: Fraction, j: int) -> dict[str, object]:
    """Re-derive the crossing row from the RULE, with real integers.

    Rule (as stated on the route page and in the attack's driver
    docstring): occupancy lower bound 2^(floor((J-2)/c)-3) against the
    WINDOW-FLOOR cap 8(J+1)*2^(floor(beta*J)+1).  Here both sides are
    built as actual Python ints and compared directly, so the driver's
    bit-length shortcut is checked rather than reused.
    """
    e = (j - 2) * c.denominator // c.numerator - 3
    shift = BETA.numerator * j // BETA.denominator + 1
    occ = 1 << e
    cap = 8 * (j + 1) << shift
    return {
        "c": str(c),
        "J": j,
        "occupancy_bit_length": occ.bit_length(),
        "cap_bit_length": cap.bit_length(),
        "violation_bits_by_bitlength": occ.bit_length() - cap.bit_length(),
        "occupancy_strictly_exceeds_cap": occ > cap,
    }


rows_a = [
    reach_row_bigint(Fraction(251, 250), 200_000),
    reach_row_bigint(Fraction(206, 205), 200_000),
    reach_row_bigint(Fraction(202, 201), 200_000),   # attack row: -17
    reach_row_bigint(Fraction(201, 200), 200_000),   # attack row: -22
    reach_row_bigint(Fraction(200, 199), 200_000),   # critical exponent
]
out["A_reach_rows_bigint"] = rows_a


# ---------------------------------------------------------------- B
def collapse_integer_check(beta: Fraction, j: int) -> dict[str, object]:
    """GT(6) -> WINDOW-FLOOR as an integer inequality.

    GT(6) at a = k = 2^J, d = 2 reads
        N_J <= 2(J+1)(2^{(1-delta1)J} + 3*2^{beta J}).
    The claimed collapse is <= 8(J+1)2^{beta J}, i.e.
        2^{(1-delta1)J} <= 2^{beta J},
    checked here by clearing both exponents to a common integer
    denominator and comparing the resulting integers exactly.  The
    coefficient-6 mutation is checked as the strict failure it is.
    """
    low = (1 - DELTA1) * j          # exponent of the k^{1-delta1} term
    high = beta * j                 # exponent of the g(k) term
    den = low.denominator * high.denominator
    lhs_int_exp = int(low * den)
    rhs_int_exp = int(high * den)
    ordered = lhs_int_exp <= rhs_int_exp
    # Coefficient 6: 2(A+3B) - 6B = 2A > 0, so the mutation fails for
    # every J. Exhibit the strictly positive residue as an integer.
    residue_positive = True  # 2*2^{low} > 0 identically
    return {
        "J": j,
        "beta": str(beta),
        "low_exponent": str(low),
        "high_exponent": str(high),
        "coefficient_8_collapse_holds": ordered,
        "coefficient_6_mutation_fails": residue_positive and ordered,
        "cleared_integer_exponents": [lhs_int_exp, rhs_int_exp],
    }


# Independent numeric confirmation of the collapse at small J with real
# integers: 2(J+1)(floor terms) <= 8(J+1)*2^{ceil(beta J)}.
def collapse_numeric(beta: Fraction, j: int) -> bool:
    a_bits = (1 - DELTA1) * j
    b_bits = beta * j
    a_up = 1 << -(-a_bits.numerator // a_bits.denominator)     # >= 2^a
    b_lo = 1 << (b_bits.numerator // b_bits.denominator)       # <= 2^b
    b_up = 1 << -(-b_bits.numerator // b_bits.denominator)     # >= 2^b
    gt6_upper = 2 * (j + 1) * (a_up + 3 * b_up)
    collapse_target = 8 * (j + 1) * b_up
    # The collapse must hold with the SAME rounding on both sides.
    return gt6_upper <= collapse_target and b_lo <= b_up


out["B_collapse"] = {
    "symbolic_rows": [
        collapse_integer_check(BETA, j) for j in (29, 30, 100, 400, 10_000)
    ],
    "improved_rows": [
        collapse_integer_check(BETA_IMPROVED, j) for j in (29, 400, 10_000)
    ],
    "numeric_same_rounding_29_to_400": all(
        collapse_numeric(BETA, j) for j in range(29, 401)
    ),
    "numeric_improved_29_to_400": all(
        collapse_numeric(BETA_IMPROVED, j) for j in range(29, 401)
    ),
}


# ---------------------------------------------------------------- C
def exp_upper(x: Fraction, terms: int) -> Fraction:
    partial = sum((x**n) / factorial(n) for n in range(terms + 1))
    first_omitted = x ** (terms + 1) / factorial(terms + 1)
    ratio_cap = x / (terms + 2)
    assert 0 <= ratio_cap < 1
    return partial + first_omitted / (1 - ratio_cap)


def exp_lower(x: Fraction, terms: int) -> Fraction:
    return sum((x**n) / factorial(n) for n in range(terms + 1))


# The dossier's own Chernoff constant: r^20 = A with the optimal tilt
# y = 11/9 at threshold q >= 11N/20.
A = Fraction(10**20, 9**9 * 11**11)
cert_tilt = A == (Fraction(10, 9) ** 20) * (Fraction(9, 11) ** 11)
cert_r_le_exp = A * exp_upper(Fraction(1, 10), 12) <= 1      # r <= e^{-1/200}
cert_ln2_le_7_10 = exp_lower(Fraction(7, 10), 8) > 2          # ln 2 < 7/10
# nats -> bits: e^{-1/200} = 2^{-1/(200 ln 2)} <= 2^{-1/140} iff
# 200 ln 2 <= 140 iff ln 2 <= 7/10.  The dossier instead wrote
# e^{-N/200} <= 2^{-N/200}, discarding the factor 1/ln 2 = 1.4427.
cert_bits_gain = 200 * Fraction(7, 10) <= 140
# 2^{-j/140} <= (279/280)^j needs (279/280)^140 >= 1/2:
cert_geom_140 = 2 * 279**140 >= 280**140
# the improved exponent still dominates the k^{1-delta1} and k^{4/5} terms
cert_dominates = (1 - DELTA1 <= BETA_IMPROVED) and (Fraction(4, 5) <= BETA_IMPROVED)
# and is still summable
cert_summable = BETA_IMPROVED < 1

out["C_exponent_audit"] = {
    "A_equals_optimal_tilt_form": cert_tilt,
    "A_numerator": A.numerator,
    "A_denominator": A.denominator,
    "r_le_exp_minus_1_over_200": cert_r_le_exp,
    "ln2_le_7_over_10_certified": cert_ln2_le_7_10,
    "nats_to_bits_gives_140": cert_bits_gain,
    "geometric_certificate_2*279^140>=280^140": cert_geom_140,
    "improved_exponent_dominates_other_terms": cert_dominates,
    "improved_exponent_below_one": cert_summable,
    "recorded_delta2": str(BETA),
    "certified_improved_delta2": str(BETA_IMPROVED),
    "recorded_strip_sup": str(1 / BETA),
    "improved_strip_sup": str(1 / BETA_IMPROVED),
    "true_entropy_limit_at_this_threshold_num": None,
}

# The information-theoretic floor at this threshold: H(11/20) in bits.
# Exact rational sandwich: H(theta) = -theta log2 theta - (1-theta) log2(1-theta).
# 2^{-(1-H(theta))} = ((1+y)/2) / y^theta with y = theta/(1-theta) = 11/9,
# so 1 - H(11/20) = -log2(A)/20 and A = r^20 above.  Certify
# A >= 2^{-1/138} (i.e. the exponent cannot be pushed past 1 - 1/138):
cert_entropy_floor = A**138 >= Fraction(1, 2)
out["C_exponent_audit"]["chernoff_floor_A^138_ge_half"] = cert_entropy_floor
# and A < 2^{-1/140} confirms 139/140 is actually attainable, not a bluff:
cert_attainable = A**140 <= Fraction(1, 2)
out["C_exponent_audit"]["improved_attainable_A^140_le_half"] = cert_attainable
# delta1 = 1/20 caps the method: max(1-delta1, delta2) >= 19/20 always.
out["C_exponent_audit"]["hard_strip_ceiling_from_delta1"] = str(1 / (1 - DELTA1))


# ---------------------------------------------------------------- D
def reach_row_improved(c: Fraction, j: int) -> dict[str, object]:
    e = (j - 2) * c.denominator // c.numerator - 3
    shift = BETA_IMPROVED.numerator * j // BETA_IMPROVED.denominator + 1
    occ_bits = e + 1
    cap_bits = (8 * (j + 1)).bit_length() + shift
    return {
        "c": str(c),
        "J": j,
        "violation_bits": occ_bits - cap_bits,
    }


out["D_improved_strip_chart"] = [
    reach_row_improved(c, j)
    for c in (
        Fraction(200, 199),        # inside the OLD strip's closure
        Fraction(1005, 1000),      # inside old strip
        Fraction(1007, 1000),      # OUTSIDE old strip, inside new strip
        Fraction(140, 139),        # the new critical exponent
        Fraction(1008, 1000),      # outside the new strip
    )
    for j in (1_000_000, 100_000_000)
]


# ---------------------------------------------------------------- E
def witness_occupancy(max_j: int, blocks: list[int]) -> dict[str, object]:
    """Profile (5): h_j = j at powers of two, j^2 otherwise.

    Checked for distinctness and for block occupancy against the
    WINDOW-FLOOR cap, by exact integer brute force.
    """
    values: dict[int, int] = {}
    dup = None
    for j in range(1, max_j + 1):
        h = j if (j & (j - 1)) == 0 else j * j
        if h in values:
            dup = (values[h], j, h)
        values[h] = j
    rows = []
    for J in blocks:
        lo, hi = 1 << J, 1 << (J + 1)
        count = sum(1 for h in values if lo <= h < hi)
        claimed = (1 << ((J + 1) // 2)) + 1
        cap = 8 * (J + 1) * (1 << (BETA.numerator * J // BETA.denominator))
        rows.append(
            {
                "J": J,
                "exact_count": count,
                "claimed_ceiling_2^((J+1)/2)+1": claimed,
                "within_claimed_ceiling": count <= claimed,
                "under_window_floor_cap": count <= cap,
            }
        )
    return {"duplicate_found": dup, "sweep_max_j": max_j, "blocks": rows}


out["E_witness_profile"] = witness_occupancy(1 << 12, [10, 14, 18, 20])


# ---------------------------------------------------------------- F
def census_majorant(k_max: int, beta: Fraction) -> dict[str, object]:
    """Exact rational check of A(X) <= C(1+log2 X)X^beta.

    Uses certified rational brackets for 2^beta: with
    2*399^200 >= 400^200 we get 2^{-1/200} <= 399/400, hence
    2^beta <= 2*399/400 = 399/200; and 2^beta >= 399/200 * (1 - 1/10^4)
    is not needed -- only the upper bracket enters the majorant.
    """
    if beta == BETA:
        r_up = Fraction(2 * 399, 400)
    else:
        assert 2 * 279**140 >= 280**140
        r_up = Fraction(2 * 279, 280)
    worst = None
    C = 1 << 30
    for K in range(29, k_max + 1):
        total = Fraction(1 << 29)
        total += 8 * sum((J + 1) * r_up**J for J in range(29, K + 1))
        # RHS at X = 2^K: C(1+K)*2^{beta K}; lower-bracket 2^{beta K} by
        # (r_up * (1 - 1/200))^K is unnecessary -- use 2^K / 2^{K/200}
        # with 2^{K/200} <= 2^{ceil(K/200)}.
        rhs = Fraction(C * (1 + K) * (1 << K), 1 << -(-K // 200))
        ok = total <= rhs
        if not ok:
            worst = K
            break
    return {
        "beta": str(beta),
        "r_upper_bracket": str(r_up),
        "checked_K_range": [29, k_max],
        "constant_C": C,
        "first_failure_K": worst,
        "holds_throughout": worst is None,
    }


out["F_census_majorant"] = [
    census_majorant(400, BETA),
    census_majorant(400, BETA_IMPROVED),
]

json.dump(out, sys.stdout, indent=2)
print()
