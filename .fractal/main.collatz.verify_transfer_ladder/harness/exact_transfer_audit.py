#!/usr/bin/env python3
"""Independent exact audit for transfer-ladder docket Lots 1 and 2.

This program deliberately does not import either frozen evidence tree.

The author's principal routes are forward giant-power comparisons, forward
hop lifting/orbit walking, and sequential affine composition.  This verifier
instead:

* decides the greedy word with certified rational interval bounds for
  logarithms (the atanh series, with an explicit rational remainder);
* composes the 6000-hop affine map by a balanced product tree;
* inverts its odd coefficient modulo a power of two by Newton--Hensel
  doubling, not Python's modular-inverse primitive; and
* solves the deepest cylinder once and reads every earlier cylinder by
  downward truncation of that one terminal residue.

Thus the verdict-bearing reproduction does not share the author's enumeration
direction or its main algorithmic primitives.  All arithmetic used for checks
is integer or fractions.Fraction arithmetic.  Decimal strings are rendered
from exact fractions without converting to binary floating point.
"""

from __future__ import annotations

import argparse
import json
import sys
from collections import Counter
from fractions import Fraction
from itertools import product
from pathlib import Path
from typing import Any

sys.set_int_max_str_digits(0)


def decimal(q: Fraction, places: int = 6) -> str:
    """Render a nonnegative Fraction by integer long division."""
    if q < 0:
        return "-" + decimal(-q, places)
    scale = 10**places
    rounded = (q.numerator * scale * 2 + q.denominator) // (2 * q.denominator)
    whole, tail = divmod(rounded, scale)
    return f"{whole}.{tail:0{places}d}"


def ln_unit_bounds(n: int, d: int, terms: int) -> tuple[Fraction, Fraction]:
    """Certified bounds for log(n/d), assuming 1 <= n/d <= 2.

    With y=(x-1)/(x+1), log(x)=2*sum y^(2k+1)/(2k+1).  The omitted positive
    tail is bounded geometrically after replacing every remaining denominator
    by the first omitted denominator.
    """
    assert d <= n <= 2 * d and terms > 0
    y = Fraction(n - d, n + d)
    y2 = y * y
    term = y
    partial = Fraction(0)
    for k in range(terms):
        partial += term / (2 * k + 1)
        term *= y2
    lower = 2 * partial
    remainder = 2 * term / ((2 * terms + 1) * (1 - y2))
    return lower, lower + remainder


def log2_int_bounds(n: int, terms: int) -> tuple[Fraction, Fraction]:
    assert n > 0
    exponent = n.bit_length() - 1
    unit_den = 1 << exponent
    num_lo, num_hi = ln_unit_bounds(n, unit_den, terms)
    den_lo, den_hi = ln_unit_bounds(2, 1, terms)
    return (
        Fraction(exponent) + num_lo / den_hi,
        Fraction(exponent) + num_hi / den_lo,
    )


def error_bounds(dsum: int, j: int, terms: int) -> tuple[Fraction, Fraction]:
    """Bounds for rho_j - 2 log_2(j+2)."""
    l3_lo, l3_hi = log2_int_bounds(3, terms)
    lj_lo, lj_hi = log2_int_bounds(j + 2, terms)
    return (
        dsum * l3_lo - (dsum + j) - 2 * lj_hi,
        dsum * l3_hi - (dsum + j) - 2 * lj_lo,
    )


def certified_depths(max_n: int) -> tuple[list[int], dict[str, Any]]:
    """Build d_0,...,d_max_n from certified log intervals."""
    depths: list[int] = []
    dsum = 0
    max_terms = 0
    band_indices = 0
    for j in range(max_n + 1):
        if j < 74:
            d = 2
        else:
            terms = 20
            while True:
                lo, hi = error_bounds(dsum, j, terms)
                if hi < 0:
                    d = 2
                    break
                if lo > 0:
                    d = 1
                    break
                terms += 8
                if terms > 100:
                    raise AssertionError(
                        f"certified decision failed to separate at j={j}"
                    )
            max_terms = max(max_terms, terms)
            if not (Fraction(-1) < lo and hi < Fraction(1)):
                raise AssertionError(
                    f"band failed at j={j}: interval=[{lo},{hi}]"
                )
            band_indices += 1
        depths.append(d)
        dsum += d
    return depths, {
        "band_first": 74,
        "band_last": max_n,
        "band_indices": band_indices,
        "max_atanh_terms": max_terms,
        "first_depth_one": depths.index(1),
    }


def reverse_greedy_failure(limit: int) -> int:
    """First band failure after reversing the post-crossing decision."""
    dsum = 0
    for j in range(limit + 1):
        if j >= 74:
            lo, hi = error_bounds(dsum, j, 24)
            if not (Fraction(-1) < lo and hi < Fraction(1)):
                return j
            if hi < 0:
                d = 1
            elif lo > 0:
                d = 2
            else:
                raise AssertionError(f"reverse decision ambiguous at j={j}")
        else:
            d = 2
        dsum += d
    raise AssertionError(f"reverse greedy did not fail by {limit}")


Triple = tuple[int, int, int]  # P,Q,C: Q*y=P*x+C


def combine(first: Triple, second: Triple) -> Triple:
    """Compose first, then second."""
    p1, q1, c1 = first
    p2, q2, c2 = second
    return p2 * p1, q2 * q1, p2 * c1 + c2 * q1


def balanced_composite(depths: list[int], hops: int) -> Triple:
    level: list[Triple] = [
        (3 ** depths[j], 1 << (1 + depths[j + 1]), 1)
        for j in range(hops)
    ]
    while len(level) > 1:
        level = [
            combine(level[i], level[i + 1])
            if i + 1 < len(level)
            else level[i]
            for i in range(0, len(level), 2)
        ]
    return level[0]


def inverse_odd_mod_power_two(odd: int, exponent: int) -> int:
    """Inverse modulo 2**exponent by Newton--Hensel bit doubling."""
    assert odd & 1 and exponent >= 1
    inv = 1
    bits = 1
    while bits < exponent:
        next_bits = min(2 * bits, exponent)
        inv = (inv * (2 - odd * inv)) & ((1 << next_bits) - 1)
        bits = next_bits
    return inv


def periodic_audit() -> dict[str, Any]:
    """Exhaust short periods and isolate the nonintegral contracting witness."""
    expanding = contracting = integral_cycles = nonintegral = 0
    for period in range(1, 4):
        for depths in product((1, 2, 3), repeat=period):
            for gaps in product((1, 2, 3), repeat=period):
                triples = [
                    (3 ** depths[j], 1 << (gaps[j] + depths[(j + 1) % period]),
                     (1 << gaps[j]) - 1)
                    for j in range(period)
                ]
                total = triples[0]
                for nxt in triples[1:]:
                    total = combine(total, nxt)
                p, q, c = total
                fixed = Fraction(c, q - p)
                if p > q:
                    assert fixed < 0
                    expanding += 1
                else:
                    assert fixed > 0
                    contracting += 1
                    if fixed.denominator == 1:
                        integral_cycles += 1
                    else:
                        nonintegral += 1
    witness = Fraction(3, 5)  # d=1,g=2: 8m'=3m+3
    assert witness == Fraction((1 << 2) - 1, (1 << 3) - 3)
    return {
        "periods_1_to_3_expanding": expanding,
        "periods_1_to_3_contracting": contracting,
        "contracting_integral_cycles": integral_cycles,
        "contracting_nonintegral_fixed_points": nonintegral,
        "falsifier_for_unqualified_contracting_are_cycles": {
            "depth": 1,
            "gap": 2,
            "period_map": "8*m_next = 3*m + 3",
            "fixed_point": "3/5",
        },
    }


def affine_square_exhaustion() -> dict[str, Any]:
    """Directly enumerate admissible r; do not solve with an inverse."""
    cases = 0
    zero_equivalences = 0
    for d in range(1, 5):
        p = 3**d
        for h in range(1, 8):
            q = 1 << h
            delta = q - p
            if delta == 0:
                continue
            modulus = abs(delta)
            for c in range(1, 13):
                for sigma in (-1, 1):
                    for r in range(-2 * q, 2 * q + 1):
                        numerator = p * r + sigma * c
                        if numerator % q:
                            continue
                        s = numerator // q
                        assert sigma * c == q * (s - r) + delta * r
                        assert (delta != 0)
                        assert (c % modulus == 0) == ((s - r) % modulus == 0)
                        # The residue does not change under either signed lift.
                        for lift in (-3, -1, 2, 5):
                            assert (
                                (s + lift * p) - (r + lift * q) - (s - r)
                            ) % modulus == 0
                        cases += 1
                        zero_equivalences += 1
    # The pinned mutation witness.
    p, q, c, r, s = 9, 4, 5, 3, 8
    correct = q * (s - r) + (q - p) * r
    reversed_sign = q * (s - r) - (q - p) * r
    assert correct == c and reversed_sign == 35
    return {
        "directly_enumerated_admissible_squares": cases,
        "zero_equivalences": zero_equivalences,
        "reverse_delta_sign_falsifier": {
            "P": p,
            "Q": q,
            "C": c,
            "r": r,
            "s": s,
            "correct_rhs": correct,
            "mutant_rhs": reversed_sign,
        },
    }


def g0_exhaustion() -> dict[str, int]:
    checks = 0
    for odd_steps in range(1, 6):
        p = 3**odd_steps
        for total_steps in range(odd_steps + 1, 12):
            q = 1 << total_steps
            delta = q - p
            if delta <= 0:
                continue
            q_inv = pow(q, -1, delta)
            for s in range(-200, 201):
                integral_fixed = s % delta == 0
                residue_zero = (s * q_inv) % delta == 0
                assert integral_fixed == residue_zero
                checks += 1
    return {"G0_divisibility_iff_residue_zero_checks": checks}


def tower_audit(depths: list[int], max_n: int) -> dict[str, Any]:
    """One deepest solve, then a reverse/downward read of the whole tower."""
    terminal_p, terminal_q, terminal_c = balanced_composite(depths, max_n)
    modulus_exponent = terminal_q.bit_length()  # 2Q=2**(H+1)
    inv = inverse_odd_mod_power_two(terminal_p, modulus_exponent)
    terminal_modulus = 2 * terminal_q
    assert terminal_p * inv % terminal_modulus == 1
    terminal_r = ((terminal_q - terminal_c) * inv) % terminal_modulus
    assert terminal_r & 1

    p = q = 1
    c = 0
    previous_r = 1
    previous_q = 1
    digit_counts: dict[int, Counter[int]] = {4: Counter(), 8: Counter()}
    bins: Counter[str] = Counter()
    high_lifts = 0
    all_ones: list[int] = []
    branch_two: list[int] = []
    conductor_small: list[int] = []
    stalls: list[int] = []
    sample_r: dict[int, int] = {}
    min_ratio: tuple[int, int, int] | None = None
    terminal_row: dict[str, int] = {}
    coset_samples: list[dict[str, Any]] = []

    for n in range(1, max_n + 1):
        j = n - 1
        c = 3 ** depths[j] * c + q
        p *= 3 ** depths[j]
        q <<= 1 + depths[j + 1]

        # Downward truncation of the single terminal residue.
        r = terminal_r % (2 * q)
        rbar = terminal_r % q
        assert (p * r + c) % q == 0
        endpoint = (p * r + c) // q
        assert endpoint & 1

        if r == previous_r:
            stalls.append(n)
        if n in (74, 75, 76):
            sample_r[n] = r

        if n >= 74:
            digit = (r - previous_r) // (2 * previous_q)
            alphabet = 1 << (1 + depths[n])
            assert 0 <= digit < alphabet
            digit_counts[alphabet][digit] += 1

            delta = p - q
            assert delta > 0
            a_numerator = delta * rbar + c
            assert a_numerator % q == 0
            a = a_numerator // q
            assert 0 < a < 2 * delta
            z = a if a < delta else a - delta
            assert q * z % delta == c % delta
            assert (a >= delta) == (c >= delta * (q - rbar))

            if rbar == q - 1:
                all_ones.append(n)
            if a >= delta:
                branch_two.append(n)
            if z <= (n + 2) ** 10:
                conductor_small.append(n)
            if r >= q:
                high_lifts += 1

            if 2 * rbar >= q:
                bins["rbar_ge_1/2"] += 1
            elif 4 * rbar >= q:
                bins["1/4_le_rbar_lt_1/2"] += 1
            elif 8 * rbar >= q:
                bins["1/8_le_rbar_lt_1/4"] += 1
            else:
                bins["rbar_lt_1/8"] += 1

            if min_ratio is None or rbar * min_ratio[2] < min_ratio[1] * q:
                min_ratio = (n, rbar, q)

            # The sandwich and parity/single-datum selectors.
            assert (
                (Fraction(1, 2) - Fraction(1, (n + 2) ** 2)) * rbar
                <= Fraction(z, (n + 2) ** 2)
                <= 4 * (rbar + Fraction(c, p))
            )
            assert (r == rbar) == ((a + rbar) & 1 == 1)
            binds = endpoint < p
            assert binds == (r < q)

            if n in (74, 75, 100, 500, 1000, max_n):
                b = c * pow(q, -1, p) % p
                lifted_endpoint = (p * (r + 2 * q) + c) // q
                assert lifted_endpoint - endpoint == 2 * p
                if binds:
                    assert endpoint == b
                coset_samples.append(
                    {
                        "N": n,
                        "binds": binds,
                        "endpoint_lift_difference": 2 * p,
                    }
                )

            if n == max_n:
                terminal_row = {
                    "Delta_bits": delta.bit_length(),
                    "z_bits": z.bit_length(),
                    "r_bits": r.bit_length(),
                    "Q_bits": q.bit_length(),
                }

        previous_r, previous_q = r, q

    assert (p, q, c) == (terminal_p, terminal_q, terminal_c)
    assert sample_r[75] == sample_r[76]
    assert all_ones == [74] or all_ones == list(range(1, 75))
    # Our scan starts recording all-ones only at N=74.
    assert all_ones == [74]
    assert branch_two == []
    assert conductor_small == []

    chi: dict[str, str] = {}
    for alphabet, counts in digit_counts.items():
        total = sum(counts.values())
        assert set(counts) == set(range(alphabet))
        value = sum(
            Fraction((alphabet * counts[digit] - total) ** 2, alphabet * total)
            for digit in range(alphabet)
        )
        chi[str(alphabet)] = str(value)

    zero_digits = sum(counts[0] for counts in digit_counts.values())
    expected_zero = sum(
        Fraction(sum(counts.values()), alphabet)
        for alphabet, counts in digit_counts.items()
    )
    zero_relative_error = Fraction(zero_digits, 1) / expected_zero - 1

    assert min_ratio is not None
    min_n, min_rbar, min_q = min_ratio
    min_bracket = {
        "N": min_n,
        "rbar_bits": min_rbar.bit_length(),
        "Q_bits": min_q.bit_length(),
        "greater_than_2^-14": (1 << 14) * min_rbar > min_q,
        "less_than_2^-13": (1 << 13) * min_rbar < min_q,
    }
    assert all(min_bracket[k] for k in ("greater_than_2^-14", "less_than_2^-13"))

    return {
        "terminal_global_solve": {
            "method": "balanced affine product + Newton-Hensel inverse",
            "N": max_n,
            **terminal_row,
        },
        "lot1_seed_floor": {
            "r_6000_bits": terminal_r.bit_length(),
            "r_74": str(sample_r[74]),
            "r_75": str(sample_r[75]),
            "r_76": str(sample_r[76]),
            "strict_raise_falsifier": {
                "input_prefix_extension": "N=75 to N=76",
                "r_75_equals_r_76": sample_r[75] == sample_r[76],
                "common_exact_value": str(sample_r[75]),
            },
            "stall_indices_first_ten": stalls[:10],
            "stall_count_through_6000": len(stalls),
        },
        "lot2_measurements": {
            "indices_74_through_6000": max_n - 73,
            "digit_counts_alphabet_8": dict(sorted(digit_counts[8].items())),
            "digit_counts_alphabet_4": dict(sorted(digit_counts[4].items())),
            "chi_square_alphabet_8_exact": chi["8"],
            "chi_square_alphabet_8_decimal": decimal(Fraction(chi["8"]), 4),
            "chi_square_alphabet_4_exact": chi["4"],
            "chi_square_alphabet_4_decimal": decimal(Fraction(chi["4"]), 4),
            "zero_digits": zero_digits,
            "expected_zero_digits": str(expected_zero),
            "zero_relative_error_exact": str(zero_relative_error),
            "high_lifts": high_lifts,
            "rbar_bins": dict(bins),
            "minimum_rbar_over_Q_bracket": min_bracket,
            "thin_branch_indices": branch_two,
            "small_conductor_indices": conductor_small,
        },
        "coset_samples": coset_samples,
    }


def run(max_n: int) -> dict[str, Any]:
    depths, band = certified_depths(max_n)
    reverse_failure = reverse_greedy_failure(200)
    assert reverse_failure == 81
    assert depths[74] == 1
    score_table = {
        f"{d},{dn}": {"score_drop": 5 * d + 2 - 3 * dn, "Q": 3 * dn - 2}
        for d in (1, 2)
        for dn in (1, 2)
    }
    assert min(row["score_drop"] for row in score_table.values()) == 1
    assert {row["Q"] for row in score_table.values()} == {1, 4}

    tower = tower_audit(depths, max_n)
    result = {
        "arithmetic": "integers and Fraction; no binary float in checks",
        "disjointness": {
            "author": (
                "forward power comparisons; forward hop lifting/orbit walks; "
                "sequential affine composition"
            ),
            "verifier": (
                "certified rational logarithm intervals; balanced product tree; "
                "Newton-Hensel inversion; one terminal solve read downward"
            ),
        },
        "lot1": {
            "band": {
                **band,
                "reverse_greedy_first_failure": reverse_failure,
                "score_table": score_table,
            },
            "periodic": periodic_audit(),
            "tower": tower["lot1_seed_floor"],
        },
        "lot2": {
            "affine_square": affine_square_exhaustion(),
            "g0": g0_exhaustion(),
            "tower": {
                "terminal": tower["terminal_global_solve"],
                "measurements": tower["lot2_measurements"],
                "coset_samples": tower["coset_samples"],
            },
            "explicit_fences": {
                "twin_17_cycle": {
                    "P": 3**7,
                    "Q": 2**11,
                    "Q_minus_P": (2**11 - 3**7),
                    "C": 17 * 139,
                    "fixed_point": 17,
                },
                "all_depth_one": {
                    "recurrence": "4*m_next=3*m+1",
                    "seed_floor": 1,
                },
            },
        },
    }
    return result


def inject_failure(name: str, report: dict[str, Any]) -> None:
    if name == "band":
        actual = report["lot1"]["band"]["reverse_greedy_first_failure"]
        assert actual is None, (
            "injected reverse-greedy claim failed on exact input j=81; "
            f"actual first failure={actual}"
        )
    if name == "cylinder":
        actual = report["lot1"]["tower"]["r_6000_bits"]
        assert actual == 16299, (
            "injected one-bit-shifted cylinder failed at N=6000; "
            f"actual r_6000 bit length={actual}"
        )
    if name == "affine":
        witness = report["lot2"]["affine_square"]["reverse_delta_sign_falsifier"]
        assert witness["mutant_rhs"] == witness["C"], (
            "injected reversed-delta affine square failed on "
            "(P,Q,C,r,s)=(9,4,5,3,8): mutant RHS=35"
        )
    if name == "branch":
        thin = report["lot2"]["tower"]["measurements"]["thin_branch_indices"]
        assert thin == [75], (
            "injected rbar_75=Q_75-1 claim failed on exact input N=75; "
            "thin-branch index list is empty"
        )
    raise AssertionError(f"unknown injected failure: {name}")


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--max-n", type=int, default=6000)
    parser.add_argument("--output", type=Path)
    parser.add_argument(
        "--inject-failure", choices=("band", "cylinder", "affine", "branch")
    )
    args = parser.parse_args()
    if args.max_n != 6000:
        raise SystemExit("the filed reproduction is fixed at --max-n 6000")
    report = run(args.max_n)
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(json.dumps(report, indent=2, sort_keys=True) + "\n")
    if args.inject_failure:
        inject_failure(args.inject_failure, report)

    lot1 = report["lot1"]
    lot2 = report["lot2"]
    measurements = lot2["tower"]["measurements"]
    strict = lot1["tower"]["strict_raise_falsifier"]
    print("DISJOINT EXACT TRANSFER AUDIT")
    print(
        "LOT 1 CORE PASS: certified-log band indices "
        f"{lot1['band']['band_indices']}; reverse mutation fails at "
        f"j={lot1['band']['reverse_greedy_first_failure']}; "
        f"r_6000 bits={lot1['tower']['r_6000_bits']}"
    )
    print(
        "LOT 1 DEFECT EXHIBITED: strict per-prefix rise fails at "
        f"{strict['input_prefix_extension']}; "
        f"r_75=r_76={strict['common_exact_value']}"
    )
    periodic = lot1["periodic"][
        "falsifier_for_unqualified_contracting_are_cycles"
    ]
    print(
        "LOT 1 OUTPUT DEFECT EXHIBITED: contracting period "
        f"(d,g)=({periodic['depth']},{periodic['gap']}) has fixed point "
        f"{periodic['fixed_point']}, not an integer cycle"
    )
    print(
        "LOT 2 CORE PASS: direct affine squares "
        f"{lot2['affine_square']['directly_enumerated_admissible_squares']}; "
        f"high lifts={measurements['high_lifts']}/5927; "
        f"digit totals 8:{sum(measurements['digit_counts_alphabet_8'].values())} "
        f"4:{sum(measurements['digit_counts_alphabet_4'].values())}; "
        f"zero digits={measurements['zero_digits']}"
    )
    print(
        "LOT 2 TERMINAL PASS: Delta/z/r bits="
        f"{lot2['tower']['terminal']['Delta_bits']}/"
        f"{lot2['tower']['terminal']['z_bits']}/"
        f"{lot2['tower']['terminal']['r_bits']}; "
        f"thin branches={measurements['thin_branch_indices']}; "
        f"small conductors={measurements['small_conductor_indices']}"
    )
    print(f"wrote {args.output}" if args.output else "no JSON output requested")
    print("ALL INDEPENDENT CHECKS PASSED")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
