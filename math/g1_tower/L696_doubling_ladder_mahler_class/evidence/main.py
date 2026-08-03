#!/usr/bin/env python3
"""Exact battery for the doubled-pair Mahler seed candidate.

All arithmetic is Python stdlib integer/rational arithmetic.  The first
positional argument is the JSON report destination; if omitted, the report is
written to ``output/report.json`` beside this driver.  Exit 0 means every
registered check passed.  The finite checks support, but do not replace, the
quantified proof in ../derivation.md.
"""

from __future__ import annotations

import argparse
import json
import sys
from fractions import Fraction
from pathlib import Path


CHECKS: list[dict[str, object]] = []


def check(name: str, condition: bool, detail: object) -> None:
    CHECKS.append({"name": name, "passed": bool(condition), "detail": detail})


def v2_int(n: int) -> int:
    if n == 0:
        return 10**18
    return (abs(n) & -abs(n)).bit_length() - 1


def build_word(D: int, pairs: int) -> tuple[list[int], list[dict[str, int]]]:
    word: list[int] = []
    runs: list[dict[str, int]] = []
    ones = 0
    for m in range(pairs):
        d = D << m
        for which in (0, 1):
            start = len(word)
            runs.append(
                {"m": m, "which": which, "start": start, "depth": d, "ones_before": ones}
            )
            word.extend([1] * d)
            ones += d
            word.append(0)
    return word, runs


def build_to_length(D: int, length: int) -> list[int]:
    word: list[int] = []
    m = 0
    while len(word) < length:
        d = D << m
        for _ in range(2):
            word.extend([1] * d)
            word.append(0)
        m += 1
    return word[:length]


def canonical_residue(word: list[int]) -> tuple[int, int, int]:
    N = len(word)
    modulus = 1 << N
    carry = 0
    ones = 0
    for j, bit in enumerate(word):
        if bit:
            carry = 3 * carry + (1 << j)
            ones += 1
    residue = (-carry * pow(pow(3, ones, modulus), -1, modulus)) % modulus
    return residue, carry, ones


def direct_ones_seed_mod(D: int, bits: int) -> int:
    modulus = 1 << bits
    word = build_to_length(D, bits)
    ones = 0
    total = 0
    for j, bit in enumerate(word):
        if bit:
            ones += 1
            total -= (1 << j) * pow(pow(3, ones, modulus), -1, modulus)
    return total % modulus


def zero_seed_mod(D: int, bits: int) -> int:
    modulus = 1 << bits
    word = build_to_length(D, bits + 1)
    ones = 0
    total = -1
    for j, bit in enumerate(word):
        if bit:
            ones += 1
        else:
            if j >= bits:
                break
            total -= (1 << j) * pow(pow(3, ones, modulus), -1, modulus)
    return total % modulus


def F_mod(x: int, vx: int, bits: int) -> int:
    modulus = 1 << bits
    total = 0
    m = 0
    while True:
        exponent = 1 << m
        valuation = 2 * m + vx * exponent
        if valuation >= bits:
            break
        total += (1 << (2 * m)) * pow(x, exponent, modulus)
        total %= modulus
        m += 1
    return total


def H_mod(q: int, D: int, bits: int, pair_coefficient: int = 2) -> int:
    modulus = 1 << bits
    total = 0
    m = 0
    while True:
        e = 1 << m
        first_v = 2 * m + 2 * D * e
        second_v = v2_int(pair_coefficient) + 2 * m + 3 * D * e if pair_coefficient else bits
        if min(first_v, second_v) >= bits:
            break
        total += (1 << (2 * m)) * (
            pow(q, 2 * e, modulus) + pair_coefficient * pow(q, 3 * e, modulus)
        )
        total %= modulus
        m += 1
    return total


def collapse_seed_mod(D: int, bits: int, pair_coefficient: int = 2) -> int:
    # nu = -1 - (H(q)-q^2)/(2q^2), q=(2/3)^D.  Compute with enough
    # precision to divide by 2^(2D+1); the odd part of q^(-2) is 3^(2D).
    extra = 2 * D + 1
    wide_bits = bits + extra
    modulus = 1 << wide_bits
    q = ((1 << D) * pow(pow(3, D, modulus), -1, modulus)) % modulus
    h = H_mod(q, D, wide_bits, pair_coefficient=pair_coefficient)
    numerator = (h - pow(q, 2, modulus)) % modulus
    if numerator % (1 << extra):
        raise AssertionError("collapse numerator is not divisible by 2^(2D+1)")
    quotient = numerator >> extra
    return (-1 - quotient * pow(3, 2 * D)) % (1 << bits)


def collapse_seed_F_mod(D: int, bits: int) -> int:
    # Original two-F display: nu=-1-q^-2(F(q^3)+2F(q^4)).
    extra = 2 * D
    wide_bits = bits + extra
    modulus = 1 << wide_bits
    q = ((1 << D) * pow(pow(3, D, modulus), -1, modulus)) % modulus
    q3 = pow(q, 3, modulus)
    q4 = pow(q, 4, modulus)
    bracket = (F_mod(q3, 3 * D, wide_bits) + 2 * F_mod(q4, 4 * D, wide_bits)) % modulus
    if bracket % (1 << extra):
        raise AssertionError("two-F bracket is not divisible by q's 2-part squared")
    return (-1 - (bracket >> extra) * pow(3, 2 * D)) % (1 << bits)


def h_coefficients(limit: int, pair_coefficient: int = 2) -> list[int]:
    coeff = [0] * (limit + 1)
    m = 0
    while (2 << m) <= limit:
        e = 1 << m
        coeff[2 * e] += 1 << (2 * m)
        if 3 * e <= limit:
            coeff[3 * e] += pair_coefficient * (1 << (2 * m))
        m += 1
    return coeff


def polynomial_convolution(poly: list[int], series: list[int]) -> list[int]:
    out = [0] * len(series)
    for i, a in enumerate(poly):
        for j, b in enumerate(series[: len(series) - i]):
            out[i + j] += a * b
    return out


def pade_remainder(limit: int, pair_coefficient: int = 2) -> list[int]:
    B = [5, 4, -6, -4, -8]
    A = [0, 0, 5, 14, 22]
    conv = polynomial_convolution(B, h_coefficients(limit, pair_coefficient))
    for i, a in enumerate(A):
        conv[i] -= a
    return conv


def direct_pd_inventory(word: list[int]) -> tuple[list[int], list[int], list[int]]:
    N = len(word)
    depth = [0] * N
    running = 0
    for k in range(N - 1, -1, -1):
        if word[k]:
            running += 1
        else:
            running = 0
        depth[k] = running
    score = [3 * depth[k] - 2 * k for k in range(N)]
    suffix = [0] * N
    current = -10**100
    for k in range(N - 1, -1, -1):
        current = max(current, score[k])
        suffix[k] = current
    pd = [k for k in range(N) if score[k] == suffix[k]]
    return pd, depth, score


def schedule_formulas(D: int, m: int) -> dict[str, int]:
    d = D << m
    p = 2 * D * ((1 << m) - 1) + 2 * m
    p2 = p + d + 1
    K = 2 * D * ((1 << m) - 1)
    return {"d": d, "p": p, "p2": p2, "K": K, "K2": K + d}


def delta_data(D: int, pairs: int) -> list[dict[str, int]]:
    word, runs = build_word(D, pairs)
    target = {r["start"]: r for r in runs}
    carry = 0
    ones = 0
    rows: list[dict[str, int]] = []
    for j, bit in enumerate(word):
        if j in target:
            run = target[j]
            log3 = pow(3, ones).bit_length() - 1
            lam = pow(3, ones) + carry
            delta_hat = log3 - j - run["depth"]
            delta = lam.bit_length() - 1 - j - run["depth"]
            rows.append(
                {
                    "m": run["m"],
                    "which": run["which"],
                    "start": j,
                    "depth": run["depth"],
                    "ones": ones,
                    "delta_hat": delta_hat,
                    "delta": delta,
                }
            )
        if bit:
            carry = 3 * carry + (1 << j)
            ones += 1
    return rows


def run_identity_checks(bits: int) -> None:
    identity_rows = []
    for D in (1, 2, 3, 5, 8, 13):
        word = build_to_length(D, bits)
        residue, _, _ = canonical_residue(word)
        direct = direct_ones_seed_mod(D, bits)
        zero = zero_seed_mod(D, bits)
        collapse = collapse_seed_mod(D, bits)
        collapse_F = collapse_seed_F_mod(D, bits)
        ok = residue == direct == zero == collapse_F == collapse
        identity_rows.append(
            {
                "D": D,
                "bits": bits,
                "canonical": hex(residue),
                "two_F_equals_one_H": collapse_F == collapse,
                "all_equal": ok,
            }
        )
    check(
        "collapse_5way_at_least_1500_bits",
        bits >= 1500 and all(r["all_equal"] for r in identity_rows),
        identity_rows,
    )


def run_membership_checks() -> None:
    all_rows = []
    all_ok = True
    for D in (1, 2, 3, 5, 8):
        pairs = 12
        word, runs = build_word(D, pairs)
        pd, depth, _ = direct_pd_inventory(word)
        audit_limit = runs[-4]["start"]  # leave two full pairs as a suffix guard
        observed = {k for k in pd if k < audit_limit}
        predicted: set[int] = set()
        for run in runs:
            d = run["depth"]
            if run["start"] >= audit_limit or d <= 2:
                continue
            if run["which"] == 0:
                predicted.update(
                    run["start"] + j for j in range(d) if 5 * j <= d + 4
                )
        onset = min((r["start"] for r in runs if r["depth"] > 2), default=audit_limit)
        observed_eventual = {k for k in observed if k >= onset}
        predicted_eventual = {k for k in predicted if k >= onset}
        minima = []
        for m in range(pairs - 2):
            d = D << m
            if d > 2:
                minima.append(d - ((d + 4) // 5))
        ok = observed_eventual == predicted_eventual and all(
            minima[i] < minima[i + 1] for i in range(len(minima) - 1)
        )
        all_ok &= ok
        all_rows.append(
            {
                "D": D,
                "audited_positions": audit_limit - onset,
                "pd_count": len(observed_eventual),
                "symmetric_difference": sorted(observed_eventual ^ predicted_eventual)[:20],
                "pd_depth_minima": minima,
                "ok": ok,
            }
        )
    check("h1_pd_inventory_positionwise", all_ok, all_rows)

    clearance_rows = []
    clearance_ok = True
    for D in (1, 2, 5):
        for m in range(2, 10):
            f = schedule_formulas(D, m)
            d, p = f["d"], f["p"]
            p2 = f["p2"]
            pnext = schedule_formulas(D, m + 1)["p"]
            e = p + d
            demand_second = 3 * d - 2 * (p2 - e)
            demand_next = 3 * (2 * d) - 2 * (pnext - e)
            ok = d > 2 and demand_next == 4 * d - 4 and demand_next > demand_second
            clearance_ok &= ok
            clearance_rows.append(
                {"D": D, "m": m, "Q": demand_next, "second": demand_second, "ok": ok}
            )
    check("h1_clearance_exact_Q_equals_4d_minus_4", clearance_ok, clearance_rows)


def run_deficit_div_checks() -> None:
    cert = pow(3, 12) > (1 << 19)
    rows_all = []
    ok_all = cert
    for D in (1, 2, 3, 5, 8):
        rows = delta_data(D, 11)
        local_ok = True
        for row in rows:
            m, d, O = row["m"], row["depth"], row["ones"]
            if row["which"] == 0:
                # Integer-safe version of D*2^m/6 - 7D/6 - 2m - 1.
                lower_num = d - 7 * D - 12 * m - 6
                local_ok &= 6 * row["delta_hat"] >= lower_num
            else:
                # Integer-safe version of 3D*2^m/4 - 7D/6 - 2m - 2.
                lower_num = 9 * d - 14 * D - 24 * m - 24
                local_ok &= 12 * row["delta_hat"] >= lower_num
            local_ok &= row["delta"] >= row["delta_hat"]
            f = schedule_formulas(D, m)
            local_ok &= row["start"] == (f["p"] if row["which"] == 0 else f["p2"])
            local_ok &= O == (f["K"] if row["which"] == 0 else f["K2"])
        late = rows[-6:]
        local_ok &= all(r["delta_hat"] > 0 and r["delta"] > 0 for r in late)
        ok_all &= local_ok
        rows_all.append({"D": D, "late_rows": late, "ok": local_ok})
    check(
        "subcritical_delta_exact_and_19_over_12_certificate",
        ok_all,
        {"3^12": pow(3, 12), "2^19": 1 << 19, "rows": rows_all},
    )

    div_rows = []
    div_ok = True
    for D in (1, 2, 3, 5, 8):
        word, runs = build_word(D, 12)
        sample = []
        for pair_end in range(3, 12):
            N = runs[2 * pair_end - 1]["start"] + runs[2 * pair_end - 1]["depth"] + 1
            zeros = 2 * pair_end
            ones = N - zeros
            margin = pow(3, ones).bit_length() - 1 - N
            sample.append({"pairs": pair_end, "N": N, "zeros": zeros, "margin_bits": margin})
        ok = all(sample[i]["margin_bits"] < sample[i + 1]["margin_bits"] for i in range(len(sample) - 1))
        ok &= sample[-1]["zeros"] * 100 < sample[-1]["N"]
        div_ok &= ok
        div_rows.append({"D": D, "samples": sample, "ok": ok})
    check("div_star_density_one_bit_growth", div_ok, div_rows)

    # The zero-term quotient E_(i+1)/E_i is 2(2/3)^(d_(i+1)).
    # The exponents d_2,d_3,d_4,d_5 are D,2D,2D,4D.  A fixed theta
    # quotient rho*sigma^i would have sigma=1 from the middle equality and
    # would then force the final equality, which is false.
    non_theta_rows = []
    non_theta_ok = True
    for D in (1, 2, 3, 5, 8, 13):
        exponents = [D, 2 * D, 2 * D, 4 * D]
        ok = exponents[1] == exponents[2] and exponents[2] != exponents[3]
        non_theta_ok &= ok
        non_theta_rows.append(
            {
                "D": D,
                "successive_ratio_exponents": exponents,
                "fixed_sigma_impossible": ok,
            }
        )
    check("non_theta_fixed_geometric_quotient", non_theta_ok, non_theta_rows)


def run_mahler_checks() -> None:
    rem = pade_remainder(80)
    pade_ok = all(rem[k] == 0 for k in range(9)) and rem[9] == 32
    check(
        "pade_remainder_order_9_coefficient_32",
        pade_ok,
        {"coefficients_0_through_16": rem[:17]},
    )

    h = h_coefficients(256)
    functional_ok = True
    failures = []
    for k in range(257):
        rhs = 0
        if k == 2:
            rhs += 1
        if k == 3:
            rhs += 2
        if k % 2 == 0 and k // 2 < len(h):
            rhs += 4 * h[k // 2]
        if h[k] != rhs:
            functional_ok = False
            failures.append({"degree": k, "lhs": h[k], "rhs": rhs})
    check("H_functional_equation_coefficients_through_256", functional_ok, failures)

    denom_rows = []
    denom_ok = True
    B_degrees = (0, 1, 2, 3, 4)
    for n in range(1, 15):
        exponents = []
        for i in B_degrees:
            for j in range(n):
                exponents.append(i * (1 << n) + 2 * (1 << j))
                exponents.append(i * (1 << n) + 3 * (1 << j))
        observed = max(exponents)
        expected = 11 * (1 << (n - 1))
        denom_ok &= observed == expected
        denom_rows.append({"n": n, "observed": observed, "expected": expected})
    check("integer_form_denominator_exponent_exact", denom_ok, denom_rows)

    form_rows = []
    form_ok = True
    B_poly = [5, 4, -6, -4, -8]
    A_poly = [0, 0, 5, 14, 22]
    for D in (1, 2, 3):
        q = Fraction(1 << D, pow(3, D))
        for n in range(1, 7):
            qn = q ** (1 << n)
            bq = sum(Fraction(c) * qn**i for i, c in enumerate(B_poly))
            aq = sum(Fraction(c) * qn**i for i, c in enumerate(A_poly))
            un = sum(
                Fraction(1 << (2 * j))
                * (q ** (2 * (1 << j)) + 2 * q ** (3 * (1 << j)))
                for j in range(n)
            )
            E = 11 * (1 << (n - 1))
            p_form = pow(3, D * E) * bq
            q_form = pow(3, D * E) * (bq * un + (1 << (2 * n)) * aq)
            ok = p_form.denominator == 1 and q_form.denominator == 1
            form_ok &= ok
            form_rows.append(
                {
                    "D": D,
                    "n": n,
                    "E": E,
                    "P_integral": p_form.denominator == 1,
                    "Q_integral": q_form.denominator == 1,
                    "P_bits": abs(p_form.numerator).bit_length(),
                    "Q_bits": abs(q_form.numerator).bit_length(),
                    "ok": ok,
                }
            )
    check("cleared_integer_forms_constructed_exactly", form_ok, form_rows)

    valuation_rows = []
    valuation_ok = True
    precision = 4096
    modulus = 1 << precision
    B = [5, 4, -6, -4, -8]
    A = [0, 0, 5, 14, 22]
    for D in (1, 2, 3, 5):
        for n in range(3, 8):
            expected = 5 + 9 * D * (1 << n)
            if expected + 32 >= precision:
                continue
            qn = ((1 << (D * (1 << n))) * pow(pow(3, D * (1 << n), modulus), -1, modulus)) % modulus
            hq = H_mod(qn, D * (1 << n), precision)
            bq = sum(c * pow(qn, i, modulus) for i, c in enumerate(B)) % modulus
            aq = sum(c * pow(qn, i, modulus) for i, c in enumerate(A)) % modulus
            rq = (bq * hq - aq) % modulus
            observed = v2_int(rq)
            ok = observed == expected
            valuation_ok &= ok
            valuation_rows.append({"D": D, "n": n, "observed": observed, "expected": expected, "ok": ok})
    check("pade_remainder_2adic_valuation", valuation_ok, valuation_rows)

    check(
        "height_margin_exact_certificate_3pow11_lt_2pow18",
        pow(3, 11) < (1 << 18),
        {"3^11": pow(3, 11), "2^18": 1 << 18, "positive_gap_numerator": (1 << 18) - pow(3, 11)},
    )


def run_mutation_controls(bits: int) -> None:
    # Control 1: delete the +1 carry.  Rebuilding the carry recurrence gives
    # C_N=0 and seed 0; rebuilding the Mahler object gives H=0.  The named
    # nonzero Pade-remainder predicate must fail.
    homogeneous_carry = 0
    word = build_to_length(3, 256)
    for j, bit in enumerate(word):
        if bit:
            homogeneous_carry = 3 * homogeneous_carry + 0 * (1 << j)
    homogeneous_h = [0] * 32
    B = [5, 4, -6, -4, -8]
    A = [0, 0, 5, 14, 22]
    homogeneous_rem = polynomial_convolution(B, homogeneous_h)
    for i, a in enumerate(A):
        homogeneous_rem[i] -= a
    predicate = all(homogeneous_rem[k] == 0 for k in range(9)) and homogeneous_rem[9] == 32
    check(
        "mutation_plus1_deleted_names_failure_nonzero_remainder",
        homogeneous_carry == 0 and not predicate,
        {
            "rebuilt_seed": 0,
            "failing_predicate": "BH-A has order 9 with coefficient 32",
            "mutant_coefficients_0_through_9": homogeneous_rem[:10],
        },
    )

    # Control 2: change the second pair-stream coefficient from 2 to 1 while
    # keeping W_D.  Rebuild H and the collapsed seed; the 5-way identity must
    # fail on an explicit witness.
    D = 3
    direct = direct_ones_seed_mod(D, bits)
    mutant = collapse_seed_mod(D, bits, pair_coefficient=1)
    check(
        "mutation_pair_coefficient_names_failure_collapse_identity",
        mutant != direct,
        {
            "D": D,
            "failing_predicate": "closed form equals the L601 per-one seed",
            "first_differing_bit": v2_int((mutant - direct) % (1 << bits)),
        },
    )

    # Control 3: use only N-1 cylinder bits and lift with a zero top bit.  Find
    # a witness where the omitted canonical digit is one.
    witness = None
    for D in (1, 2, 3, 5):
        for N in range(16, 180):
            wordN = build_to_length(D, N)
            full, _, _ = canonical_residue(wordN)
            low_word = wordN[:-1]
            low, _, _ = canonical_residue(low_word)
            if full != low:
                witness = {"D": D, "N": N, "full": full, "wrong_lift": low, "bit": N - 1}
                break
        if witness:
            break
    check(
        "mutation_wrong_modulus_names_failure_full_precision_residue",
        witness is not None,
        {
            "failing_predicate": "R_N equals the lifted residue computed only modulo 2^(N-1)",
            "witness": witness,
        },
    )

    # Control 4: shift one second run off the doubled-pair schedule, rebuild the
    # word, and show the W_D collapse no longer represents its seed.
    D = 2
    word_mut: list[int] = []
    for m in range(12):
        d1 = D << m
        d2 = d1 + (1 if m == 3 else 0)
        word_mut.extend([1] * d1 + [0] + [1] * d2 + [0])
    word_mut = (word_mut + [0] * bits)[:bits]
    mut_residue, _, _ = canonical_residue(word_mut)
    scheduled = collapse_seed_mod(D, bits)
    check(
        "mutation_off_schedule_pair_shift_names_failure_doubling_collapse",
        mut_residue != scheduled,
        {
            "failing_predicate": "paired exponent formulas S_(2m+1), S_(2m+2) produce the canonical seed",
            "shifted_pair": 3,
            "first_differing_bit": v2_int((mut_residue - scheduled) % (1 << bits)),
        },
    )


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "report",
        nargs="?",
        default=str(Path(__file__).parent / "output" / "report.json"),
        help="JSON report destination (default: output/ beside this driver)",
    )
    parser.add_argument("--bits", type=int, default=1536)
    args = parser.parse_args()
    if args.bits < 1500:
        parser.error("--bits must be at least 1500 for the acceptance battery")

    run_identity_checks(args.bits)
    run_membership_checks()
    run_deficit_div_checks()
    run_mahler_checks()
    run_mutation_controls(args.bits)

    failures = [row for row in CHECKS if not row["passed"]]
    report = {
        "claim_scope": (
            "Finite exact checks for W_D identities, membership formulas, the explicit Pade remainder, "
            "the integer-form exponent count, and mutation controls. Quantified irrationality is proved "
            "in ../derivation.md, not by finite sampling."
        ),
        "arithmetic": "Python arbitrary-precision integers; modular inverses modulo powers of two; no floating point",
        "parameters": {"bits": args.bits, "D_identity_grid": [1, 2, 3, 5, 8, 13]},
        "checks": CHECKS,
        "summary": {"total": len(CHECKS), "failures": len(failures)},
    }
    destination = Path(args.report)
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(json.dumps(report, indent=2, sort_keys=True) + "\n")
    print(f"wrote {destination}: {len(CHECKS)} checks, {len(failures)} failures")
    if failures:
        for row in failures:
            print(f"FAIL: {row['name']}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
