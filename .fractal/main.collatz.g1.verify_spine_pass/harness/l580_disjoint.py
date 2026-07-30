#!/usr/bin/env python3
"""Independent exact-arithmetic attack on L580's finite algebraic spine.

This generator is exponent-word first.  It exhausts bounded words
    (d_0,g_0,d_1,...,g_{W-1},d_W)
and bounded odd source mantissas, then solves THEOREM U forward for each
successive mantissa.  This is disjoint from the claim author's raw shortcut-T
orbit harvesting and from the delivered keeper's endpoint-first backward
generation.

The finite search cannot prove Evertse's theorem or the resulting infinite
finiteness statements.  It can falsify the bridge identity, place support,
nondegeneracy, projective word recovery, or the anchor conventions.
"""

from __future__ import annotations

import argparse
import itertools
import json
import math
from fractions import Fraction
from pathlib import Path
from typing import Any, Iterable


def v2(n: int) -> int:
    if n <= 0:
        raise ValueError(f"v2 requires a positive integer, got {n}")
    return (n & -n).bit_length() - 1


def prime_divisors(n: int) -> set[int]:
    n = abs(n)
    if n == 0:
        raise ValueError("zero is not an S-unit")
    ans: set[int] = set()
    divisor = 2
    while divisor * divisor <= n:
        if n % divisor == 0:
            ans.add(divisor)
            while n % divisor == 0:
                n //= divisor
        divisor = 3 if divisor == 2 else divisor + 2
    if n > 1:
        ans.add(n)
    return ans


def exponent_word(ds: tuple[int, ...], gs: tuple[int, ...]) -> tuple[int, ...]:
    ans: list[int] = [ds[0]]
    for index, gap in enumerate(gs):
        ans.extend((gap, ds[index + 1]))
    return tuple(ans)


def candidate_words(
    width: int, d_max: int, g_max: int
) -> Iterable[tuple[tuple[int, ...], tuple[int, ...]]]:
    """Enumerate the whole bounded exponent box before choosing mantissas."""
    for ds in itertools.product(range(1, d_max + 1), repeat=width + 1):
        for gs in itertools.product(range(1, g_max + 1), repeat=width):
            yield ds, gs


def solve_mantissas_forward(
    ds: tuple[int, ...], gs: tuple[int, ...], source_m: int
) -> tuple[int, ...] | None:
    """Solve U successively; reject any nonpositive/nonintegral/nonodd target."""
    ms = [source_m]
    for index, gap in enumerate(gs):
        numerator = (
            pow(3, ds[index]) * ms[-1] + (pow(2, gap) - 1)
        )
        denominator = pow(2, gap + ds[index + 1])
        if numerator % denominator:
            return None
        target = numerator // denominator
        if target <= 0 or target % 2 == 0:
            return None
        ms.append(target)
    return tuple(ms)


def cumulative_arrays(
    ds: tuple[int, ...], gs: tuple[int, ...]
) -> tuple[list[int], list[int]]:
    width = len(gs)
    a_prefix = [0]
    for index, gap in enumerate(gs):
        a_prefix.append(a_prefix[-1] + gap + ds[index + 1])
    d_suffix = [sum(ds[index:width]) for index in range(width + 1)]
    return a_prefix, d_suffix


def bridge_coordinates(
    ds: tuple[int, ...], gs: tuple[int, ...], ms: tuple[int, ...]
) -> dict[str, Any]:
    width = len(gs)
    a_prefix, d_suffix = cumulative_arrays(ds, gs)
    positives = [
        pow(2, a_prefix[index]) * pow(3, d_suffix[index + 1])
        for index in range(width)
    ]
    negatives = [
        pow(2, a_prefix[index] + gs[index])
        * pow(3, d_suffix[index + 1])
        for index in range(width)
    ]
    terminal = ms[-1] * pow(2, a_prefix[-1])
    initial = ms[0] * pow(3, d_suffix[0])
    signed = [terminal, *positives, -initial, *(-n for n in negatives)]
    return {
        "A": a_prefix,
        "D": d_suffix,
        "P": positives,
        "N": negatives,
        "terminal": terminal,
        "initial": initial,
        "signed": signed,
    }


def proper_zero_subsum(terms: list[int]) -> tuple[int, ...] | None:
    """Exhaust every proper nonempty coordinate subset."""
    full_mask = (1 << len(terms)) - 1
    for mask in range(1, full_mask):
        if sum(term for i, term in enumerate(terms) if mask >> i & 1) == 0:
            return tuple(i for i in range(len(terms)) if mask >> i & 1)
    return None


def prime_power_exponent(value: Fraction, prime: int) -> int:
    if value <= 0:
        raise ValueError("prime-power ratio must be positive")
    numerator, denominator = value.numerator, value.denominator
    exponent = 0
    while numerator % prime == 0:
        numerator //= prime
        exponent += 1
    while denominator % prime == 0:
        denominator //= prime
        exponent -= 1
    if numerator != 1 or denominator != 1:
        raise ValueError(f"{value} is not a power of {prime}")
    return exponent


def recover_word(
    coordinates: dict[str, Any], source_m: int, target_m: int
) -> tuple[int, ...]:
    positives: list[int] = coordinates["P"]
    negatives: list[int] = coordinates["N"]
    gaps = [
        prime_power_exponent(Fraction(n, p), 2)
        for p, n in zip(positives, negatives)
    ]
    middle_depths: list[int] = []
    for left_negative, next_positive in zip(negatives, positives[1:]):
        ratio = Fraction(next_positive, left_negative)
        numerator_power = prime_power_exponent(
            Fraction(ratio.numerator, 1), 2
        )
        denominator_power = prime_power_exponent(
            Fraction(ratio.denominator, 1), 3
        )
        if numerator_power != denominator_power:
            raise ValueError(f"middle depth ratio mismatch: {ratio}")
        middle_depths.append(numerator_power)
    d0 = prime_power_exponent(
        Fraction(coordinates["initial"], source_m * positives[0]), 3
    )
    d_last = prime_power_exponent(
        Fraction(coordinates["terminal"], target_m * negatives[-1]), 2
    )
    ds = [d0, *middle_depths, d_last]
    return exponent_word(tuple(ds), tuple(gaps))


def normalized_projective(terms: list[int]) -> tuple[int, ...]:
    common = 0
    for term in terms:
        common = math.gcd(common, abs(term))
    if common == 0:
        raise ValueError("zero projective tuple")
    return tuple(term // common for term in terms)


def first_anchor_hops(seed: int, count: int) -> list[dict[str, int]]:
    """Compute anchor blocks directly from v2 and the block endpoint."""
    x = seed
    rows: list[dict[str, int]] = []
    for _ in range(count):
        depth = v2(x + 1)
        mantissa = (x + 1) // pow(2, depth)
        block_exit = pow(3, depth) * mantissa - 1
        gap = v2(block_exit)
        target_x = block_exit // pow(2, gap)
        target_depth = v2(target_x + 1)
        target_mantissa = (target_x + 1) // pow(2, target_depth)
        left = target_mantissa * pow(2, target_depth + gap)
        right = pow(3, depth) * mantissa + (pow(2, gap) - 1)
        if left != right:
            raise AssertionError((seed, x, left, right))
        rows.append(
            {
                "x": x,
                "d": depth,
                "m": mantissa,
                "g": gap,
                "next_x": target_x,
            }
        )
        x = target_x
    return rows


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser()
    parser.add_argument("--source-m-max", type=int, default=127)
    parser.add_argument("--d-max", type=int, default=3)
    parser.add_argument("--g-max", type=int, default=3)
    parser.add_argument("--bridge-w-max", type=int, default=3)
    parser.add_argument("--saturation-hops", type=int, default=8)
    parser.add_argument("--output", type=Path, required=True)
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    if not (1 <= args.source_m_max <= 100_000 and args.source_m_max % 2 == 1):
        raise ValueError("--source-m-max must be odd and in [1,100000]")
    if not (1 <= args.d_max <= 8 and 1 <= args.g_max <= 8):
        raise ValueError("--d-max and --g-max must lie in [1,8]")
    if not (1 <= args.bridge_w_max <= 4):
        raise ValueError("--bridge-w-max must lie in [1,4]")
    if not (1 <= args.saturation_hops <= 64):
        raise ValueError("--saturation-hops must lie in [1,64]")

    failures: list[dict[str, Any]] = []
    generated = 0
    retained = 0
    hop_checks = 0
    subset_checks = 0
    place_checks = 0
    projective: dict[
        tuple[int, int, int, tuple[int, ...]], tuple[int, ...]
    ] = {}
    widths: dict[str, dict[str, int]] = {}
    mutations: dict[str, Any] = {}

    for width in range(1, args.bridge_w_max + 1):
        width_generated = 0
        width_retained = 0
        for ds, gs in candidate_words(width, args.d_max, args.g_max):
            for source_m in range(1, args.source_m_max + 1, 2):
                generated += 1
                width_generated += 1
                ms = solve_mantissas_forward(ds, gs, source_m)
                if ms is None:
                    continue
                retained += 1
                width_retained += 1
                word = exponent_word(ds, gs)

                for index, gap in enumerate(gs):
                    left = ms[index + 1] * pow(
                        2, gap + ds[index + 1]
                    )
                    right = (
                        pow(3, ds[index]) * ms[index]
                        + pow(2, gap)
                        - 1
                    )
                    exact_gap = v2(pow(3, ds[index]) * ms[index] - 1)
                    hop_checks += 1
                    if left != right or exact_gap != gap:
                        failures.append(
                            {
                                "check": "hop",
                                "word": word,
                                "mantissas": ms,
                                "index": index,
                                "left": left,
                                "right": right,
                                "exact_gap": exact_gap,
                            }
                        )
                    hop_terms = [
                        pow(3, ds[index]) * ms[index],
                        pow(2, gap),
                        -ms[index + 1]
                        * pow(2, gap + ds[index + 1]),
                        -1,
                    ]
                    hop_zero = proper_zero_subsum(hop_terms)
                    subset_checks += 1
                    if sum(hop_terms) or hop_zero is not None:
                        failures.append(
                            {
                                "check": "hop_nondegeneracy",
                                "word": word,
                                "index": index,
                                "terms": hop_terms,
                                "zero_subset": hop_zero,
                            }
                        )
                    allowed = (
                        {2, 3}
                        | prime_divisors(ms[index])
                        | prime_divisors(ms[index + 1])
                    )
                    place_checks += 1
                    if any(
                        not prime_divisors(term) <= allowed
                        for term in hop_terms
                    ):
                        failures.append(
                            {
                                "check": "hop_place_support",
                                "word": word,
                                "index": index,
                                "allowed": sorted(allowed),
                            }
                        )
                    if "reverse_mersenne_carry" not in mutations:
                        reverse_right = (
                            pow(3, ds[index]) * ms[index]
                            - (pow(2, gap) - 1)
                        )
                        if left != reverse_right:
                            mutations["reverse_mersenne_carry"] = {
                                "word": word,
                                "mantissas": ms,
                                "index": index,
                                "left": left,
                                "mutated_right": reverse_right,
                            }

                coordinates = bridge_coordinates(ds, gs, ms)
                terms: list[int] = coordinates["signed"]
                zero_subset = proper_zero_subsum(terms)
                subset_checks += 1
                if sum(terms) != 0 or zero_subset is not None:
                    failures.append(
                        {
                            "check": "bridge_nondegeneracy",
                            "word": word,
                            "mantissas": ms,
                            "sum": sum(terms),
                            "zero_subset": zero_subset,
                        }
                    )
                odd_positions = [
                    index for index, term in enumerate(terms) if term % 2
                ]
                if len(odd_positions) != 2:
                    failures.append(
                        {
                            "check": "two_odd_terms",
                            "word": word,
                            "odd_positions": odd_positions,
                        }
                    )
                ladder: list[int] = []
                for index, gap in enumerate(gs):
                    ladder.extend(
                        (
                            coordinates["A"][index] + gap,
                            coordinates["A"][index + 1],
                        )
                    )
                if any(a >= b for a, b in zip(ladder, ladder[1:])):
                    failures.append(
                        {
                            "check": "valuation_ladder",
                            "word": word,
                            "ladder": ladder,
                        }
                    )
                allowed_bridge = (
                    {2, 3}
                    | prime_divisors(ms[0])
                    | prime_divisors(ms[-1])
                )
                place_checks += 1
                if any(
                    not prime_divisors(term) <= allowed_bridge
                    for term in terms
                ):
                    failures.append(
                        {
                            "check": "bridge_place_support",
                            "word": word,
                            "allowed": sorted(allowed_bridge),
                        }
                    )
                try:
                    recovered = recover_word(coordinates, ms[0], ms[-1])
                except ValueError as error:
                    failures.append(
                        {
                            "check": "word_recovery_exception",
                            "word": word,
                            "error": str(error),
                        }
                    )
                else:
                    if recovered != word:
                        failures.append(
                            {
                                "check": "word_recovery",
                                "word": word,
                                "recovered": recovered,
                            }
                        )
                key = (
                    width,
                    ms[0],
                    ms[-1],
                    normalized_projective(terms),
                )
                prior = projective.get(key)
                if prior is not None and prior != word:
                    failures.append(
                        {
                            "check": "projective_collision",
                            "one": prior,
                            "two": word,
                        }
                    )
                projective[key] = word

                if width >= 2 and "drop_depth_from_ladder" not in mutations:
                    true_next = coordinates["A"][1]
                    mutated_next = gs[0]
                    if true_next > mutated_next:
                        mutations["drop_depth_from_ladder"] = {
                            "word": word,
                            "true_A1": true_next,
                            "mutated_A1": mutated_next,
                        }
                endpoint_primes = (
                    prime_divisors(ms[0]) | prime_divisors(ms[-1])
                ) - {2, 3}
                if (
                    endpoint_primes
                    and "omit_endpoint_primes" not in mutations
                ):
                    offending = next(
                        term
                        for term in terms
                        if not prime_divisors(term) <= {2, 3}
                    )
                    mutations["omit_endpoint_primes"] = {
                        "word": word,
                        "mantissas": ms,
                        "omitted_primes": sorted(endpoint_primes),
                        "offending_term": offending,
                    }
                if width >= 2 and "permute_labeled_coordinates" not in mutations:
                    altered = dict(coordinates)
                    altered["P"] = list(coordinates["P"])
                    altered["P"][0], altered["P"][1] = (
                        altered["P"][1],
                        altered["P"][0],
                    )
                    try:
                        changed_word = recover_word(altered, ms[0], ms[-1])
                    except ValueError:
                        changed_word = None
                    if changed_word != word:
                        mutations["permute_labeled_coordinates"] = {
                            "word": word,
                            "mutated_recovery": changed_word,
                        }
        widths[f"W{width}"] = {
            "candidate_source_word_pairs": width_generated,
            "integral_odd_chains": width_retained,
        }

    degenerate = [1, 2, -2, -1]
    mutations["drop_positive_depth"] = {
        "terms": degenerate,
        "zero_subset": proper_zero_subsum(degenerate),
        "interpretation": "d=d'=0,m=m'=1,g=1",
    }

    saturation: list[dict[str, int]] = []
    for exponent in (32, 64, 128, 256):
        for delta in (1, 3, 5):
            seed = pow(2, exponent) - delta
            rows = first_anchor_hops(seed, args.saturation_hops)
            saturation.append(
                {
                    "N": exponent,
                    "delta": delta,
                    "seed": seed,
                    "first_depth": rows[0]["d"],
                    "hops_checked": len(rows),
                }
            )
    skeleton_seed = pow(2, 32) - 1
    mutations["anchor_minus_one"] = {
        "seed": skeleton_seed,
        "true_v2_x_plus_1": v2(skeleton_seed + 1),
        "mutated_v2_x_minus_1": v2(skeleton_seed - 1),
    }

    required_mutations = {
        "reverse_mersenne_carry",
        "drop_depth_from_ladder",
        "omit_endpoint_primes",
        "permute_labeled_coordinates",
        "drop_positive_depth",
        "anchor_minus_one",
    }
    if required_mutations - mutations.keys():
        failures.append(
            {
                "check": "mutation_coverage",
                "missing": sorted(required_mutations - mutations.keys()),
            }
        )

    result = {
        "bounds": vars(args) | {"output": str(args.output)},
        "arithmetic": "Python integers and Fraction only",
        "generation": (
            "exhaust bounded exponent words, then solve mantissas forward"
        ),
        "widths": widths,
        "candidate_source_word_pairs": generated,
        "integral_odd_chains": retained,
        "hop_checks": hop_checks,
        "proper_subsum_scans": subset_checks,
        "place_support_checks": place_checks,
        "distinct_labeled_projective_tuples": len(projective),
        "saturation": saturation,
        "mutation_failing_inputs": mutations,
        "failures": failures,
        "all_pass": not failures,
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2, default=str) + "\n")

    print("generation:", result["generation"])
    print("widths:", json.dumps(widths, sort_keys=True))
    print("candidate_source_word_pairs:", generated)
    print("integral_odd_chains:", retained)
    print("hop_checks:", hop_checks)
    print("proper_subsum_scans:", subset_checks)
    print("place_support_checks:", place_checks)
    print("distinct_labeled_projective_tuples:", len(projective))
    for row in saturation:
        print(
            "saturation "
            f"N={row['N']} delta={row['delta']} "
            f"first_depth={row['first_depth']} "
            f"hops_checked={row['hops_checked']}"
        )
    for name, witness in sorted(mutations.items()):
        print(f"mutation_failing_input {name}: {witness}")
    print("PASS finite L580 algebraic spine" if not failures else failures)
    return 0 if not failures else 1


if __name__ == "__main__":
    raise SystemExit(main())
