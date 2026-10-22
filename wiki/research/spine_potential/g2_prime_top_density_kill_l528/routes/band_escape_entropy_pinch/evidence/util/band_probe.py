#!/usr/bin/env python3
"""Bounded exact probe for the band--escape-time entropy pinch.

Decisive booleans use Python integers only.  Decimal logarithms are emitted
solely as readable diagnostics; no pass/fail decision depends on them.
"""

from __future__ import annotations

import argparse
import json
from decimal import Decimal, getcontext
from functools import lru_cache
from pathlib import Path


def shortcut(x: int) -> int:
    return (3 * x + 1) // 2 if x & 1 else x // 2


def greedy_depths(n: int) -> tuple[list[int], list[int], list[int]]:
    """The exact c=2 witness; return depths, D-prefix sums, band failures.

    Maintain 3^D and 2^(D+j) incrementally.  Re-exponentiating at all 60,000
    indices is needlessly quadratic in the bit length.
    """
    ds: list[int] = []
    Dprefix = [0]
    D = 0
    num = 1  # 3^D
    den = 1  # 2^(D+j)
    band_failures: list[int] = []
    for j in range(n):
        if j >= 74:
            sq = (j + 2) ** 2
            if not (2 * num > den * sq and num < 2 * den * sq):
                band_failures.append(j)
        if j < 74:
            d = 2
        else:
            # rho_j < 2 log_2(j+2) iff
            # 3^D < 2^(D+j) (j+2)^2.
            d = 2 if num < den * (j + 2) ** 2 else 1
        ds.append(d)
        D += d
        num *= 3**d
        den <<= d + 1
        Dprefix.append(D)
    # Also check the terminal endpoint j=n used by the last scanned window.
    if n >= 74:
        sq = (n + 2) ** 2
        if not (2 * num > den * sq and num < 2 * den * sq):
            band_failures.append(n)
    return ds, Dprefix, band_failures


def exact_band_at(j: int, D: int) -> bool:
    """Exact check |rho_j - 2 log_2(j+2)| < 1."""
    sq = (j + 2) ** 2
    # sq/2 < 3^D / 2^(D+j) < 2 sq.
    return (
        2 * 3**D > (1 << (D + j)) * sq
        and 3**D < (1 << (D + j + 1)) * sq
    )


@lru_cache(maxsize=None)
def exact_c2_window_balance(delta_D: int, ell: int) -> bool:
    """Exact equivalent of |Delta rho| < 4 for c=2.

    2^Delta_rho = 3^delta_D / 2^(delta_D+ell).
    """
    den = 1 << (delta_D + ell)
    num = 3**delta_D
    return 16 * num > den and num < 16 * den


def t_word(ds: list[int]) -> bytes:
    out = bytearray()
    for d in ds:
        out.extend(b"1" * d)
        out.append(ord("0"))
    return bytes(out)


def factor_complexities(word: bytes, lengths: list[int]) -> dict[str, int]:
    return {
        str(n): len({word[i : i + n] for i in range(len(word) - n + 1)})
        for n in lengths
    }


def orbit_prefix(seed: int, cap: int) -> tuple[list[int], list[int], int | None]:
    xs: list[int] = []
    bits: list[int] = []
    seen: dict[int, int] = {}
    x = seed
    repeat_at = None
    for _ in range(cap):
        if x in seen:
            repeat_at = seen[x]
            break
        seen[x] = len(xs)
        xs.append(x)
        bits.append(x & 1)
        x = shortcut(x)
    return xs, bits, repeat_at


def theorem_a_census(seed_max: int, step_cap: int, n_max: int) -> dict:
    checked = 0
    violations: list[dict] = []
    sharp = None
    for seed in range(1, seed_max + 1):
        xs, bits, _ = orbit_prefix(seed, step_cap)
        for n in range(2, n_max + 1):
            tau = next((j for j, x in enumerate(xs) if x + 1 > 1 << n), None)
            if tau is None or tau == 0 or tau + n > len(bits):
                continue
            factors = [tuple(bits[i : i + n]) for i in range(tau)]
            checked += 1
            if len(set(factors)) != tau:
                violations.append({"seed": seed, "N": n, "tau": tau})
            # Registered +1 boundary mutation: the theorem does not promise
            # injectivity after adjoining position tau.  Search for a sharp
            # bounded witness rather than assuming one.
            if sharp is None and tau + n <= len(bits):
                f_tau = tuple(bits[tau : tau + n])
                try:
                    i = factors.index(f_tau)
                except ValueError:
                    pass
                else:
                    sharp = {
                        "seed": seed,
                        "N": n,
                        "tau": tau,
                        "earlier_position": i,
                        "factor": "".join(map(str, f_tau)),
                    }
    return {
        "seed_bound": seed_max,
        "step_cap": step_cap,
        "N_bound": n_max,
        "nonvacuous_cases": checked,
        "violations": violations,
        "tau_plus_one_sharpness_control": sharp,
    }


def parse_runs(bits: list[int]) -> tuple[list[int], list[int]]:
    """Parse an initial 1-run/0-run anchor representation."""
    ds, gs = [], []
    i = 0
    while i < len(bits):
        if bits[i] != 1:
            i += 1
            continue
        j = i
        while j < len(bits) and bits[j] == 1:
            j += 1
        d = j - i
        k = j
        while k < len(bits) and bits[k] == 0:
            k += 1
        if k == len(bits):
            break
        ds.append(d)
        gs.append(k - j)
        i = k
    return ds, gs


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--anchors", type=int, required=True)
    ap.add_argument("--complexity-lengths", required=True)
    ap.add_argument("--balance-lengths", required=True)
    ap.add_argument("--orbit-seed-max", type=int, required=True)
    ap.add_argument("--orbit-step-cap", type=int, required=True)
    ap.add_argument("--orbit-n-max", type=int, required=True)
    ap.add_argument("--output", type=Path, required=True)
    args = ap.parse_args()

    if not (1000 <= args.anchors <= 100_000):
        raise SystemExit("--anchors must be in [1000,100000]")
    complexity_lengths = [int(x) for x in args.complexity_lengths.split(",")]
    balance_lengths = [int(x) for x in args.balance_lengths.split(",")]
    if max(complexity_lengths + balance_lengths) > args.anchors // 4:
        raise SystemExit("registered windows are too long for the prefix")

    ds, Dprefix, band_failures = greedy_depths(args.anchors)
    if band_failures:
        raise AssertionError(f"exact band failure at {band_failures[:3]}")

    getcontext().prec = 70
    ln2 = Decimal(2).ln()
    lam = Decimal(3).ln() / ln2
    gamma = (Decimal(2) - lam) / (lam - Decimal(1))
    B2 = Decimal(4) / (lam - Decimal(1))

    balance_rows = []
    balance_failures = []
    for ell in balance_lengths:
        min_K = None
        max_K = None
        argmin = None
        argmax = None
        windows = 0
        # The word is certified band-locked only from J=74.  Thus the exact
        # theorem condition is j >= max(J,ell); starts before J are the finite
        # exceptional factors absorbed into the O(N) term.
        start_j = max(74, ell)
        for j in range(start_j, args.anchors - ell + 1):
            delta_D = Dprefix[j + ell] - Dprefix[j]
            K = delta_D - ell
            if not exact_c2_window_balance(delta_D, ell):
                balance_failures.append((j, ell, K))
            if min_K is None or K < min_K:
                min_K, argmin = K, j
            if max_K is None or K > max_K:
                max_K, argmax = K, j
            windows += 1
        candidates = [
            (abs(Decimal(min_K) - gamma * Decimal(ell)), argmin),
            (abs(Decimal(max_K) - gamma * Decimal(ell)), argmax),
        ]
        max_dev, max_dev_at = max(candidates)
        balance_rows.append(
            {
                "ell": ell,
                "start_j": start_j,
                "windows_exhausted": windows,
                "max_abs_K_minus_gamma_ell": str(max_dev),
                "argmax_j": max_dev_at,
                "min_K": min_K,
                "max_K": max_K,
                "B_c2": str(B2),
            }
        )
    if balance_failures:
        raise AssertionError(f"balance failure {balance_failures[:3]}")

    word = t_word(ds)
    complexities = factor_complexities(word, complexity_lengths)
    anchor_word = bytes(ds)
    anchor_complexities = factor_complexities(anchor_word, complexity_lengths)
    expected_fixture = {"8": 20, "16": 61, "32": 215, "64": 688, "128": 1832}
    # The survey counted the factors of the 60,000-anchor prefix.  A shorter
    # prefix has fewer factors, so the fixture is checked only at that length.
    fixture_anchors = 60_000
    fixture_ok = None
    fixture_stream_mislabeled = None
    if args.anchors == fixture_anchors:
        fixture_ok = all(
            anchor_complexities.get(k) == v
            for k, v in expected_fixture.items()
            if int(k) in complexity_lengths
        )
        if not fixture_ok:
            raise AssertionError(
                "survey fixture was not reproduced on either identified stream: "
                f"anchor={anchor_complexities}, expected={expected_fixture}"
            )
        # The report labels these numbers as T-word complexities, but exact
        # recomputation locates them on the anchor depth word.  Keep the
        # correction explicit; the true T-word counts are smaller and do not
        # hurt the pinch.
        fixture_stream_mislabeled = complexities != expected_fixture
    complexity_rows = []
    for n in complexity_lengths:
        p = complexities[str(n)]
        rate = Decimal(p).ln() / ln2 / Decimal(n)
        complexity_rows.append({"N": n, "p": p, "log2_p_over_N": str(rate)})

    # Exact adversarial mutation: a planted 64-letter all-depth-2 run.
    mutant = list(ds)
    mut_start = min(10_000, args.anchors // 2)
    mut_len = min(64, args.anchors - mut_start)
    mutant[mut_start : mut_start + mut_len] = [2] * mut_len
    mut_D = sum(mutant[mut_start : mut_start + mut_len])
    mutation_balance_holds = exact_c2_window_balance(mut_D, mut_len)
    if mutation_balance_holds:
        raise AssertionError("planted all-depth-2 run did not trip balance")

    theorem_a = theorem_a_census(
        args.orbit_seed_max, args.orbit_step_cap, args.orbit_n_max
    )
    if theorem_a["violations"]:
        raise AssertionError(f"Theorem A bounded violation: {theorem_a['violations']}")
    if theorem_a["nonvacuous_cases"] == 0:
        raise AssertionError("Theorem A census was vacuous")
    if theorem_a["tau_plus_one_sharpness_control"] is None:
        raise AssertionError("tau+1 sharpness mutation did not fire in bounds")

    x27, b27, repeat27 = orbit_prefix(27, args.orbit_step_cap)
    d27, g27 = parse_runs(b27)
    first_non_gap_one = next((i for i, g in enumerate(g27) if g != 1), None)
    control27_rejected = repeat27 is not None or first_non_gap_one is not None
    if not control27_rejected:
        raise AssertionError("x0=27 control unexpectedly met registered hypotheses")

    Hgamma = -gamma * (gamma.ln() / ln2) - (
        Decimal(1) - gamma
    ) * ((Decimal(1) - gamma).ln() / ln2)
    cap_rate = Hgamma / (Decimal(2) + gamma)
    cstar = (Decimal(2) + gamma) / Hgamma

    result = {
        "scope": {
            "anchors": args.anchors,
            "T_word_length": len(word),
            "complexity_lengths": complexity_lengths,
            "balance_lengths": balance_lengths,
            "balance_windows_exhaustive": True,
        },
        "constants_diagnostic_only": {
            "log2_3": str(lam),
            "gamma": str(gamma),
            "B_c2": str(B2),
            "binary_entropy_gamma": str(Hgamma),
            "cap_rate": str(cap_rate),
            "cstar": str(cstar),
        },
        "exact_band_failures": band_failures,
        "exact_balance_failures": balance_failures,
        "balance_rows": balance_rows,
        "complexity_rows": complexity_rows,
        "anchor_complexity_rows": anchor_complexities,
        "survey_fixture_exact_match_on_anchor_word": fixture_ok,
        "survey_fixture_stream_mislabeled_as_T_word": fixture_stream_mislabeled,
        "mutation_controls": {
            "all_depth2_run_start": mut_start,
            "all_depth2_run_length": mut_len,
            "balance_holds_after_mutation": mutation_balance_holds,
            "tau_plus_one_sharpness": theorem_a[
                "tau_plus_one_sharpness_control"
            ],
        },
        "theorem_A_bounded_census": theorem_a,
        "orbit_27_control": {
            "states_before_repeat_or_cap": len(x27),
            "repeat_index": repeat27,
            "first_non_gap_one_anchor": first_non_gap_one,
            "registered_hypotheses_reject_control": control27_rejected,
        },
        "verdict": "SURVIVED_PROBE",
        "limitations": [
            "Finite complexity measurements do not prove an asymptotic rate.",
            "The analytic balance-counting and growth-floor composition needs a proof audit.",
            "No positive realization of the greedy infinite word was assumed or constructed.",
        ],
    }
    args.output.write_text(json.dumps(result, indent=2) + "\n")

    print("BAND_ESCAPE_ENTROPY_PROBE PASS")
    print(
        f"anchors={args.anchors} T_letters={len(word)} "
        f"band_failures={len(band_failures)} balance_failures={len(balance_failures)}"
    )
    print("T_complexities=" + json.dumps(complexities, sort_keys=True))
    print("anchor_complexities=" + json.dumps(anchor_complexities, sort_keys=True))
    if fixture_ok is None:
        print(f"survey_fixture=unchecked (recorded at anchors={fixture_anchors})")
    print(f"survey_fixture_stream_mislabeled={fixture_stream_mislabeled}")
    print(
        f"Theorem_A_nonvacuous={theorem_a['nonvacuous_cases']} "
        f"violations={len(theorem_a['violations'])}"
    )
    print(
        "mutations: all-depth2 balance="
        f"{mutation_balance_holds}; tau+1="
        f"{theorem_a['tau_plus_one_sharpness_control']}"
    )
    print(
        f"x0=27: repeat_index={repeat27}, "
        f"first_non_gap_one={first_non_gap_one}"
    )
    print("verdict=SURVIVED_PROBE")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
