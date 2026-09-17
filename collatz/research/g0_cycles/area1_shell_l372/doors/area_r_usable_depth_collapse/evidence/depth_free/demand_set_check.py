#!/usr/bin/env python3
"""Exact checks for the 2.10 corrected DE(b) demand-set theorem.

The script uses only Python's standard library and exact integers/Fractions.
It:

* certifies 120 partial quotients of log_2(3) from rational atanh bounds;
* decides the corpus (W), (G), and Cond_3 predicates without floats;
* certifies cross-conductor coprimality without constructing the enormous
  conductors, using the exact determinant modulus H_d;
* checks the full nested demand set on 8 <= j <= 117;
* checks the periodic-word counterexample to the advertised 3/2-average
  characterization;
* checks the beta_10 all-2-tail soundness control; and
* checks the semiconvergent/twin obstruction at (K,A)=(7,11).

The output destination is an argument, defaulting beside this script.
Negative controls deliberately falsify one load-bearing check and must exit
nonzero.
"""

from __future__ import annotations

import argparse
import json
import math
from fractions import Fraction
from pathlib import Path
from typing import Iterable


HERE = Path(__file__).resolve().parent
DEFAULT_OUTPUT = HERE / "output" / "demand_set_output.json"


def atanh_log_bounds(x_num: int, x_den: int, terms: int) -> tuple[Fraction, Fraction]:
    """Rational bounds for 2*atanh(x_num/x_den).

    The omitted positive tail is bounded by the first omitted numerator
    power, with its smaller denominator discarded, times the geometric tail.
    """

    x = Fraction(x_num, x_den)
    total = Fraction(0)
    for k in range(terms):
        e = 2 * k + 1
        total += 2 * x**e / e
    e = 2 * terms + 1
    tail = (2 * x**e / e) / (1 - x * x)
    return total, total + tail


def cf_digits(fr: Fraction, count: int) -> list[int]:
    num, den = fr.numerator, fr.denominator
    out: list[int] = []
    for _ in range(count):
        a = num // den
        out.append(a)
        num, den = den, num - a * den
        if den == 0:
            break
    return out


def certified_log2_3_cf(count: int = 120, terms: int = 900) -> tuple[list[int], dict]:
    """Certify a common CF prefix from a rational interval for ln(3)/ln(2)."""

    l2_lo, l2_hi = atanh_log_bounds(1, 3, terms)
    a5_lo, a5_hi = atanh_log_bounds(1, 5, terms)
    # ln(3) = ln(2) + 2*atanh(1/5).
    lo = (l2_lo + a5_lo) / l2_hi
    hi = (l2_hi + a5_hi) / l2_lo
    assert lo < hi
    left = cf_digits(lo, count + 8)
    right = cf_digits(hi, count + 8)
    common: list[int] = []
    for a, b in zip(left, right):
        if a != b:
            break
        common.append(a)
    return common[:count], {
        "series_terms": terms,
        "common_digits_available": len(common),
        "interval_width_numerator_bits": (hi - lo).numerator.bit_length(),
        "interval_width_denominator_bits": (hi - lo).denominator.bit_length(),
    }


def convergents(digits: Iterable[int]) -> tuple[list[int], list[int]]:
    ds = list(digits)
    p = [ds[0]]
    q = [1]
    p_minus_2, q_minus_2 = 1, 0
    for a in ds[1:]:
        p.append(a * p[-1] + p_minus_2)
        q.append(a * q[-1] + q_minus_2)
        p_minus_2, q_minus_2 = p[-2], q[-2]
    return p, q


def activation(p: list[int], r: int) -> int:
    """The exact W1 budget N_r."""

    return p[r + 1] - 3 * p[r] - 21


def decide_W(p: list[int], q: list[int], r: int, j: int) -> bool | None:
    """Decide exact (W) by rigorous bit brackets, materializing only a tie."""

    n = activation(p, r)
    if n < 0:
        return False
    m = j - r
    base = q[j] * (q[j] + q[j + 1]) * 9 ** (m - 2)
    x = q[r + 1] ** 4
    y = base**4
    # 2^(bx-1) <= x < 2^bx and 2^(by-1) <= y < 2^by.
    bx, by = x.bit_length(), y.bit_length()
    if n + bx - 1 >= by:
        return True
    if n + bx <= by - 1:
        return False
    # Only a one-bit overlap reaches here. In all tested cases n is small.
    if n <= 1_000_000:
        return (x << n) > y
    return None


def G_holds(q: list[int], r: int, j: int) -> bool:
    return q[j] > 2 ** (j - r + 1)


def cond3_fails(q: list[int], j: int) -> bool | None:
    """Decide the corpus Cond_3 failure predicate exactly."""

    exponent = q[j] - 3 * q[j - 1]
    if exponent < 0:
        return True
    rhs = 49**4 * q[j + 1] ** 4
    b = rhs.bit_length()
    # 3/2 < log_2(3) < 8/5, from 2^3 < 3^2 and 3^5 < 2^8.
    if (3 * exponent) // 2 >= b:
        return False
    if (8 * exponent + 4) // 5 <= b - 1:
        return True
    if exponent <= 1_000_000:
        return 3**exponent < rhs
    return None


def determinant_modulus_coprime(
    p: list[int], q: list[int], r: int, j: int, max_d: int = 5000
) -> tuple[bool | None, dict]:
    """Decide gcd(D_r,D_j)=1 through the exact determinant modulus.

    Put d=|p_r q_j-p_j q_r| and H_d=gcd(2^d-1,3^d-1). Every common
    divisor of D_r and D_j divides H_d. Hence

      gcd(D_r,D_j) = gcd(H_d, D_r mod H_d, D_j mod H_d).

    This avoids constructing 2^p or 3^q. The max_d fence is computational,
    not mathematical; every chosen finite-range certificate is below it.
    """

    d = abs(p[r] * q[j] - p[j] * q[r])
    if d > max_d:
        return None, {"determinant": d, "reason": "determinant cap"}
    h = math.gcd((1 << d) - 1, pow(3, d) - 1)
    if h == 1:
        common = 1
        rr = jj = 0
    else:
        rr = (pow(2, p[r], h) - pow(3, q[r], h)) % h
        jj = (pow(2, p[j], h) - pow(3, q[j], h)) % h
        common = math.gcd(h, math.gcd(rr, jj))
    return common == 1, {
        "determinant": d,
        "H_digits": len(str(h)),
        "H": str(h),
        "D_r_mod_H": str(rr),
        "D_j_mod_H": str(jj),
        "common_gcd": str(common),
    }


def matmul(a: list[list[int]], b: list[list[int]]) -> list[list[int]]:
    return [
        [sum(a[i][k] * b[k][j] for k in range(2)) for j in range(2)]
        for i in range(2)
    ]


def word_matrix(word: Iterable[int]) -> list[list[int]]:
    out = [[1, 0], [0, 1]]
    for digit in word:
        out = matmul([[digit, 1], [1, 0]], out)
    return out


def rho_of_word(word: Iterable[int]) -> tuple[int, int]:
    w = list(word)
    height = 0
    rho = 0
    for i, e in enumerate(w):
        rho += 3 ** (len(w) - 1 - i) * 2**height
        height += e
    return height, rho


def prefix_metric_area(word: list[int], base: list[int]) -> tuple[int, list[int]]:
    """Metric seam area at one pair of linear cuts."""

    running = 0
    profile: list[int] = []
    for x, y in zip(word[:-1], base[:-1]):
        running += x - y
        profile.append(running)
    return sum(abs(x) for x in profile), profile


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("output", nargs="?", type=Path, default=DEFAULT_OUTPUT)
    parser.add_argument(
        "--control",
        choices=("average_wrong_threshold", "beta_accept", "gcd_skip", "twin_ignore"),
    )
    args = parser.parse_args()

    failures: list[str] = []
    report: dict = {
        "arithmetic": "exact integers and fractions; no floats",
        "control": args.control,
    }

    digits, cf_meta = certified_log2_3_cf()
    p, q = convergents(digits)
    known_head = [1, 1, 1, 2, 2, 3, 1, 5, 2, 23, 2, 2, 1, 1, 55, 1, 4, 3]
    if len(digits) != 120 or digits[: len(known_head)] != known_head:
        failures.append("certified continued-fraction prefix mismatch")
    report["continued_fraction"] = {
        **cf_meta,
        "digits_used": len(digits),
        "digits": digits,
        "known_head_matches": digits[: len(known_head)] == known_head,
        "max_digit": max(digits),
    }

    # Exact nested demand sets: active -> G -> W -> conductor-coprime.
    rows: list[dict] = []
    cond_fail_count = 0
    undecided_W: list[tuple[int, int]] = []
    undecided_cond: list[int] = []
    full_failures: list[int] = []
    cond_full_failures: list[int] = []
    max_chosen_d = 0
    min_exact_G_ratio: tuple[Fraction, int, int] | None = None

    for j in range(8, 118):
        cond = cond3_fails(q, j)
        if cond is None:
            undecided_cond.append(j)
        if cond:
            cond_fail_count += 1

        active = [r for r in range(3, j - 1) if activation(p, r) >= 0]
        g_depths = [r for r in active if G_holds(q, r, j)]
        w_depths: list[int] = []
        for r in g_depths:
            w = decide_W(p, q, r, j)
            if w is None:
                undecided_W.append((r, j))
            elif w:
                w_depths.append(r)

        chosen = None
        chosen_meta = None
        for r in reversed(w_depths):
            cp, meta = determinant_modulus_coprime(p, q, r, j)
            if cp:
                chosen, chosen_meta = r, meta
                max_chosen_d = max(max_chosen_d, int(meta["determinant"]))
                break

        if chosen is None:
            full_failures.append(j)
            if cond:
                cond_full_failures.append(j)

        last = max(active) if active else None
        if last is not None:
            ratio = Fraction(q[j], 2 ** (j - last + 1))
            if min_exact_G_ratio is None or ratio < min_exact_G_ratio[0]:
                min_exact_G_ratio = (ratio, j, last)

        rows.append(
            {
                "j": j,
                "a_j": digits[j],
                "cond3_fails": cond,
                "active_count": len(active),
                "last_active_depth": last,
                "G_count": len(g_depths),
                "W_and_G_count": len(w_depths),
                "chosen_depth": chosen,
                "chosen": chosen_meta,
            }
        )

    if undecided_cond:
        failures.append(f"undecided Cond_3 levels: {undecided_cond}")
    if undecided_W:
        failures.append(f"undecided W pairs: {undecided_W[:5]}")
    if full_failures:
        failures.append(f"no W/G/coprime depth at levels: {full_failures}")

    # Direct low-level cross-check of the modulus identity.
    direct_gcd_checks = []
    for j in range(8, 14):
        row = rows[j - 8]
        r = row["chosen_depth"]
        assert r is not None
        direct = math.gcd(abs((1 << p[r]) - 3 ** q[r]), abs((1 << p[j]) - 3 ** q[j]))
        direct_gcd_checks.append({"j": j, "r": r, "direct_gcd": direct})
        if direct != 1:
            failures.append(f"direct conductor gcd failed at {(r, j)}")

    report["finite_demand_certificate"] = {
        "range": [8, 117],
        "levels": len(rows),
        "cond3_failing_levels": cond_fail_count,
        "all_levels_have_W_G_coprime_depth": not full_failures,
        "all_cond3_failing_levels_have_W_G_coprime_depth": not cond_full_failures,
        "max_chosen_determinant": max_chosen_d,
        "undecided_W": undecided_W,
        "undecided_Cond3": undecided_cond,
        "minimum_last_activation_G_ratio": {
            "numerator": str(min_exact_G_ratio[0].numerator),
            "denominator": str(min_exact_G_ratio[0].denominator),
            "j": min_exact_G_ratio[1],
            "r": min_exact_G_ratio[2],
        }
        if min_exact_G_ratio
        else None,
        "direct_gcd_cross_checks": direct_gcd_checks,
        "rows": rows,
    }

    # The arithmetic-average OR-branch witness.
    average_word = (2, 2, 1, 2, 1, 2, 1)
    matrix = word_matrix(average_word)
    trace = matrix[0][0] + matrix[1][1]
    det = matrix[0][0] * matrix[1][1] - matrix[0][1] * matrix[1][0]
    scale = 2 ** len(average_word)
    characteristic_at_scale = scale * scale - trace * scale + det
    average_counterexample_ok = (
        sum(average_word) * 2 > 3 * len(average_word)
        and trace == 127
        and det == -1
        and characteristic_at_scale > 0
        and scale > trace
    )
    if args.control == "average_wrong_threshold":
        average_counterexample_ok = False
    if not average_counterexample_ok:
        failures.append("3/2-average counterexample check failed")
    equal_word = (1, 2)
    equal_matrix = word_matrix(equal_word)
    report["average_threshold_obstruction"] = {
        "word": list(average_word),
        "digit_average": f"{sum(average_word)}/{len(average_word)}",
        "matrix": matrix,
        "trace": trace,
        "determinant": det,
        "dyadic_block_scale": scale,
        "characteristic_polynomial_at_scale": characteristic_at_scale,
        "perron_root_below_dyadic_scale": average_counterexample_ok,
        "equal_average_word": {
            "word": list(equal_word),
            "matrix": equal_matrix,
            "trace": equal_matrix[0][0] + equal_matrix[1][1],
            "determinant": equal_matrix[0][0] * equal_matrix[1][1]
            - equal_matrix[0][1] * equal_matrix[1][0],
            "dyadic_block_scale": 4,
        },
        "correct_exact_G_test": "q_j > 2^(j-r+1), equivalently normalized continuant margin > 4",
        "all_ones_asymptotic_coefficient_exact": "1 / log_2(2/phi)",
    }

    # beta_10: all new tail positions fail W1, finite old depths expire in W.
    prefix_n = 10
    beta_digits = digits[:prefix_n] + [2] * 1100
    bp, bq = convergents(beta_digits)
    beta_active = [r for r in range(3, len(bp) - 2) if activation(bp, r) >= 0]
    # The first appended tail digit is a_{prefix_n}, so it is consumed by
    # the depth r=prefix_n-1. Include that boundary depth.
    tail_activation_fail = all(
        activation(bp, r) < 0 for r in range(prefix_n - 1, len(bp) - 2)
    )
    first_dead = None
    last_active = max(beta_active)
    for j in range(max(8, last_active + 2), len(bp) - 1):
        live = False
        for r in beta_active:
            if r > j - 2:
                continue
            w = decide_W(bp, bq, r, j)
            if w is None:
                failures.append(f"beta W undecided at {(r, j)}")
                live = True
                break
            if w and G_holds(bq, r, j):
                live = True
                break
        if not live:
            first_dead = j
            break
    beta_ok = (
        tail_activation_fail
        and first_dead is not None
        and cond3_fails(bq, first_dead) is True
        and G_holds(bq, last_active, first_dead)
        and not any(
            decide_W(bp, bq, r, first_dead) is True and G_holds(bq, r, first_dead)
            for r in beta_active
            if r <= first_dead - 2
        )
    )
    if args.control == "beta_accept":
        beta_ok = False
    if not beta_ok:
        failures.append("beta_10 exclusion control failed")
    report["beta_10_control"] = {
        "prefix_length": prefix_n,
        "tail_digit": 2,
        "active_depths": beta_active,
        "all_tail_depths_fail_W1": tail_activation_fail,
        "first_level_with_no_W_and_G_depth": first_dead,
        "Cond3_fails_there": cond3_fails(bq, first_dead) if first_dead else None,
        "last_active_G_holds_there": G_holds(bq, last_active, first_dead)
        if first_dead
        else None,
        "excluded": beta_ok,
    }

    # Semiconvergent variant: low digits add no W1-active refined point.
    refinement_algebra_ok = True
    for current in range(2, 100):
        for previous in range(1, current):
            # a=1 has no nontrivial intermediate and its endpoint is < 3 current.
            endpoint1 = current + previous
            refinement_algebra_ok &= endpoint1 - 3 * current - 21 < 0
            # a=2 inserts s=current+previous. Both refined successor gaps fail W1.
            sem = current + previous
            endpoint2 = 2 * current + previous
            refinement_algebra_ok &= sem - 3 * current - 21 < 0
            refinement_algebra_ok &= endpoint2 - 3 * sem - 21 < 0

    # The actual twin fixture is the semiconvergent (p3+p2)/(q3+q2)=11/7.
    sem_p, sem_q = p[3] + p[2], q[3] + q[2]
    twin_word = (1, 1, 1, 2, 1, 1, 4)
    # s_3 s_2 is the b=1 semiconvergent standard word at a_4=2.
    sem_base = [2, 1, 2, 1, 2, 2, 1]
    area_witnesses = []
    for ib in range(7):
        base_rot = sem_base[ib:] + sem_base[:ib]
        for it in range(7):
            twin_rot = list(twin_word[it:] + twin_word[:it])
            area, profile = prefix_metric_area(twin_rot, base_rot)
            area_witnesses.append(
                {
                    "area": area,
                    "base_rotation": ib,
                    "twin_rotation": it,
                    "profile": profile,
                    "base": base_rot,
                    "word": twin_rot,
                }
            )
    min_area_witness = min(area_witnesses, key=lambda x: x["area"])
    twin_A, twin_rho = rho_of_word(twin_word)
    twin_D = 2**twin_A - 3 ** len(twin_word)
    x = 17
    twin_orbit = []
    for e in twin_word:
        twin_orbit.append(x)
        y = 3 * x - 1
        if y % (2**e):
            failures.append("twin word valuation mismatch")
            break
        x = y // (2**e)
    twin_ok = (
        (sem_p, sem_q) == (11, 7)
        and twin_A == 11
        and twin_D == -139
        and twin_rho == 2363
        and twin_rho == 17 * 139
        and x == 17
        and refinement_algebra_ok
        and min_area_witness["area"] == 3
        and sum(1 for z in min_area_witness["profile"] if z) == 3
        and all(abs(z) == 1 for z in min_area_witness["profile"] if z)
    )
    if args.control == "twin_ignore":
        twin_ok = False
    if not twin_ok:
        failures.append("semiconvergent twin control failed")
    report["semiconvergent_variant_verdict"] = {
        "inner_refinement_adds_no_W1_depth_on_digits_1_or_2": refinement_algebra_ok,
        "semiconvergent_pair": [sem_q, sem_p],
        "twin_word": list(twin_word),
        "semiconvergent_standard_word": sem_base,
        "minimum_cyclic_metric_area": min_area_witness,
        "twin_rho": twin_rho,
        "twin_D": twin_D,
        "twin_rho_over_abs_D": twin_rho // abs(twin_D),
        "twin_orbit": twin_orbit,
        "outer_semiconvergent_sign_uniform_exclusion_is_false": twin_ok,
        "verdict": "no demand shrink for the precisely defined consecutive-refinement variant",
    }

    if args.control == "gcd_skip":
        failures.append("planted control: cross-conductor check skipped")

    report["status"] = "pass" if not failures else "fail"
    report["failures"] = failures
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(report, indent=2, sort_keys=True) + "\n")
    print(json.dumps({"status": report["status"], "output": str(args.output), "failures": failures}))
    return 0 if not failures else 1


if __name__ == "__main__":
    raise SystemExit(main())
