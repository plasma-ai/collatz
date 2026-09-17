#!/usr/bin/env python3
"""Independent re-derivation of the derivation's N24–N27 claims.

Written from the stated rules in the derivation page `../../_index.md` only;
it shares no
code with `running_max_check.py` or `schedule_relaxation_wall.py`.  Every
decision is an exact integer or Fraction comparison and every boolean is
printed.  Nothing is written outside --out-dir.

Boundary convention (read off the corpus: N15.0 `theta_k = M r^k - n_k` in
(0,1) forces it): `n_1 = 1`, `n_{k+1} = ceil(3 n_k / 2)`.
"""

from __future__ import annotations

import argparse
import json
from fractions import Fraction
from pathlib import Path

R = Fraction(3, 2)
LAM = Fraction(199, 200)
QQ = R * LAM


def boundary(count: int) -> list[int]:
    """n_1..n_count, 1-based in the returned list index+1."""
    vals = [1]
    while len(vals) < count:
        vals.append(-(-3 * vals[-1] // 2))
    return vals


# ---------------------------------------------------------------- part A: N24.2

def part_a() -> dict:
    out = {}
    # A1  the exponent certificate, as bare integer inequalities.
    out["A1_cert_80_below"] = 2 * 200**80 < 3 * 199**80     # (200/199)^80 < 3/2
    out["A1_cert_81_above"] = 3 * 199**81 < 2 * 200**81     # 3/2 < (200/199)^81
    # A2  N24.1's coefficient is exactly the (4/3)(597/197) of N24's proof.
    out["A2_coefficient_identity"] = (
        Fraction(4, 3) * QQ / (QQ - 1) == Fraction(796, 197))
    # A3  n_k >= r^(k-1) for a long range, cleared of denominators.
    vals = boundary(5000)
    out["A3_boundary_lower"] = all(vals[k - 1] * 2**(k - 1) >= 3**(k - 1)
                                  for k in range(1, 5001))
    # A3b  the stronger n_k >= r^k is FALSE at k=1: records that the
    #      derivation's r^(k-1) is the sharp available floor.
    out["A3b_r_to_the_k_fails_at_k1"] = not (vals[0] * 2**1 >= 3**1)
    # A4  the assembled (N24.2a) chain at exact rationals.  For each K take the
    #     largest prefix length N24.1 permits, T+1 = n_4078 + floor(A q^K), and
    #     check the two exact inequalities whose composition IS (N24.2a):
    #       (i)  w := (197/796)(T+1-n_4078) <= q^K
    #       (ii) (2/3) r^K <= n_K
    #     With q^gamma = r these give (2/3) w^gamma <= (2/3) r^K <= n_K <= X_T.
    n4078 = vals[4078 - 1]
    a_coef = Fraction(796, 197)
    rows, ok_i, ok_ii = [], True, True
    for kk in range(4078, 4078 + 24):
        budget = a_coef * QQ**kk
        prefix = n4078 + budget.numerator // budget.denominator
        w = Fraction(197, 796) * (prefix - n4078)
        i_ok = w <= QQ**kk
        ii_ok = Fraction(2, 3) * R**kk <= vals[kk - 1]
        ok_i &= i_ok
        ok_ii &= ii_ok
        rows.append({"K": kk, "w_le_qK": i_ok, "two_thirds_rK_le_nK": ii_ok})
    out["A4_inversion_exact"] = ok_i
    out["A4_class_floor_exact"] = ok_ii
    # A5  the rational bracket for gamma: 81/80 < gamma <= 80/79.
    #     gamma > (k+1)/k  <=>  r < (200/199)^(k+1).
    out["A5_gamma_gt_81_80"] = 3 * 199**81 < 2 * 200**81
    out["A5_gamma_le_80_79"] = not (3 * 199**80 < 2 * 200**80)
    # A6  terminal cycle: bounded running max, so the unconditional form dies.
    x, orbit = 1, [1]
    for _ in range(24):
        x = x // 2 if x % 2 == 0 else (3 * x + 1) // 2
        orbit.append(x)
    out["A6_terminal_cycle_bounded"] = max(orbit) == 2 and set(orbit) == {1, 2}
    # A7  the density step: lambda^k <= r^(-k/81) for all k>=0 <=> r <= lam^-81.
    out["A7_density_exponent"] = 3 * 199**81 <= 2 * 200**81
    return {"predicates": out,
            "details": {"n_4078_bits": n4078.bit_length(),
                        "inversion_rows_checked": len(rows),
                        "inversion_rows_head": rows[:3]}}


# ------------------------------------------------------- part B: N27.0 identity

def sign_site_orbit(n: Fraction, hs: tuple[int, ...]) -> list[Fraction]:
    """x_0..x_m under x_{j+1} = r^h (x_j/2 + 1) - 1, from the stated rule."""
    xs = [Fraction(n)]
    for h in hs:
        xs.append(R**h * (xs[-1] / 2 + 1) - 1)
    return xs


def closed_form(n: Fraction, hs: tuple[int, ...]) -> tuple[list[Fraction], list[Fraction], list[Fraction]]:
    """x_j, C_j, q_j straight from the N27.0 definitions (no recursion reuse)."""
    m = len(hs)
    hh = [sum(hs[:j]) for j in range(m + 1)]                       # H_j
    cs = [sum((Fraction(2)**(i + 1) * R**(-hh[i]) * (1 - R**(-hs[i]))
               for i in range(j)), Fraction(0)) for j in range(m + 1)]   # C_j
    qs = [Fraction(2)**j * R**(-hh[j]) for j in range(m + 1)]      # q_j
    xs = [R**hh[j] * Fraction(1, 2)**j * (n + cs[j]) for j in range(m + 1)]
    return xs, cs, qs


def part_b() -> dict:
    import itertools
    ok_closed = ok_f = ok_tel = ok_y = True
    checked = 0
    for m in range(1, 6):
        for hs in itertools.product(range(5), repeat=m):
            for n in (Fraction(17), Fraction(1024), Fraction(7, 3)):
                xs = sign_site_orbit(n, hs)
                cxs, cs, qs = closed_form(n, hs)
                ok_closed &= xs == cxs
                ys = [xs[j] / 2 for j in range(m)]
                f_prod = Fraction(1)
                for j, h in enumerate(hs):
                    f_prod *= 1 + (1 - R**(-h)) / ys[j]
                ok_f &= f_prod == 1 + cs[m] / n
                ok_tel &= cs[m] == 2 + sum(qs[1:m], Fraction(0)) - qs[m]
                ok_y &= all(ys[j] == (n + cs[j]) / (2 * qs[j]) for j in range(m))
                checked += 1
    # the h_j = 0 term is exactly zero (the sign-site claim), and F = 1 for the
    # signless map (every factor 1) -- both checked directly.
    zero_term = all(Fraction(2)**(j + 1) * (1 - R**0) == 0 for j in range(6))
    return {"predicates": {"B1_closed_form_equals_sign_site_orbit": ok_closed,
                           "B2_F_equals_one_plus_C_over_n": ok_f,
                           "B3_C_telescope": ok_tel,
                           "B4_y_formula": ok_y,
                           "B5_zero_pass_contributes_zero": zero_term},
            "details": {"schedule_seed_pairs": checked}}


# ------------------------------------------ part C: N27.1 witness, rebuilt cold

def lower_convergent(p: int, q: int) -> dict:
    """p/q < beta = log_r 2 < p/q + 1/q^2, both cleared of logarithms."""
    return {"below": 3**p < 2**(p + q),
            "within_q_squared": 2**(q * q + p * q + 1) < 3**(p * q + 1)}


def rebuild_witness(p: int, q: int, H: int) -> dict:
    m, D, o = q - 1, p - 1, p + 1
    blocks, rem = divmod(o, H)
    z = m - (blocks + (1 if rem else 0))
    hs = (0,) * z + ((rem,) if rem else ()) + (H,) * blocks
    big_q = Fraction(2)**z
    thr = Fraction(8, 3) * big_q * (2**H - 1)
    n = -(-thr.numerator // thr.denominator)                 # ceil
    xs, cs, qs = closed_form(Fraction(n), hs)
    ys = [xs[j] / 2 for j in range(m)]
    f = 1 + cs[m] / n
    k = Fraction(2)**q * R**(-p)
    # the true 2-adic accept condition, as opposed to its size shadow
    div_ok, div_first_fail = True, None
    for j, h in enumerate(hs):
        y = ys[j]
        integral = y.denominator == 1
        holds = integral and h == 0 or (integral and (int(y) + 1) % 2**h == 0)
        if not holds and div_first_fail is None:
            div_first_fail = {"j": j, "h": h, "y_is_integer": integral,
                              "y": str(y) if integral and y < 10**12 else "big",
                              "v2_y_plus_1": (None if not integral
                                              else ((int(y) + 1) & -(int(y) + 1)).bit_length() - 1)}
        div_ok &= holds
    return {"p": p, "q": q, "H": H, "m": m, "D": D, "o": o, "Z": z,
            "n_bits": n.bit_length(),
            "length_ok": len(hs) == m,
            "total_ok": sum(hs) == o == D + 2,
            "band_ok": m <= D <= 2 * m,
            "qmax_le_four_thirds_Q": max(qs) <= Fraction(4, 3) * big_q,
            "valuation_inequality_ok": all(ys[j] >= 2**hs[j] - 1 for j in range(m)),
            "jaw_ok": k <= f,
            "K_gt_1": k > 1,
            "two_adic_divisibility_ok": div_ok,
            "two_adic_first_failure": div_first_fail,
            "F_minus_1_float": float(f - 1), "K_minus_1_float": float(k - 1),
            "n": n, "m_": m}


def exceeds(n: int, m: int, theta: Fraction) -> bool:
    return n * theta.denominator**m > theta.numerator**m


def part_c() -> dict:
    pairs = [(5, 3), (41, 24), (306, 179)]
    cert = {f"{p}/{q}": lower_convergent(p, q) for p, q in pairs}
    w = rebuild_witness(306, 179, 8)
    theta74 = Fraction(7, 4)
    # Verified rational bracket for beta, each end an exact integer comparison:
    #   1709/1000 < beta  <=>  3^1709 < 2^2709        (the p/q<beta test)
    #   beta < 171/100    <=>  3^171   > 2^271
    lo, hi = Fraction(1709, 1000), Fraction(171, 100)
    bracket_ok = (3**1709 < 2**2709) and (3**171 > 2**271)

    def base_gt(H: int, theta: Fraction) -> tuple[bool, bool]:
        # 2^(1-beta/H) > theta  <=>  H - beta > H log2(theta)
        #                       <=>  2^(H-b) > theta^H
        #                       <=>  2^(H d - nu) > theta^(H d)   (b = nu/d),
        # cleared of denominators below.  Evaluated at both bracket ends.
        res = []
        for b in (lo, hi):
            d, nu = b.denominator, b.numerator
            res.append(2**(H * d - nu) * theta.denominator**(H * d)
                       > theta.numerator**(H * d))
        return res[0], res[1]

    # C5: for H = 8 the asymptotic base is 2^(1-beta/8) < 7/4, so the H=8
    # family EVENTUALLY drops below (7/4)^m -- the m=178 datum is a finite
    # control, not an instance of the theorem's asymptotic subfamily.
    h8 = base_gt(8, theta74)
    h9 = base_gt(9, theta74)
    # C6: the H=9 family at the same convergent must exceed (7/4)^m, and this
    # H does clear the asymptotic base, so it IS an instance of the theorem.
    w9 = rebuild_witness(306, 179, 9)
    # C8: the least m at which the H=8 curve drops under (7/4)^m, by direct
    # exact comparison along the H=8 rule at synthetic (m, o) with o=ceil(beta m).
    h8_crossover = None
    for mm in range(150, 900):
        oo = -(-1709 * mm // 1000)
        zz = mm - -(-oo // 8)
        nn = -(-(Fraction(8, 3) * Fraction(2)**zz * 255).numerator
               // (Fraction(8, 3) * Fraction(2)**zz * 255).denominator)
        if not exceeds(nn, mm, theta74):
            h8_crossover = mm
            break
    return {"predicates": {
                "C1_lower_convergents_exact": all(
                    v["below"] and v["within_q_squared"] for v in cert.values()),
                "C1b_beta_bracket_exact": bracket_ok,
                "C8_H8_family_crosses_below_7_4_at_finite_m":
                    h8_crossover is not None,
                "C2_witness_structure_rebuilds": (
                    w["length_ok"] and w["total_ok"] and w["band_ok"]
                    and w["qmax_le_four_thirds_Q"]
                    and w["valuation_inequality_ok"]),
                "C3_witness_jaw_holds": w["jaw_ok"] and w["K_gt_1"],
                "C4_witness_exceeds_7_4_to_m": exceeds(w["n"], w["m_"], theta74),
                "C5_H8_base_below_7_4_both_brackets": (not h8[0]) and (not h8[1]),
                "C5_H9_base_above_7_4_both_brackets": h9[0] and h9[1],
                "C6_H9_larger_convergent_exceeds": exceeds(w9["n"], w9["m_"], theta74)
                                                  and w9["jaw_ok"] and w9["K_gt_1"]
                                                  and w9["band_ok"] and w9["total_ok"],
                "C7_witness_VIOLATES_two_adic_divisibility":
                    not w["two_adic_divisibility_ok"],
            },
            "details": {"convergent_certificates": cert,
                        "witness_306_179_8": {k: v for k, v in w.items() if k != "n"},
                        "witness_306_179_9": {k: v for k, v in w9.items() if k != "n"},
                        "H8_base_gt_7_4_at_beta_brackets": h8,
                        "H9_base_gt_7_4_at_beta_brackets": h9,
                        "H8_crossover_m": h8_crossover}}


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--out-dir", type=Path, required=True)
    ns = ap.parse_args()
    ns.out_dir.mkdir(parents=True, exist_ok=True)
    result = {"A_N24_2": part_a(), "B_N27_0": part_b(), "C_N27_1": part_c()}
    preds = {}
    for block in result.values():
        preds.update(block["predicates"])
    (ns.out_dir / "result.json").write_text(
        json.dumps({"predicates": preds, "blocks": result}, indent=2,
                   sort_keys=True, default=str) + "\n")
    for k, v in sorted(preds.items()):
        print(f"{str(v):5}  {k}")
    failed = sorted(k for k, v in preds.items() if not v)
    print(json.dumps({"status": "PASS" if not failed else "FAIL",
                      "predicate_count": len(preds), "failed": failed},
                     sort_keys=True))
    return 0 if not failed else 1


if __name__ == "__main__":
    raise SystemExit(main())
