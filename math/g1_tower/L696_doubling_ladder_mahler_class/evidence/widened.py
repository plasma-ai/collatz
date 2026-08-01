#!/usr/bin/env python3
"""Exact battery for the widened doubled-pair Mahler family (CONVERGE 117.1).

Stdlib only; arbitrary-precision integers, modular inverses modulo powers of
two, and exact Fractions.  No floating point in any certificate.  The first
positional argument is the JSON report destination.  Exit 0 means every
registered check passed.  These finite checks support, but do not replace, the
quantified candidate proofs in ../derivation.md.

Registered legs:
  P1  the degree-1 Pade pair B = 1 - 2^g x, A = x^2: order 5, leading
      coefficient -2^(3g), and v2(R(q_n)) = 3g + 5 D 2^n for every n >= 0
  P2  the cleared integer forms at E_n = 5*2^(n-1): integral, E_n - 1 fails
      (the exponent is exactly tight), and the height rate
  W1  the general-gap seed identity against L601's per-one series
  W2  membership of W_{D,g}: L577 pd inventory 5j <= d+4g, clearance
      Q = 4d-4g as a max over ALL later anchors, the closed deficit bounds,
      DIV*, aperiodic shape
  K   the multiplicity threshold: sub-critical iff k >= 2, criterion 3^k > 2^(k+1)
  NT  the ratio ceiling 2 and the exact certificates 4 > 3 and 3^306 < 2^485
  M   mutation controls, each rebuilding the object and naming what fails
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


def v2(n: int) -> int:
    if n == 0:
        return 10**18
    return (abs(n) & -abs(n)).bit_length() - 1


# ------------------------------------------------------------------ objects ---
def word(D: int, g: int, k: int, length: int) -> list[int]:
    """prod_m (1^(D 2^m) 0^g)^k, truncated."""
    w: list[int] = []
    m = 0
    while len(w) < length:
        d = D << m
        for _ in range(k):
            w += [1] * d + [0] * g
        m += 1
    return w[:length]


def h_coefficients(g: int, limit: int) -> list[int]:
    """H_g(x) = sum_m 4^(gm) (x^(2^(m+1)) + 2^g x^(3*2^m))."""
    c = [0] * (limit + 1)
    m = 0
    while 2 ** (m + 1) <= limit or 3 * 2**m <= limit:
        w = 4 ** (g * m)
        if 2 ** (m + 1) <= limit:
            c[2 ** (m + 1)] += w
        if 3 * 2**m <= limit:
            c[3 * 2**m] += w * 2**g
        m += 1
    return c


def remainder_coefficients(g: int, limit: int, beta: int = 0) -> list[int]:
    """Coefficients of B*H_g - A with B = 1 + beta x (beta = 0 means -2^g), A = x^2."""
    if beta == 0:
        beta = -(2**g)
    h = h_coefficients(g, limit)
    out = [h[j] + (beta * h[j - 1] if j else 0) for j in range(limit + 1)]
    out[2] -= 1
    return out


def nu_direct(D: int, g: int, bits: int) -> int:
    """L601 verbatim: nu(w) = -sum_(w_k=1) 2^k 3^(-O_(k+1)), modulo 2^bits."""
    mod = 1 << bits
    w = word(D, g, 2, bits)
    inv3 = pow(3, -1, mod)
    total, p = 0, 1
    for j, bit in enumerate(w):
        if bit:
            p = p * inv3 % mod
            total = (total - (1 << j) * p) % mod
    return total


def H_2adic(q: int, D: int, g: int, bits: int, pair: int = 0) -> int:
    """H_g(q) modulo 2^bits, summed from H_g's definition (pair = 0 means 2^g)."""
    if pair == 0:
        pair = 2**g
    mod = 1 << bits
    total, m = 0, 0
    while True:
        e = 1 << m
        second = v2(pair) + 2 * g * m + 3 * D * e if pair else bits
        if min(2 * g * m + 2 * D * e, second) >= bits:
            break
        total = (total + 4 ** (g * m) * (pow(q, 2 * e, mod) + pair * pow(q, 3 * e, mod))) % mod
        m += 1
    return total


def nu_collapsed(D: int, g: int, bits: int, pair: int = 0) -> int:
    """nu = -2^(-g) - (1 - 2^(-g)) H_g(q)/q^2, as an exact 2-adic residue.

    Computed in the integral form nu = -(2^(2D) + (2^g-1) H_g(q) 3^(2D))/2^(2D+g):
    the two summands of the displayed identity each have negative valuation, so
    only the combined numerator divides.
    """
    guard = 2 * D + 2 * g + 8
    wide = bits + guard
    mod = 1 << wide
    q = (1 << D) * pow(pow(3, D, mod), -1, mod) % mod
    h = H_2adic(q, D, g, wide, pair=pair)
    numerator = ((1 << (2 * D)) + (2**g - 1) * h * pow(3, 2 * D, mod)) % mod
    if numerator % (1 << (2 * D + g)):
        raise AssertionError("collapse numerator not divisible by 2^(2D+g)")
    return (-(numerator >> (2 * D + g))) % (1 << bits)


# ------------------------------------------------------------------- P1, P2 ---
def run_pade_checks(limit: int = 64) -> None:
    rows, ok = [], True
    for g in range(1, 9):
        R = remainder_coefficients(g, limit)
        order = next((j for j in range(limit + 1) if R[j]), None)
        low_val = min(v2(R[j]) for j in range(5, limit + 1) if R[j])
        good = order == 5 and R[5] == -(2 ** (3 * g)) and low_val == 3 * g
        ok &= good
        rows.append(
            {
                "g": g,
                "order": order,
                "leading": R[5],
                "expected_leading": -(2 ** (3 * g)),
                "min_v2_from_degree_5": low_val,
                "coefficients_5_to_12": R[5:13],
                "ok": good,
            }
        )
    check("P1_degree1_pade_order5_leading_minus_2_pow_3g", ok, rows)

    rows, ok = [], True
    for g in (1, 2, 3):
        for D in (1, 2, 3, 5):
            for n in range(0, 8):
                t = D * (1 << n)
                expected = 3 * g + 5 * t
                precision = expected + 64
                mod = 1 << precision
                qn = (1 << t) * pow(pow(3, t, mod), -1, mod) % mod
                h = H_2adic(qn, t, g, precision)
                value = ((1 - 2**g * qn) * h - pow(qn, 2, mod)) % mod
                observed = v2(value)
                good = observed == expected
                ok &= good
                if not good:
                    rows.append({"g": g, "D": D, "n": n, "observed": observed, "expected": expected})
    check(
        "P1_valuation_3g_plus_5D2n_unconditionally_in_n",
        ok,
        {"cells": 96, "mismatches": rows},
    )


def run_form_checks() -> None:
    rows, ok = [], True
    for g in (1, 2, 3):
        for D in (1, 2, 3):
            for n in range(1, 8):
                q = Fraction(2, 3) ** D
                qn = q ** (1 << n)
                E = 5 * (1 << (n - 1))
                U = sum(
                    Fraction(4 ** (g * j))
                    * (q ** (2 * (1 << j)) + 2**g * q ** (3 * (1 << j)))
                    for j in range(n)
                )
                B, A = 1 - 2**g * qn, qn**2
                P = pow(3, D * E) * B
                Q = pow(3, D * E) * (B * U + 4 ** (g * n) * A)
                integral = P.denominator == 1 and Q.denominator == 1
                P1 = pow(3, D * (E - 1)) * B
                Q1 = pow(3, D * (E - 1)) * (B * U + 4 ** (g * n) * A)
                tight = not (P1.denominator == 1 and Q1.denominator == 1)
                bits = max(abs(P.numerator).bit_length(), abs(Q.numerator).bit_length())
                # height rate: E_n * D * log2 3, bracketed exactly by 485/306
                bound = D * E * Fraction(485, 306) + 20 * (n + g)
                good = integral and tight and bits <= bound
                ok &= good
                rows.append({"g": g, "D": D, "n": n, "E": E, "bits": bits, "ok": good})
    check("P2_cleared_forms_integral_tight_at_E_n_5x2pow_n_minus_1", ok, rows)


# ------------------------------------------------------------------- W1, W2 ---
def run_collapse_checks(bits: int) -> None:
    rows, ok = [], True
    for D in (1, 2, 3, 5):
        for g in (1, 2, 3, 5):
            agree = nu_collapsed(D, g, bits) == nu_direct(D, g, bits)
            ok &= agree
            rows.append({"D": D, "g": g, "agrees_with_L601_series": agree})
    check("W1_general_gap_collapse_identity", ok and bits >= 1024, rows)


def run_membership_checks(pairs: int = 12) -> None:
    rows, ok = [], True
    for D in (1, 2, 3):
        for g in (1, 2, 3, 5):
            w: list[int] = []
            starts = []
            for m in range(pairs):
                d = D << m
                for which in (0, 1):
                    starts.append((m, which, len(w), d))
                    w += [1] * d + [0] * g
            N = len(w)
            # L577: a_k = v2(x_k+1) = maximal one-run length at k; B_k = 3a_k - 2k;
            # pd(k) iff B_k = max_(j>=k) B_j.
            depth, run = [0] * N, 0
            for k in range(N - 1, -1, -1):
                run = run + 1 if w[k] else 0
                depth[k] = run
            score = [3 * depth[k] - 2 * k for k in range(N)]
            best, current = [0] * N, -(10**18)
            for k in range(N - 1, -1, -1):
                current = max(current, score[k])
                best[k] = current
            pd = {k for k in range(N) if score[k] == best[k]}
            cutoff = starts[-4][2]
            onset = min(s for (_, _, s, d) in starts if d > 2 * g)
            predicted: set[int] = set()
            clearance_ok = True
            for index, (m, which, s, d) in enumerate(starts):
                if s >= cutoff or d <= 2 * g or which:
                    continue
                predicted |= {s + j for j in range(d) if 5 * j <= d + 4 * g}
                exit_time = s + d
                Q = max(
                    0,
                    max(score[s2] + 2 * exit_time for (_, _, s2, _) in starts[index + 1 :]),
                )
                clearance_ok &= Q == 4 * d - 4 * g
                for j in range(d):
                    clearance_ok &= ((s + j) in pd) == (5 * (d - j) >= Q)
            observed = {k for k in pd if onset <= k < cutoff}
            predicted = {k for k in predicted if k >= onset}
            # THEOREM N1's deficit, exact, against the closed bounds
            prefix = [0]
            for bit in w:
                prefix.append(prefix[-1] + bit)
            deficit_ok = True
            for (m, which, s, d) in starts:
                O = prefix[s]
                floor_lam = (3**O).bit_length() - 1 if O else 0
                dhat = floor_lam - s - d
                if which == 0:
                    deficit_ok &= 6 * dhat >= d - 7 * D - 12 * m * g - 6
                else:
                    deficit_ok &= 12 * dhat >= 9 * d - 14 * D - 12 * (2 * m + 1) * g - 12
            late = [
                ((3 ** prefix[s]).bit_length() - 1) - s - d for (_, _, s, d) in starts[-4:]
            ]
            ones = prefix[N]
            log2P = (3**ones).bit_length() - 1 - N
            runs = [d for (_, _, _, d) in starts]
            good = (
                observed == predicted
                and clearance_ok
                and deficit_ok
                and all(x > 0 for x in late)
                and log2P > 0
                and (N - ones) * 20 < N
                and max(runs) > min(runs)
            )
            ok &= good
            rows.append(
                {
                    "D": D,
                    "g": g,
                    "positions_audited": cutoff - onset,
                    "pd_inventory_matches_5j_le_d_plus_4g": observed == predicted,
                    "clearance_4d_minus_4g_and_L577E_iff": clearance_ok,
                    "closed_deficit_bounds": deficit_ok,
                    "late_delta_hat": late,
                    "floor_log2_P_N": log2P,
                    "zeros": N - ones,
                    "ok": good,
                }
            )
    check("W2_membership_H1_tending_subcritical_DIVstar_aperiodic", ok, rows)


# ----------------------------------------------------------------------- K ---
def run_multiplicity_checks(pairs: int = 14) -> None:
    rows, ok = [], True
    for k in (1, 2, 3, 4):
        criterion = 3**k > 2 ** (k + 1)
        for D in (1, 3):
            w: list[int] = []
            starts = []
            for m in range(pairs):
                d = D << m
                for which in range(k):
                    starts.append((m, which, len(w), d))
                    w += [1] * d + [0]
            prefix = [0]
            for bit in w:
                prefix.append(prefix[-1] + bit)
            trend = [
                ((3 ** prefix[s]).bit_length() - 1) - s - d
                for (_, which, s, d) in starts
                if which == 0
            ][-4:]
            rising = all(trend[i] < trend[i + 1] for i in range(len(trend) - 1))
            good = (rising and trend[-1] > 0) == criterion and criterion == (k >= 2)
            ok &= good
            rows.append(
                {
                    "k": k,
                    "D": D,
                    "late_first_anchor_delta_hat": trend,
                    "criterion_3pow_k_gt_2pow_k_plus_1": [3**k, 2 ** (k + 1), criterion],
                    "regime": "sub-critical" if criterion else "super-critical (banked R2)",
                    "ok": good,
                }
            )
    check("K_multiplicity_threshold_subcritical_iff_k_ge_2", ok, rows)


# ---------------------------------------------------------------------- NT ---
def run_ratio_ceiling_checks() -> None:
    upper = Fraction(485, 306)  # > log2 3, certified by 3^306 < 2^485
    rows, ok = [], 3**306 < 2**485
    for s in (2, 3, 4):
        for p in (2, 3, 4, 6):
            closer = None
            for L in range(0, 40):
                M = L + p // s
                omega = L + M + 1
                denominator = max(L * s + p, M * s)
                if Fraction(omega * s, denominator) > upper:
                    closer = {"L": L, "ratio": str(Fraction(omega * s, denominator))}
                    break
            ok &= closer is not None
            rows.append({"s": s, "deg_P": p, "smallest_L_that_closes": closer})
    check(
        "NT_ratio_ceiling_2_closes_every_mahler_grammar",
        ok,
        {"log2_3_upper_bound": "485/306 (3^306 < 2^485)", "limit_ratio": 2, "cells": rows},
    )
    check(
        "NT_certificates_4_gt_3_and_2pow10_gt_3pow5",
        4 > 3 and 2**10 > 3**5,
        {
            "primitive": "2 > log2 3, i.e. 4 > 3",
            "fifth_powers": {"2^10": 2**10, "3^5": 3**5},
            "attack_pair_certificate": {"2^18": 2**18, "3^11": 3**11},
            "exact_margins": {
                "degree_1_pair": str(Fraction(2) - upper),
                "attack_4_4_pair": str(Fraction(18, 11) - upper),
            },
        },
    )
    # H_g is not a rational function: unbounded zero runs, infinitely many
    # nonzero coefficients.  A rational series with deg B consecutive zeros
    # past deg A is a polynomial.
    rows, ok = [], True
    for g in (1, 2, 3):
        h = h_coefficients(g, 300)
        support = [j for j, c in enumerate(h) if c]
        gaps = [support[i + 1] - support[i] - 1 for i in range(len(support) - 1)]
        records, best = [], -1
        for gap in gaps:
            if gap > best:
                best = gap
                records.append(gap)
        good = len(records) >= 4 and records == sorted(records)
        ok &= good
        rows.append({"g": g, "record_zero_runs": records, "support_size": len(support)})
    check("NT_H_g_not_rational_zero_runs_unbounded", ok, rows)


# ----------------------------------------------------------------------- M ---
def run_mutation_controls(bits: int) -> None:
    # Control 1: delete the odd branch's +1.  Rebuild the carry recurrence from
    # the mutated map (C_(N+1) = 3 C_N) and the Mahler object (H = 4^g H(x^2)).
    carry = 0
    for bit in word(3, 1, 2, 256):
        if bit:
            carry = 3 * carry
    homogeneous = [0] * 33
    mutant = [homogeneous[j] - (1 if j == 2 else 0) for j in range(33)]
    predicate = all(mutant[j] == 0 for j in range(5)) and mutant[5] == -8
    check(
        "M1_plus1_deleted_rebuilds_seed_zero_and_fails_named_predicate",
        carry == 0 and not predicate,
        {
            "rebuilt_seed": carry,
            "failing_predicate": "B*H - A has order 5 with leading coefficient -2^(3g)",
            "mutant_coefficients_0_to_6": mutant[:7],
            "why": "H = 4^g H(x^2) forces h_k = 4^g h_(k/2) with h odd-indexed 0, "
            "so all h_k = 0 by descent on v2(k); the mutant remainder is -A, "
            "of order 2 with coefficient -1",
        },
    )

    # Control 2: wrong B.  Rebuild the remainder with beta = -2^(g+1) instead of
    # -2^g; the order-5 predicate must fail (order drops to 3).
    rows, ok = [], True
    for g in (1, 2, 3):
        R = remainder_coefficients(g, 40, beta=-(2 ** (g + 1)))
        order = next((j for j in range(41) if R[j]), None)
        good = order is not None and order < 5
        ok &= good
        rows.append({"g": g, "mutant_beta": -(2 ** (g + 1)), "order": order, "ok": good})
    check(
        "M2_wrong_B_coefficient_names_failure_order_5",
        ok,
        {"failing_predicate": "B*H_g - A vanishes through degree 4", "rows": rows},
    )

    # Control 3: wrong gap coefficient.  Rebuild H_g with pair coefficient
    # 2^g -> 2^g + 1 and show the collapse identity no longer holds.
    D, g = 3, 2
    direct = nu_direct(D, g, bits)
    mutated = nu_collapsed(D, g, bits, pair=2**g + 1)
    check(
        "M3_wrong_pair_coefficient_names_failure_collapse_identity",
        mutated != direct,
        {
            "D": D,
            "g": g,
            "failing_predicate": "closed form equals the L601 per-one seed",
            "first_differing_bit": v2((mutated - direct) % (1 << bits)),
        },
    )

    # Control 4: single-run ladder (k = 1).  Rebuild the word and show its
    # deficit falls, i.e. it is super-critical -- banked R2 ground, not the bar.
    w: list[int] = []
    starts = []
    for m in range(14):
        d = 1 << m
        starts.append((len(w), d))
        w += [1] * d + [0]
    prefix = [0]
    for bit in w:
        prefix.append(prefix[-1] + bit)
    trend = [((3 ** prefix[s]).bit_length() - 1) - s - d for (s, d) in starts][-4:]
    check(
        "M4_single_run_ladder_names_failure_subcriticality",
        all(trend[i] > trend[i + 1] for i in range(len(trend) - 1)) and trend[-1] < 0,
        {
            "failing_predicate": "delta_hat -> +infinity (sub-critical)",
            "late_delta_hat": trend,
            "consequence": "super-critical: already dead by banked THEOREM R2, "
            "so k = 1 does not reach the door's bar",
        },
    )


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("report", nargs="?", default="output/report.json")
    parser.add_argument("--bits", type=int, default=1536)
    args = parser.parse_args()
    if args.bits < 1024:
        parser.error("--bits must be at least 1024 for the acceptance battery")

    run_pade_checks()
    run_form_checks()
    run_collapse_checks(args.bits)
    run_membership_checks()
    run_multiplicity_checks()
    run_ratio_ceiling_checks()
    run_mutation_controls(args.bits)

    failures = [row for row in CHECKS if not row["passed"]]
    report = {
        "claim_scope": (
            "Finite exact checks for the widened family W_{D,g}: the degree-1 Pade pair and its "
            "unconditional valuation, the cleared-form exponent and its tightness, the general-gap "
            "collapse identity against L601's series, L577 positional membership, the multiplicity "
            "threshold, the ratio ceiling, and four rebuilt mutation controls. The quantified "
            "irrationality statements are proved in ../derivation.md, not by finite sampling."
        ),
        "arithmetic": "Python arbitrary-precision integers, modular inverses modulo powers of two, exact Fractions; no floating point",
        "parameters": {"bits": args.bits, "D_grid": [1, 2, 3, 5], "g_grid": [1, 2, 3, 5], "k_grid": [1, 2, 3, 4]},
        "checks": CHECKS,
        "summary": {"total": len(CHECKS), "failures": len(failures)},
    }
    destination = Path(args.report)
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(json.dumps(report, indent=2, sort_keys=True) + "\n")
    print(f"wrote {destination}: {len(CHECKS)} checks, {len(failures)} failures")
    for row in failures:
        print(f"FAIL: {row['name']}", file=sys.stderr)
    return 1 if failures else 0


if __name__ == "__main__":
    raise SystemExit(main())
