#!/usr/bin/env python3
"""Sharpness witness for L699's valuation threshold `Ds^n > v_2(r)`.

The statement scopes its exact-valuation sentence to `Ds^n > v_2(r)` (with
the 2-adic-primitivity clause as the sufficiency escape). This leg exhibits
the exact sub-threshold cell showing the threshold is REAL — the unscoped
formula is false below it and exact above it. Cell: `s=2`, `P(x)=x`,
`c=-12`, `L=3`, `D=1`, so `H = x - 12x^2 + 144x^4 - 1728x^8 + ...` and
`M = L + floor(deg(P)/s) = 3`.

Checks (all exact integer/Fraction arithmetic, stdlib only):
  1. `B = -1 + 12x + 144x^3`, `A = -x + 24x^2 - 144x^3` is a valid Pade
     datum: `deg B <= L`, `deg A <= M`, `ord(BH - A) = 7 = L + M + 1`;
  2. the leading remainder coefficient is `r = 20736` with `v_2(r) = 8`;
  3. 2-adic primitivity fails at `j = 8`: `v_2(R_8) = v_2(1728) = 6 < 8`,
     so the statement's primitivity clause does not fire at this cell;
  4. sub-threshold defect at `n = 1` (`Ds^n = 2 <= 8 = v_2(r)`): the exact
     valuation of `R(q_1) = B(q_1)H(q_1) - A(q_1)`, `q_1 = (2/3)^{Ds}`, is
     `v_2 = 24`, NOT the unscoped formula's `v_2(r) + omega*D*s = 22` —
     the leading term is not uniquely minimal (`v_2(r_8 q_1^8) = 22` too)
     and the two minimal terms reinforce to a strictly higher valuation;
  5. above threshold at `n = 4` (`Ds^n = 16 > 8`): the formula is exact,
     `v_2(R(q_4)) = 120 = v_2(r) + omega*D*s^4` (`120 = 120`).

Every series valuation is decided on an exact truncated Fraction sum with
the tail certified strictly larger: the `r_j` are integers, so every term
beyond the truncation has `v_2 >= Ds^n * (JMAX + 1)`, far above the decided
value. Exit 0 iff every check passes; a failing check prints its witness.
"""
import sys
from fractions import Fraction

S, C, L, D = 2, -12, 3, 1
PCOEFFS = [0, 1]                       # P(x) = x
DEGP = 1
M = L + DEGP // S                      # 3
OMEGA_EXPECTED = L + M + 1             # 7
B = [-1, 12, 0, 144]                   # -1 + 12x + 144x^3
A = [0, -1, 24, -144]                  # -x + 24x^2 - 144x^3
JMAX = 200

CHECKS = []


def check(name, ok, details):
    CHECKS.append((name, bool(ok)))
    print(("[PASS] " if ok else "[FAIL] ") + name + ": " + str(details))


def v2_int(x):
    assert x != 0
    return (x & -x).bit_length() - 1


def v2_frac(fr):
    assert fr != 0
    num = v2_int(fr.numerator)
    den = v2_int(fr.denominator) if fr.denominator % 2 == 0 else 0
    return num - den


def h_coeffs(s, c, pcoeffs, jmax):
    """H = sum_m c^m P(x^{s^m}) via h_j = p_j + c h_{j/s} (s | j), h_0 = 0."""
    h = [0] * (jmax + 1)
    for j in range(1, jmax + 1):
        val = pcoeffs[j] if j < len(pcoeffs) else 0
        if j % s == 0:
            val += c * h[j // s]
        h[j] = val
    return h


def remainder(bpoly, apoly, h, jmax):
    r = [0] * (jmax + 1)
    for i, bi in enumerate(bpoly):
        if bi:
            for j in range(jmax + 1 - i):
                if h[j]:
                    r[i + j] += bi * h[j]
    for j, aj in enumerate(apoly):
        r[j] -= aj
    return r


def series_v2(rcoeffs, omega, exponent):
    """Exact v_2 of R(q_n) = sum_{j>=omega} r_j (2/3)^{exponent*j}, decided
    on the truncated sum with the integer tail certified strictly larger."""
    qn = Fraction(2, 3) ** exponent
    total = Fraction(0)
    for j in range(omega, JMAX + 1):
        if rcoeffs[j]:
            total += rcoeffs[j] * qn ** j
    val = v2_frac(total)
    tail_floor = exponent * (JMAX + 1)   # v_2(r_j) >= 0 for integer r_j
    assert tail_floor > val, "truncation too short to decide the valuation"
    return val


def main():
    h = h_coeffs(S, C, PCOEFFS, JMAX)
    r = remainder(B, A, h, JMAX)

    omega = next(j for j in range(JMAX + 1) if r[j])
    check("pade_datum_valid",
          omega == OMEGA_EXPECTED and len(B) - 1 <= L and len(A) - 1 <= M
          and any(B),
          {"ord(BH-A)": omega, "L+M+1": OMEGA_EXPECTED})

    lead = r[omega]
    check("leading_coefficient",
          lead == 20736 and v2_int(lead) == 8,
          {"r": lead, "v2(r)": v2_int(lead)})

    check("primitivity_violated_at_j8",
          r[8] == 1728 and v2_int(r[8]) == 6 and v2_int(r[8]) < v2_int(lead),
          {"R_8": r[8], "v2(R_8)": v2_int(r[8]), "v2(r)": v2_int(lead)})

    e1 = D * S ** 1                      # 2, sub-threshold: 2 <= v2(r) = 8
    exact1 = series_v2(r, omega, e1)
    formula1 = v2_int(lead) + omega * e1
    check("subthreshold_formula_false_at_n1",
          e1 <= v2_int(lead) and exact1 == 24 and formula1 == 22
          and exact1 != formula1,
          {"Ds^n": e1, "exact v2(R(q_1))": exact1,
           "unscoped formula": formula1})

    e4 = D * S ** 4                      # 16, above threshold: 16 > 8
    exact4 = series_v2(r, omega, e4)
    formula4 = v2_int(lead) + omega * e4
    check("above_threshold_formula_exact_at_n4",
          e4 > v2_int(lead) and exact4 == formula4 == 120,
          {"Ds^n": e4, "exact v2(R(q_4))": exact4, "formula": formula4})

    n_fail = sum(1 for _, ok in CHECKS if not ok)
    print(f"RESULT: {'PASS' if n_fail == 0 else 'FAIL'} "
          f"({len(CHECKS) - n_fail}/{len(CHECKS)} checks)")
    return 0 if n_fail == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
