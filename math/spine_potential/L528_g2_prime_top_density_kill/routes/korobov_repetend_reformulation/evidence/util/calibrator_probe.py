#!/usr/bin/env python3
"""Bounded Korobov first-hit/onset calibrator for plan 23.14 / P4."""

from __future__ import annotations

import itertools
import json
import math
from pathlib import Path
import random
import sys
import time


HERE = Path(__file__).resolve().parent
RUNGS = ((3, 2), (5, 3), (8, 5), (19, 12), (27, 17), (46, 29),
         (65, 41), (84, 53), (149, 94))
BS = (1, 4, 16, 64)
RUNG_CAP = 2_000_000
ONSET_CAP = 200_000
ANCHOR_COUNT = 64
SEED = 20260731
TRIAL_DIVISION_CAP = 100_000
GAMMAS = (0.1, 0.25, 0.5)


def hard_guard() -> None:
    if len(sys.argv) != 1:
        raise SystemExit("REGISTERED-DOMAIN GUARD: this calibrator takes no arguments")


def scan_hits(D: int, a: int, cap: int, known_order: int | None = None) -> dict[str, object]:
    hits = {str(sign): {str(B): None for B in BS} for sign in (1, -1)}
    symmetric = {str(B): None for B in BS}
    a %= D
    r = a
    limit = min(cap, known_order) if known_order is not None else cap
    order = None
    last_t = -1
    for t in range(limit):
        last_t = t
        plus, minus = r, (-r) % D
        for sign, y0 in ((1, plus), (-1, minus)):
            y = y0 or D
            for B in BS:
                if hits[str(sign)][str(B)] is None and y <= B:
                    hits[str(sign)][str(B)] = t
        ysym = min(plus, D - plus) if plus else D
        for B in BS:
            if symmetric[str(B)] is None and ysym <= B:
                symmetric[str(B)] = t
        r = (2 * r) % D
        if r == a:
            order = t + 1
            break
    if known_order is not None:
        if order != known_order:
            raise AssertionError((D, order, known_order))
        order = known_order
    return {
        "hits": hits,
        "symmetric_hits": symmetric,
        "exact_order": order,
        "last_t": last_t,
        "scan_cap": limit,
        "full_period_scanned": order is not None,
    }


def membership_of_coset(D: int, a: int, order: int) -> bytearray:
    membership = bytearray(D)
    r = a % D
    for _ in range(order):
        if membership[r]:
            raise AssertionError("orbit repeated before certified order")
        membership[r] = 1
        r = (2 * r) % D
    if r != a % D or sum(membership) != order:
        raise AssertionError("bad exact coset")
    return membership


def sampled_onset(D: int, a: int, order: int) -> dict[str, object]:
    membership = membership_of_coset(D, a, order)
    rng = random.Random(SEED ^ D ^ (a << 1))
    anchors = [rng.randrange(D) for _ in range(ANCHOR_COUNT)]
    counts = [0] * ANCHOR_COUNT
    cap = min(D, ONSET_CAP)
    onset = None
    onset_counts: list[int] | None = None
    for W in range(1, cap + 1):
        for idx, anchor in enumerate(anchors):
            counts[idx] += membership[(anchor + W) % D]
        # abs(count - order*W/D) <= .25*(order*W/D), exactly.
        if all(4 * abs(count * D - order * W) <= order * W for count in counts):
            onset = W
            onset_counts = list(counts)
            break
    out: dict[str, object] = {
        "definition": (
            "least sampled W with every one of 64 cyclic additive windows "
            "within 25 percent of (order/D)*W; not a stable-for-all-larger-W onset"
        ),
        "anchor_seed": SEED ^ D ^ (a << 1),
        "anchors_sampled_with_replacement": ANCHOR_COUNT,
        "search_cap": cap,
        "W_star": onset,
        "censored": onset is None,
        "density_numerator": order,
        "density_denominator": D,
    }
    if onset is not None and onset_counts is not None:
        expected = order * onset / D
        out.update(
            {
                "count_min": min(onset_counts),
                "count_max": max(onset_counts),
                "expected_float_orientation_only": expected,
                "max_relative_discrepancy_float_orientation_only": max(
                    abs(count - expected) / expected for count in onset_counts
                ),
            }
        )
    return out


def curve_fields(D: int) -> dict[str, object]:
    logD = math.log(D)
    korobov_log = logD ** (2 / 3)
    loglog = math.log(logD) if logD > 0 else None
    logloglog = math.log(loglog) if loglog is not None and loglog > 0 else None
    denom = (
        loglog - 3 * logloglog
        if loglog is not None and logloglog is not None
        else None
    )
    vandehey_log = logD / denom if denom is not None and denom > 0 else None
    return {
        "log_D": logD,
        "korobov_log_ceiling_proxy": korobov_log,
        "korobov_ceiling_proxy": math.exp(korobov_log) if korobov_log < 700 else None,
        "korobov_gamma_editions": ["1/(2*10^6)", "1/(3*10^6)"],
        "vandehey_formula_reading": "exp(log D/(log_2 D-3 log_3 D))",
        "vandehey_denominator": denom,
        "vandehey_log_ceiling_proxy": vandehey_log,
        "vandehey_ceiling_proxy": (
            math.exp(vandehey_log)
            if vandehey_log is not None and vandehey_log < 700
            else None
        ),
        "general_sqrtD_logD_proxy": math.sqrt(D) * logD,
    }


def trial_factor_bounded(n: int) -> dict[str, object]:
    original = n
    factors: list[list[int]] = []
    p = 3
    last_tested = 1
    while p <= TRIAL_DIVISION_CAP and p * p <= n:
        last_tested = p
        if n % p == 0:
            exponent = 0
            while n % p == 0:
                n //= p
                exponent += 1
            factors.append([p, exponent])
        p += 2
    residual_certified_prime = n > 1 and p * p > n
    if residual_certified_prime:
        factors.append([n, 1])
        n = 1
    return {
        "original": original,
        "prime_factors_certified": factors,
        "residual_unfactored": n,
        "residual_certified_prime": residual_certified_prime,
        "trial_division_cap": TRIAL_DIVISION_CAP,
        "last_trial_candidate": min(last_tested, TRIAL_DIVISION_CAP),
        "factorization_complete": n == 1,
    }


def phi_from_factorization(factors: list[tuple[int, int]]) -> int:
    out = 1
    for p, exponent in factors:
        out *= (p - 1) * p ** (exponent - 1)
    return out


def factor_small_complete(n: int) -> list[tuple[int, int]]:
    factors: list[tuple[int, int]] = []
    p = 2
    while p * p <= n:
        if n % p == 0:
            exponent = 0
            while n % p == 0:
                n //= p
                exponent += 1
            factors.append((p, exponent))
        p = 3 if p == 2 else p + 2
    if n > 1:
        factors.append((n, 1))
    return factors


def multiplicative_order_2(m: int, factors: list[tuple[int, int]]) -> int:
    assert m & 1
    phi = phi_from_factorization(factors)
    order = phi
    for p, exponent in factor_small_complete(phi):
        for _ in range(exponent):
            if order % p == 0 and pow(2, order // p, m) == 1:
                order //= p
            else:
                break
    assert pow(2, order, m) == 1
    return order


def accessible_divisors(
    D: int,
    factor_record: dict[str, object],
    whole_order: int | None,
) -> list[dict[str, object]]:
    primes = [(int(p), int(e)) for p, e in factor_record["prime_factors_certified"]]
    divisors: dict[int, list[tuple[int, int]]] = {}
    ranges = [range(e + 1) for _, e in primes]
    for exponents in itertools.product(*ranges):
        m = 1
        fac: list[tuple[int, int]] = []
        for (p, _), exponent in zip(primes, exponents):
            if exponent:
                m *= p**exponent
                fac.append((p, exponent))
        if m > 1:
            divisors[m] = fac
    rows: list[dict[str, object]] = []
    for m, fac in sorted(divisors.items()):
        order = multiplicative_order_2(m, fac)
        rows.append(
            {
                "m_prime": m,
                "source": "divisor of certified trial-factor part",
                "factorization": [[p, e] for p, e in fac],
                "ord_2": order,
                "ratios": {str(gamma): order / (m**gamma) for gamma in GAMMAS},
            }
        )
    if whole_order is not None and D not in divisors:
        rows.append(
            {
                "m_prime": D,
                "source": "whole rung with order certified by complete orbit scan",
                "factorization": None,
                "ord_2": whole_order,
                "ratios": {str(gamma): whole_order / (D**gamma) for gamma in GAMMAS},
            }
        )
    return rows


def smooth_comparables() -> list[dict[str, object]]:
    rows = []
    for alpha in range(2, 14):
        b = max(1, alpha // 2)
        a = max(1, round((alpha - b) * math.log(3) / math.log(2)))
        modulus = (2**a) * (3**b)
        rows.append(
            {
                "comparison_to_3_power_alpha": alpha,
                "a": a,
                "b": b,
                "modulus": modulus,
                "gcd_base2_modulus": 2**a,
                "applicable_to_binary_multiplicative_coset": False,
                "reduced_odd_denominator": 3**b,
                "reason": (
                    "2 is not a unit modulo 2^a*3^b; reducing the binary "
                    "rational strips 2^a and duplicates the 3^b row"
                ),
            }
        )
    return rows


def main() -> None:
    hard_guard()
    started = time.monotonic()
    rung_rows = []
    divisor_rows = []
    Ds = [abs(2**A - 3**K) for A, K in RUNGS]
    for i in range(1, len(RUNGS)):
        previous = Ds[i - 1]
        D = Ds[i]
        if D <= 1 or math.gcd(previous, D) != 1:
            continue
        a = pow(previous, -1, D)
        scan = scan_hits(D, a, RUNG_CAP)
        onset = (
            sampled_onset(D, a, int(scan["exact_order"]))
            if scan["exact_order"] is not None
            else {
                "W_star": None,
                "censored": True,
                "reason": "exact order did not close within rung cap",
                "search_cap": 0,
            }
        )
        factors = trial_factor_bounded(D)
        accessible = accessible_divisors(D, factors, scan["exact_order"])
        divisor_rows.append(
            {
                "pair": [list(RUNGS[i - 1]), list(RUNGS[i])],
                "D": D,
                "bounded_factorization": factors,
                "accessible_divisors": accessible,
            }
        )
        row = {
            "species": "S-unit rung",
            "pair": [list(RUNGS[i - 1]), list(RUNGS[i])],
            "D": D,
            "a": a,
            **scan,
            "sampled_onset": onset,
            "curves": curve_fields(D),
        }
        rung_rows.append(row)
        print(
            "RUNG "
            + json.dumps(
                {
                    "D": D,
                    "order": scan["exact_order"],
                    "W_star": onset.get("W_star"),
                    "onset_censored": onset.get("censored"),
                    "symmetric_hits": scan["symmetric_hits"],
                },
                sort_keys=True,
            ),
            flush=True,
        )

    prime_rows = []
    for alpha in range(2, 14):
        D = 3**alpha
        a = pow(5, alpha, D)
        order = 2 * 3 ** (alpha - 1)
        scan = scan_hits(D, a, order, known_order=order)
        onset = sampled_onset(D, a, order)
        row = {
            "species": "prime power",
            "alpha": alpha,
            "D": D,
            "a": a,
            **scan,
            "sampled_onset": onset,
            "curves": curve_fields(D),
        }
        prime_rows.append(row)
        print(
            "PPOWER "
            + json.dumps(
                {
                    "alpha": alpha,
                    "D": D,
                    "order": order,
                    "W_star": onset["W_star"],
                    "onset_censored": onset["censored"],
                    "symmetric_hits": scan["symmetric_hits"],
                },
                sort_keys=True,
            ),
            flush=True,
        )

    smooth_rows = smooth_comparables()
    result = {
        "probe": "P4_korobov_ceiling_calibrator",
        "registered_bounds": {
            "rung_step_cap": RUNG_CAP,
            "onset_W_cap": ONSET_CAP,
            "anchors": ANCHOR_COUNT,
            "anchor_seed": SEED,
            "trial_division_cap": TRIAL_DIVISION_CAP,
        },
        "rung_rows": rung_rows,
        "prime_power_rows": prime_rows,
        "smooth_2a3b_comparables": smooth_rows,
        "accessible_divisor_order_rows": divisor_rows,
        "gamma_values": list(GAMMAS),
        "gamma_edition_discrepancy_unresolved": ["1/(2*10^6)", "1/(3*10^6)"],
        "scope": (
            "finite calibration only; sampled first-pass onsets are not "
            "anchor-uniform theorems and every cited ceiling is enemy-direction"
        ),
        "elapsed_seconds": time.monotonic() - started,
    }
    (HERE / "tables.json").write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")
    summary = {
        "rungs": len(rung_rows),
        "rungs_with_exact_order": sum(
            row["exact_order"] is not None for row in rung_rows
        ),
        "rungs_with_sampled_onset": sum(
            row["sampled_onset"].get("W_star") is not None for row in rung_rows
        ),
        "prime_powers": len(prime_rows),
        "prime_powers_with_sampled_onset": sum(
            row["sampled_onset"]["W_star"] is not None for row in prime_rows
        ),
        "smooth_comparables_inapplicable": sum(
            not row["applicable_to_binary_multiplicative_coset"]
            for row in smooth_rows
        ),
        "accessible_divisor_rows": sum(
            len(row["accessible_divisors"]) for row in divisor_rows
        ),
        "elapsed_seconds": result["elapsed_seconds"],
    }
    (HERE / "verdict.json").write_text(json.dumps(summary, indent=2, sort_keys=True) + "\n")
    print("RESULT " + json.dumps(summary, sort_keys=True), flush=True)


if __name__ == "__main__":
    main()

