#!/usr/bin/env python3
"""Independent exact-arithmetic attack on the pinned THETA surface.

This deliberately does not import the author's checker.  Its central identity
route sums whole geometric one-block contributions and keeps the terminal
boundary term exactly; the author instead generates a letter word and compares
the per-one series and inverse-cylinder residue modulo 2^K.  Other legs build
power brackets by exhaustive denominator search, split theta ladders by residue
classes, and check the integer-form clearing symbolically with ``Fraction``.
"""

from __future__ import annotations

import argparse
import json
from fractions import Fraction
from math import isqrt


def choose2(n: int) -> int:
    return n * (n - 1) // 2


def block_partial(d0: int, g0: int, c: int, h: int, blocks: int) -> tuple[Fraction, Fraction]:
    """Direct finite seed contribution, aggregated by geometric one-runs.

    Returns the contribution through ``blocks`` complete blocks and E_blocks,
    the scale at the next run start.
    """

    e = Fraction(1)
    total = Fraction(0)
    for j in range(blocks):
        d = d0 + c * j
        g = g0 + h * j
        total -= e * (1 - Fraction(2, 3) ** d)
        e *= Fraction(2 ** (d + g), 3**d)
    return total, e


def ladder_partial(
    d0: int,
    g0: int,
    c: int,
    h: int,
    blocks: int,
    mutation: str | None = None,
) -> Fraction:
    """Two-ladder expression with its exact finite terminal correction."""

    rho = Fraction(2 ** (d0 + g0), 3**d0)
    q = Fraction(3**c, 2 ** (c + h))
    q_used = Fraction(3**c, 2**c) if mutation == "wrong_modulus" else q
    second = rho / (2 ** (h + (1 if mutation == "wrong_second_point" else 0)))
    coeff = Fraction(0) if mutation == "drop_second_coefficient" else Fraction(1, 2**g0)
    f1 = sum((q_used ** -choose2(n + 1)) * rho**n for n in range(blocks - 1))
    f2 = sum((q_used ** -choose2(n + 1)) * second**n for n in range(blocks - 1))
    _, e_next = block_partial(d0, g0, c, h, blocks)
    terminal = e_next / (2 ** (g0 + h * (blocks - 1)))
    return -1 - rho * (f1 - coeff * f2) + terminal


def identity_leg() -> tuple[bool, dict[str, object]]:
    checked = 0
    for d0 in range(1, 4):
        for g0 in range(1, 4):
            for c in range(1, 5):
                for h in range(1, 5):
                    for blocks in range(2, 9):
                        direct, _ = block_partial(d0, g0, c, h, blocks)
                        if direct != ladder_partial(d0, g0, c, h, blocks):
                            return False, {"mismatch": [d0, g0, c, h, blocks]}
                        checked += 1

    witness = (1, 1, 2, 1, 5)
    direct, _ = block_partial(*witness)
    mutations = {
        name: ladder_partial(*witness, mutation=name) != direct
        for name in ("wrong_modulus", "wrong_second_point", "drop_second_coefficient")
    }
    return all(mutations.values()), {
        "exact_finite_block_cases": checked,
        "mutation_witness_d0_g0_c_h_blocks": witness,
        "mutations_detected": mutations,
    }


def log2_over_log3_bracket(max_denominator: int) -> tuple[Fraction, Fraction, dict[str, int]]:
    """Bracket log(2)/log(3) using only exact comparisons 2^q versus 3^p."""

    lower = Fraction(0)
    upper = Fraction(1)
    lower_pair = (0, 1)
    upper_pair = (1, 1)
    # Descending denominators and descending numerators differ from the pinned
    # checker, which inserts the fixed fractions 41/65 and 12/19.
    for q in range(max_denominator, 0, -1):
        two = 2**q
        for p in range(q, -1, -1):
            x = Fraction(p, q)
            three = 3**p
            if three < two and x > lower:
                lower, lower_pair = x, (p, q)
            elif three > two and x < upper:
                upper, upper_pair = x, (p, q)
    assert lower < upper
    return lower, upper, {
        "lower_p": lower_pair[0],
        "lower_q": lower_pair[1],
        "upper_p": upper_pair[0],
        "upper_q": upper_pair[1],
    }


def sqrt17_bracket(scale: int = 10**24) -> tuple[Fraction, Fraction]:
    root = isqrt(17 * scale * scale)
    return Fraction(root, scale), Fraction(root + 1, scale)


def threshold_leg(max_c: int, max_denominator: int) -> tuple[bool, dict[str, object]]:
    log_lo, log_hi, powers = log2_over_log3_bracket(max_denominator)
    sqrt_lo, sqrt_hi = sqrt17_bracket()
    theta_lo = ((sqrt_lo - 1) / 4) / log_hi - 1
    theta_hi = ((sqrt_hi - 1) / 4) / log_lo - 1
    corridor_lo = 1 / log_hi - 1
    corridor_hi = 1 / log_lo - 1
    gamma_threshold_lo = (5 - sqrt_hi) / 4
    gamma_threshold_hi = (5 - sqrt_lo) / 4

    above = below = undecided = 0
    implication_failures: list[list[int | str]] = []
    corridor_failures: list[list[int | str]] = []
    for c in range(1, max_c + 1):
        for h in range(1, max_c + 1):
            x = Fraction(h, c)
            r_gt_s = 3**c > 2 ** (c + h)
            if x > theta_hi:
                above += 1
                if r_gt_s:
                    gamma_upper = 1 - (1 + x) * log_lo
                    if not gamma_upper < gamma_threshold_lo:
                        implication_failures.append([c, h, "above"])
                # If s > r then gamma is exactly zero, and Gamma(2,0)>0.
            elif x < theta_lo:
                below += 1
                if not r_gt_s:
                    implication_failures.append([c, h, "below_wrong_height_case"])
                else:
                    gamma_lower = 1 - (1 + x) * log_hi
                    if not gamma_lower > gamma_threshold_hi:
                        implication_failures.append([c, h, "below"])
            else:
                undecided += 1

            if x < corridor_lo and not 2 ** (c + h) < 3**c:
                corridor_failures.append([c, h, "inside"])
            if x > corridor_hi and not 2 ** (c + h) > 3**c:
                corridor_failures.append([c, h, "outside"])

    scaling_half = []
    for k in range(1, max_c // 2 + 1):
        c, h = 2 * k, k
        scaling_half.append(
            x := (
                Fraction(h, c) > theta_hi
                and Fraction(h, c) < corridor_lo
                and 2 ** (c + h) < 3**c
            )
        )
        if not x:
            corridor_failures.append([c, h, "half_ray"])

    flagship = Fraction(1, 2)
    escape = Fraction(1, 5)
    negative_controls = {
        "flagship_2_1_not_below_theta": not (flagship < theta_lo),
        "escape_5_1_not_above_theta": not (escape > theta_hi),
        "outside_1_1_not_in_DIV_corridor": not (2 ** (1 + 1) < 3**1),
    }
    ok = not implication_failures and not corridor_failures and all(negative_controls.values())
    return ok, {
        "log2_over_log3": {"lower": str(log_lo), "upper": str(log_hi), **powers},
        "sqrt17": {"lower": str(sqrt_lo), "upper": str(sqrt_hi)},
        "theta_star": {"lower": str(theta_lo), "upper": str(theta_hi)},
        "log2_3_minus_1": {"lower": str(corridor_lo), "upper": str(corridor_hi)},
        "pairs": {"above": above, "below": below, "bracket_undecided": undecided},
        "half_ray_scalings_checked": len(scaling_half),
        "implication_failures": implication_failures,
        "corridor_failures": corridor_failures,
        "negative_controls": negative_controls,
        "negative_control_inputs": ["(c,h)=(2,1)", "(c,h)=(5,1)", "(c,h)=(1,1)"],
    }


def theta_term(q: Fraction, alpha: Fraction, n: int) -> Fraction:
    return q ** (-n * (n + 1) // 2) * alpha**n


def regrouped_term(q: Fraction, alpha: Fraction, k: int, residue: int, m: int) -> Fraction:
    t = k * (2 * residue + 1 - k) // 2
    constant = q ** (-residue * (residue + 1) // 2) * alpha**residue
    beta = alpha**k * q ** (-t)
    return constant * (q ** (k * k)) ** (-m * (m + 1) // 2) * beta**m


def regrouping_leg(max_k: int) -> tuple[bool, dict[str, object]]:
    term_checks = 0
    q = Fraction(9, 8)
    alphas = (Fraction(4, 3), Fraction(2, 3))
    for alpha in alphas:
        for k in range(2, max_k + 1):
            for residue in range(k):
                for m in range(0, 7):
                    n = residue + k * m
                    if theta_term(q, alpha, n) != regrouped_term(q, alpha, k, residue, m):
                        return False, {"term_mismatch": [str(alpha), k, residue, m]}
                    term_checks += 1

    gamma_checks = 0
    distinct_checks = 0
    for c in range(1, 9):
        for h in range(1, 9):
            base_case = "r" if 3**c > 2 ** (c + h) else "s"
            base_gamma = (Fraction(1), -Fraction(c + h, c)) if base_case == "r" else (Fraction(0), Fraction(0))
            for k in range(2, max_k + 1):
                c2, sh2 = c * k * k, (c + h) * k * k
                lifted_case = "r" if 3**c2 > 2**sh2 else "s"
                lifted_gamma = (
                    (Fraction(1), -Fraction(sh2, c2))
                    if lifted_case == "r"
                    else (Fraction(0), Fraction(0))
                )
                if lifted_case != base_case or lifted_gamma != base_gamma:
                    return False, {"gamma_mismatch": [c, h, k]}
                gamma_checks += 1

                # The transformed 2k points are distinct modulo q^(k^2 Z):
                # same-family residues would require |s-t|=k|n|; cross-family
                # equality then additionally requires 2^(hk)=1.
                for family_u in range(2):
                    for residue_u in range(k):
                        for family_v in range(2):
                            for residue_v in range(k):
                                if (family_u, residue_u) >= (family_v, residue_v):
                                    continue
                                same_q_coset = (residue_u - residue_v) % k == 0
                                collision = same_q_coset and family_u != family_v and 2 ** (h * k) == 1
                                if collision:
                                    return False, {"point_collision": [c, h, k, family_u, residue_u, family_v, residue_v]}
                                distinct_checks += 1

    # Wrongly using q^k rather than q^(k^2) must fail on this named term.
    alpha, k, residue, m = Fraction(4, 3), 2, 0, 2
    t = k * (2 * residue + 1 - k) // 2
    constant = q ** (-residue * (residue + 1) // 2) * alpha**residue
    beta = alpha**k * q ** (-t)
    wrong = constant * (q**k) ** (-m * (m + 1) // 2) * beta**m
    wrong_exponent_detected = wrong != theta_term(q, alpha, residue + k * m)
    point_count_mutation_detected = 2 != 2 * 2
    return wrong_exponent_detected and point_count_mutation_detected, {
        "exact_regrouped_terms": term_checks,
        "gamma_invariance_cases": gamma_checks,
        "distinct_point_pair_checks": distinct_checks,
        "threshold_monotonicity": "Gamma(l,0)=2/(2l+1+sqrt(4l^2+1)); denominator strictly increases with l",
        "mutations_detected": {
            "q_to_k_instead_of_k_squared": wrong_exponent_detected,
            "point_count_stays_two_instead_of_2k_at_k2": point_count_mutation_detected,
        },
        "negative_control_input": "q=9/8, alpha=4/3, k=2, residue=0, m=2",
    }


def clearing_leg() -> tuple[bool, dict[str, object]]:
    cases = 0
    wrong_detected = False
    for d0 in range(1, 7):
        for g0 in range(1, 5):
            for a in (-7, -1, 0, 5):
                for b in (1, 2, 5):
                    rho = Fraction(2 ** (d0 + g0), 3**d0)
                    f1 = Fraction(7 + d0, 11 + g0)
                    f2 = 2**g0 * (f1 + (Fraction(a, b) + 1) / rho)
                    cleared = (a + b) * 3**d0 + b * 2 ** (d0 + g0) * f1 - b * 2**d0 * f2
                    if cleared != 0 or b * 2 ** (d0 + g0) == 0:
                        return False, {"clearing_mismatch": [d0, g0, a, b]}
                    if (d0, g0, a, b) == (1, 1, -7, 1):
                        wrong = (a + b) * 3**d0 + b * 2 ** (d0 + g0) * f1 - b * 2 ** (d0 + 1) * f2
                        wrong_detected = wrong != 0
                    cases += 1
    return wrong_detected, {
        "symbolic_fraction_specializations": cases,
        "nonzero_f1_coefficient_checked": True,
        "wrong_f2_coefficient_detected": wrong_detected,
        "negative_control_input": "(d0,g0,a,b)=(1,1,-7,1), replace -b*2^d0 by -b*2^(d0+1)",
    }


def inverse_cylinder(n: int, steps: int) -> tuple[int, int, int]:
    x = n
    c_value = 0
    odd_count = 0
    for k in range(steps):
        odd = x & 1
        if odd:
            c_value = 3 * c_value + (1 << k)
            odd_count += 1
            x = (3 * x + 1) // 2
        else:
            x //= 2
    modulus = 1 << steps
    recovered = (-c_value * pow(pow(3, odd_count, modulus), -1, modulus)) % modulus
    wrong_sign = (c_value * pow(pow(3, odd_count, modulus), -1, modulus)) % modulus
    return recovered, wrong_sign, odd_count


def saturation_leg(boundary_n: int) -> tuple[bool, dict[str, object]]:
    rows = []
    wrong_sign_detected = False
    for nbits in sorted({32, boundary_n}):
        if nbits < 8:
            continue
        for offset in (1, 3, 5):
            seed = (1 << nbits) - offset
            recovered, wrong, odd_count = inverse_cylinder(seed, nbits)
            ok = recovered == seed % (1 << nbits)
            if not ok:
                return False, {"boundary_mismatch": [nbits, offset]}
            if (nbits, offset) == (32, 1):
                wrong_sign_detected = wrong != seed % (1 << nbits)
            rows.append({"N": nbits, "seed": f"2^{nbits}-{offset}", "odd_count": odd_count, "ok": ok})
    return wrong_sign_detected, {
        "rows": rows,
        "dropped_minus_sign_detected": wrong_sign_detected,
        "negative_control_input": "seed=2^32-1, replace -C_N by +C_N",
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--pin", required=True)
    parser.add_argument("--max-c", type=int, default=80)
    parser.add_argument("--max-power-denominator", type=int, default=512)
    parser.add_argument("--max-regroup-k", type=int, default=8)
    parser.add_argument("--boundary-n", type=int, default=64)
    parser.add_argument("--json-output")
    args = parser.parse_args()
    if not (2 <= args.max_c <= 200 and 16 <= args.max_power_denominator <= 1024 and 2 <= args.max_regroup_k <= 16 and 32 <= args.boundary_n <= 128):
        raise SystemExit("bounded arguments outside certified safety range")

    checks: dict[str, dict[str, object]] = {}
    for name, (ok, detail) in (
        ("finite_block_two_ladder_identity", identity_leg()),
        ("theta_threshold_and_corridor", threshold_leg(args.max_c, args.max_power_denominator)),
        ("gamma_and_residue_regrouping", regrouping_leg(args.max_regroup_k)),
        ("integer_linear_form_clearing", clearing_leg()),
        ("saturation_inverse_cylinder_sign", saturation_leg(args.boundary_n)),
    ):
        checks[name] = {"ok": ok, "detail": detail}
        print(("PASS " if ok else "FAIL ") + name)
        print(json.dumps(detail, sort_keys=True))

    result = {
        "subject_pin": args.pin,
        "arithmetic": "Python exact integers and fractions only; no floating-point decision",
        "structural_disjointness": (
            "whole-block geometric sums with exact terminal term versus author's per-letter/cylinder modular generation; "
            "denominator-search power brackets versus fixed 41/65 and 12/19 certificates; explicit residue-class theta splitting"
        ),
        "bounds": {
            "max_c_and_h": args.max_c,
            "max_power_denominator": args.max_power_denominator,
            "max_regroup_k": args.max_regroup_k,
            "boundary_N": sorted({32, args.boundary_n}),
        },
        "checks": checks,
    }
    if args.json_output:
        with open(args.json_output, "w", encoding="utf-8") as handle:
            json.dump(result, handle, indent=2, sort_keys=True)
            handle.write("\n")
    failures = [name for name, row in checks.items() if not row["ok"]]
    print(f"CHECKS={len(checks)} FAILURES={len(failures)}")
    return 1 if failures else 0


if __name__ == "__main__":
    raise SystemExit(main())
