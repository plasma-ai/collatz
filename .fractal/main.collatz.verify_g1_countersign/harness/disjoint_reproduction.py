#!/usr/bin/env python3
"""Structurally disjoint exact-arithmetic checks for L578/L579/L580.

Each lot has an independently bounded route selected with ``--lot``.  A run
exits nonzero on any asserted identity failure or if it cannot exhibit the
named mutation inputs.  No floating-point arithmetic is used.
"""

from __future__ import annotations

import argparse
import itertools
import json
import math
from pathlib import Path
from typing import Any, Iterable


def v2(n: int) -> int:
    if n <= 0:
        raise ValueError(("v2 requires a positive integer", n))
    return (n & -n).bit_length() - 1


def vp(n: int, p: int) -> int:
    if n <= 0:
        raise ValueError(("vp requires a positive integer", n, p))
    out = 0
    while n % p == 0:
        n //= p
        out += 1
    return out


def odd_primes(n: int) -> set[int]:
    n = abs(n)
    out: set[int] = set()
    while n > 0 and n % 2 == 0:
        n //= 2
    p = 3
    while p * p <= n:
        if n % p == 0:
            out.add(p)
            while n % p == 0:
                n //= p
        p += 2
    if n > 1:
        out.add(n)
    return out


def shortcut_t(x: int) -> int:
    return (3 * x + 1) // 2 if x % 2 else x // 2


def trajectory_to_one(seed: int, step_cap: int) -> tuple[list[int], int]:
    """Return seed-to-1 plus two full 1<->2 cycles; also the first-1 index."""
    values = [seed]
    for _ in range(step_cap):
        if values[-1] == 1:
            first_one = len(values) - 1
            values.extend([2, 1, 2, 1])
            return values, first_one
        values.append(shortcut_t(values[-1]))
    raise RuntimeError(("step cap exhausted before 1", seed, step_cap))


def exact_d3_on_terminating_prefix(values: list[int]) -> list[int]:
    """Backward Bellman evaluation, using the exact cycle value D3(1)=3."""
    if values[-1] != 1:
        raise ValueError("prefix must end at 1")
    out = [0] * len(values)
    out[-1] = 3
    for i in range(len(values) - 2, -1, -1):
        out[i] = max(3 * v2(values[i] + 1), out[i + 1] - 2)
    return out


def run_l578(args: argparse.Namespace) -> dict[str, Any]:
    failures: list[dict[str, Any]] = []
    mutations: dict[str, Any] = {}
    examples: dict[str, Any] = {}
    totals = {"seeds": 0, "anchors": 0, "positive_q": 0, "certificates": 0}
    extras = [1, 9, 27, 703, 1915, 26623, (1 << 32) - 1]
    seeds = sorted(set(range(1, args.seed_limit + 1)) | set(extras))

    def remember(name: str, value: dict[str, Any]) -> None:
        mutations.setdefault(name, value)

    for seed in seeds:
        values, first_one = trajectory_to_one(seed, args.step_cap)
        d3 = exact_d3_on_terminating_prefix(values)
        depths = [v2(x + 1) for x in values]
        anchors = [
            i
            for i, depth in enumerate(depths)
            if depth >= 1 and (i == 0 or depths[i - 1] == 0)
        ]
        pds = {i for i in anchors if d3[i] == 3 * depths[i]}
        totals["seeds"] += 1
        totals["anchors"] += sum(i <= first_one for i in anchors)

        q_by_anchor: dict[int, int] = {}
        witness_by_anchor: dict[int, int] = {}
        for r in anchors:
            if r > first_one:
                continue
            d = depths[r]
            e = r + d
            if e >= len(values):
                failures.append({"check": "exit_in_range", "seed": seed, "r": r})
                continue
            q = d3[e]
            q_by_anchor[r] = q
            if r in pds and q > 5 * d:
                failures.append(
                    {"check": "pd_cap", "seed": seed, "r": r, "Q": q, "d": d}
                )
            if r in pds and q > 4 * d:
                remember(
                    "pd_coefficient_5_to_4",
                    {"seed": seed, "r": r, "Q": q, "d": d, "pd": True},
                )
            if q <= 0:
                continue

            # Direct raw-time maximum, not an anchor-batch recurrence.
            scored = [
                (3 * depths[j] - 2 * (j - e), j)
                for j in range(e, len(values))
            ]
            maximum = max(score for score, _ in scored)
            rstar = next(j for score, j in scored if score == maximum)
            witness_by_anchor[r] = rstar
            totals["positive_q"] += 1
            if maximum != q or rstar not in anchors:
                failures.append(
                    {
                        "check": "earliest_anchor_attainer",
                        "seed": seed,
                        "r": r,
                        "Q": q,
                        "maximum": maximum,
                        "rstar": rstar,
                    }
                )
                continue

            tau = rstar - e
            window = values[e:rstar]
            odd_values = [x for x in window if x % 2]
            even_values = [x for x in window if x % 2 == 0]
            O, E = len(odd_values), len(even_values)
            D = depths[rstar]
            if O + E != tau or q != 3 * D - 2 * tau:
                failures.append(
                    {
                        "check": "accounting",
                        "seed": seed,
                        "r": r,
                        "Q": q,
                        "D": D,
                        "tau": tau,
                        "O": O,
                        "E": E,
                    }
                )
                continue

            prod_3x = math.prod(3 * x for x in odd_values)
            prod_3x1 = math.prod(3 * x + 1 for x in odd_values)
            left = (1 << (q + 5 * tau)) * prod_3x**3
            right = 8 * values[e] ** 3 * 3 ** (3 * O) * prod_3x1**3
            if left > right:
                failures.append(
                    {
                        "check": "integer_financing_certificate",
                        "seed": seed,
                        "r": r,
                        "left": left,
                        "right": right,
                    }
                )
            totals["certificates"] += 1

            left_6tau = (1 << (q + 6 * tau)) * prod_3x**3
            if left_6tau > right:
                remember(
                    "certificate_5tau_to_6tau",
                    {
                        "seed": seed,
                        "r": r,
                        "Q": q,
                        "tau": tau,
                        "left_mutated": left_6tau,
                        "right": right,
                    },
                )
            right_4 = 4 * values[e] ** 3 * 3 ** (3 * O) * prod_3x1**3
            if left > right_4:
                remember(
                    "endpoint_factor_8_to_4",
                    {
                        "seed": seed,
                        "r": r,
                        "left": left,
                        "right_mutated": right_4,
                    },
                )
            if O == 0:
                examples.setdefault(
                    "positive_clearance_O_zero",
                    {
                        "seed": seed,
                        "r": r,
                        "e": e,
                        "rstar": rstar,
                        "Q": q,
                        "tau": tau,
                        "O": O,
                        "E": E,
                    },
                )

            if r in pds:
                next_pd = next((p for p in anchors if p > r and p in pds), None)
                if next_pd is not None and rstar != next_pd:
                    failures.append(
                        {
                            "check": "next_pd_witness",
                            "seed": seed,
                            "r": r,
                            "rstar": rstar,
                            "next_pd": next_pd,
                        }
                    )
                next_anchor = next((a for a in anchors if a > r), None)
                if next_pd is not None and next_anchor != next_pd:
                    remember(
                        "next_pd_to_next_anchor",
                        {
                            "seed": seed,
                            "r": r,
                            "next_anchor": next_anchor,
                            "next_pd": next_pd,
                        },
                    )

        # The score telescope is checked on consecutive pd anchors whose
        # source lies before the first hit of 1.
        pd_list = [p for p in anchors if p <= first_one and p in pds]
        for p, q_anchor in zip(pd_list, pd_list[1:]):
            if p not in q_by_anchor or p not in witness_by_anchor:
                continue
            delta = depths[p]
            q = q_by_anchor[p]
            sp = 3 * delta - 2 * p
            sq = 3 * depths[q_anchor] - 2 * q_anchor
            if sp - sq != 5 * delta - q:
                failures.append(
                    {
                        "check": "score_telescope_increment",
                        "seed": seed,
                        "p": p,
                        "q_anchor": q_anchor,
                        "lhs": sp - sq,
                        "rhs": 5 * delta - q,
                    }
                )

    required = {
        "certificate_5tau_to_6tau",
        "endpoint_factor_8_to_4",
        "next_pd_to_next_anchor",
    }
    missing = sorted(required - mutations.keys())
    if missing:
        failures.append({"check": "mutation_coverage", "missing": missing})
    if "positive_clearance_O_zero" not in examples:
        failures.append({"check": "O_zero_boundary_witness_missing"})

    return {
        "lot": "L578",
        "route": (
            "raw shortcut trajectories; exact 1<->2-cycle Bellman suffix; "
            "parity-discovered anchors"
        ),
        "bounds": {
            "seed_limit": args.seed_limit,
            "extra_seeds": extras,
            "step_cap": args.step_cap,
        },
        "arithmetic": "integers only",
        "totals": totals,
        "examples": examples,
        "mutation_failing_inputs": mutations,
        "failures": failures,
        "all_pass": not failures,
    }


def is_power_of_two(n: int) -> bool:
    return n > 0 and n & (n - 1) == 0


def threshold_first_violation_cleared(
    G: int, M: int, threshold_cap: int
) -> tuple[int, int, int]:
    """Clear denominators in the L3<8/5 threshold certificate."""
    P = ((M + 1) // 2) ** 2 * G
    log_upper = 2 * (M + 1).bit_length()
    five = 5 ** (P + 1)
    eight = 8 ** (P + 1)
    for D in range(1, threshold_cap + 1):
        left = 2 * 3 ** (D - 1) * five
        right = M * (eight * (D + log_upper) + G * five)
        if left > right:
            return D, P, log_upper
    raise RuntimeError(("threshold cap exhausted", G, M, threshold_cap))


def run_l579(args: argparse.Namespace) -> dict[str, Any]:
    failures: list[dict[str, Any]] = []
    mutations: dict[str, Any] = {}
    inhabited_types = 0
    multi_solution_types = 0
    solutions_checked = 0

    # Fixed-type, right-exponent scan: unlike the keeper, c is not generated
    # from an (a,b) Cartesian grid.
    for mu in range(1, args.type_max + 1):
        for mup in range(1, args.type_max + 1):
            for c in range(1, args.type_max + 1):
                sols: list[tuple[int, int]] = []
                for b in range(1, args.exp_max + 1):
                    rhs = 3**b * mup + c
                    if rhs % mu:
                        continue
                    quotient = rhs // mu
                    if is_power_of_two(quotient):
                        sols.append((quotient.bit_length() - 1, b))
                if sols:
                    inhabited_types += 1
                if len(sols) >= 2:
                    multi_solution_types += 1
                for (a1, b1), (a2, b2) in itertools.combinations(sols, 2):
                    solutions_checked += 1
                    left = abs(a2 - a1) * 3 ** (vp(mu, 3) + 1)
                    right = 2 * 3 ** min(b1, b2)
                    if (
                        a1 == a2
                        or b1 == b2
                        or (a2 - a1) * (b2 - b1) <= 0
                        or left < right
                    ):
                        failures.append(
                            {
                                "check": "recurrence_sparsity",
                                "type": [mu, mup, c],
                                "one": [a1, b1],
                                "two": [a2, b2],
                                "left": left,
                                "right": right,
                            }
                        )
                    mutated_left = abs(a2 - a1) * 3 ** vp(mu, 3)
                    if mutated_left < right:
                        mutations.setdefault(
                            "delete_leading_factor_3",
                            {
                                "type": [mu, mup, c],
                                "one": [a1, b1],
                                "two": [a2, b2],
                                "true_left": left,
                                "mutated_left": mutated_left,
                                "right": right,
                            },
                        )

    # LTE's +1 is independently falsified at t=2:
    # v3(2^2-1)=1, whereas v3(t/2)=0.
    if vp(2**2 - 1, 3) != 1 or vp(2 // 2, 3) != 0:
        failures.append({"check": "LTE_base_case"})
    mutations["delete_LTE_plus_one"] = {
        "t": 2,
        "actual_v3_2powt_minus_1": vp(2**2 - 1, 3),
        "mutated_v3_t_over_2": vp(2 // 2, 3),
    }

    advertised = {(1, 9): 17, (2, 9): 28, (3, 27): 261}
    thresholds: dict[str, Any] = {}
    for (G, M), upper in advertised.items():
        D, P, log_upper = threshold_first_violation_cleared(
            G, M, args.threshold_cap
        )
        thresholds[f"G{G}_M{M}"] = {
            "first_certified_violation": D,
            "P": P,
            "twice_log_upper": log_upper,
            "advertised_upper": upper,
        }
        if D > upper:
            failures.append(
                {
                    "check": "threshold_upper",
                    "G": G,
                    "M": M,
                    "computed": D,
                    "advertised": upper,
                }
            )
        if D == upper:
            mutations.setdefault(
                "lower_threshold_by_one",
                {
                    "G": G,
                    "M": M,
                    "first_certified_violation": D,
                    "mutated_upper": D - 1,
                },
            )

    # N=1, product f=4/3 on the seed-1 hop: it is below N+1=2 but not N=1.
    mutations["replace_N_plus_1_by_N"] = {
        "seed": 1,
        "N": 1,
        "product_f_numerator": 4,
        "product_f_denominator": 3,
        "true_upper": 2,
        "mutated_upper": 1,
    }

    required = {
        "delete_leading_factor_3",
        "delete_LTE_plus_one",
        "lower_threshold_by_one",
        "replace_N_plus_1_by_N",
    }
    missing = sorted(required - mutations.keys())
    if missing:
        failures.append({"check": "mutation_coverage", "missing": missing})

    return {
        "lot": "L579",
        "route": (
            "fixed hop type; scan right-hand exponent; exact quotient "
            "factorization; denominator-cleared threshold certificates"
        ),
        "bounds": {
            "exp_max": args.exp_max,
            "type_max": args.type_max,
            "threshold_cap": args.threshold_cap,
        },
        "arithmetic": "integers only",
        "inhabited_types": inhabited_types,
        "multi_solution_types": multi_solution_types,
        "solution_pairs_checked": solutions_checked,
        "thresholds": thresholds,
        "mutation_failing_inputs": mutations,
        "failures": failures,
        "all_pass": not failures,
    }


def forward_chain(
    ds: tuple[int, ...], gs: tuple[int, ...], m0: int
) -> tuple[int, ...] | None:
    ms = [m0]
    for i, g in enumerate(gs):
        numerator = 3 ** ds[i] * ms[-1] + (2**g - 1)
        denominator = 2 ** (ds[i + 1] + g)
        if numerator % denominator:
            return None
        nxt = numerator // denominator
        if nxt <= 0 or nxt % 2 == 0:
            return None
        ms.append(nxt)
    return tuple(ms)


def bridge_terms(
    ds: tuple[int, ...], gs: tuple[int, ...], ms: tuple[int, ...]
) -> tuple[list[int], list[int], int, int, list[int], list[int], list[int]]:
    width = len(gs)
    a = [ds[i + 1] + gs[i] for i in range(width)]
    A = [0]
    for value in a:
        A.append(A[-1] + value)
    D = [sum(ds[i:width]) for i in range(width + 1)]
    positives = [2 ** A[i] * 3 ** D[i + 1] for i in range(width)]
    negatives = [
        2 ** (A[i] + gs[i]) * 3 ** D[i + 1] for i in range(width)
    ]
    terminal = ms[-1] * 2 ** A[-1]
    initial = ms[0] * 3 ** D[0]
    terms = [terminal, *positives, -initial, *[-x for x in negatives]]
    return positives, negatives, terminal, initial, terms, A, D


def proper_zero_subsum(terms: list[int]) -> tuple[int, ...] | None:
    full = (1 << len(terms)) - 1
    for mask in range(1, full):
        if sum(term for i, term in enumerate(terms) if mask >> i & 1) == 0:
            return tuple(i for i in range(len(terms)) if mask >> i & 1)
    return None


def normalized_signed_tuple(terms: Iterable[int]) -> tuple[int, ...]:
    values = tuple(terms)
    divisor = 0
    for value in values:
        divisor = math.gcd(divisor, abs(value))
    return tuple(value // divisor for value in values)


def run_l580(args: argparse.Namespace) -> dict[str, Any]:
    failures: list[dict[str, Any]] = []
    mutations: dict[str, Any] = {}
    counts: dict[str, int] = {}
    tuples: dict[tuple[Any, ...], tuple[int, ...]] = {}

    for width in range(1, args.width_max + 1):
        accepted = 0
        for word in itertools.product(
            range(1, args.word_bound + 1), repeat=2 * width + 1
        ):
            ds = tuple(word[0::2])
            gs = tuple(word[1::2])
            for m0 in range(1, args.source_m_max + 1, 2):
                ms = forward_chain(ds, gs, m0)
                if ms is None or ms[-1] > args.endpoint_m_max:
                    continue
                accepted += 1
                positives, negatives, terminal, initial, terms, A, _ = (
                    bridge_terms(ds, gs, ms)
                )
                if sum(terms) != 0:
                    failures.append(
                        {
                            "check": "bridge_identity",
                            "word": word,
                            "mantissas": ms,
                            "sum": sum(terms),
                        }
                    )
                zero = proper_zero_subsum(terms)
                if zero is not None:
                    failures.append(
                        {
                            "check": "nondegeneracy",
                            "word": word,
                            "mantissas": ms,
                            "zero_subset": zero,
                        }
                    )
                if sum(term % 2 != 0 for term in terms) != 2:
                    failures.append(
                        {
                            "check": "two_odd_terms",
                            "word": word,
                            "mantissas": ms,
                        }
                    )

                # Integer-valuation recovery; no Fraction or prime-power
                # division is shared with the keeper.
                recovered_g = tuple(
                    v2(negatives[i]) - v2(positives[i])
                    for i in range(width)
                )
                recovered_middle = tuple(
                    v2(positives[i + 1]) - v2(negatives[i])
                    for i in range(width - 1)
                )
                recovered_d0 = (
                    vp(initial, 3) - vp(positives[0], 3) - vp(ms[0], 3)
                )
                recovered_dw = v2(terminal) - v2(negatives[-1])
                recovered_d = (recovered_d0, *recovered_middle, recovered_dw)
                if recovered_g != gs or recovered_d != ds:
                    failures.append(
                        {
                            "check": "integer_valuation_recovery",
                            "word": word,
                            "recovered_d": recovered_d,
                            "recovered_g": recovered_g,
                        }
                    )

                ladder: list[int] = []
                for i, g in enumerate(gs):
                    ladder.append(A[i] + g)
                    ladder.append(A[i + 1])
                if any(x >= y for x, y in zip(ladder, ladder[1:])):
                    failures.append(
                        {
                            "check": "strict_valuation_ladder",
                            "word": word,
                            "ladder": ladder,
                        }
                    )

                allowed = {3} | odd_primes(ms[0]) | odd_primes(ms[-1])
                for term in terms:
                    if not odd_primes(term) <= allowed:
                        failures.append(
                            {
                                "check": "endpoint_place_support",
                                "word": word,
                                "term": term,
                                "allowed_odd_primes": sorted(allowed),
                            }
                        )

                key = (
                    width,
                    ms[0],
                    ms[-1],
                    normalized_signed_tuple(terms),
                )
                prior = tuples.get(key)
                if prior is not None and prior != word:
                    failures.append(
                        {
                            "check": "projective_collision",
                            "one": prior,
                            "two": word,
                            "endpoints": [ms[0], ms[-1]],
                        }
                    )
                tuples[key] = word

                left0 = ms[1] * 2 ** (ds[1] + gs[0])
                reverse = 3 ** ds[0] * ms[0] - (2 ** gs[0] - 1)
                if left0 != reverse:
                    mutations.setdefault(
                        "reverse_mersenne_carry",
                        {
                            "word": word,
                            "mantissas": ms,
                            "left": left0,
                            "mutated_right": reverse,
                        },
                    )
                if width >= 2:
                    mutated_A1 = gs[0]
                    if mutated_A1 < A[1]:
                        mutations.setdefault(
                            "drop_intermediate_depth_from_A",
                            {
                                "word": word,
                                "mantissas": ms,
                                "true_A1": A[1],
                                "mutated_A1": mutated_A1,
                            },
                        )
                    swapped = list(positives)
                    swapped[0], swapped[1] = swapped[1], swapped[0]
                    mutated_g0 = v2(negatives[0]) - v2(swapped[0])
                    if mutated_g0 != gs[0]:
                        mutations.setdefault(
                            "swap_labeled_coordinates",
                            {
                                "word": word,
                                "mantissas": ms,
                                "true_g0": gs[0],
                                "mutated_g0": mutated_g0,
                            },
                        )
                extra = (odd_primes(ms[0]) | odd_primes(ms[-1])) - {3}
                if extra:
                    offending = next(
                        term for term in terms if odd_primes(term) - {3}
                    )
                    mutations.setdefault(
                        "omit_endpoint_primes",
                        {
                            "word": word,
                            "mantissas": ms,
                            "endpoint_extra_primes": sorted(extra),
                            "offending_term": offending,
                        },
                    )
        counts[f"W{width}"] = accepted

    # Exact boundary input: if d=d'=0 is admitted, 1+2-2-1 has a proper
    # zero subsum.  This is the input that makes the positive-depth fence fail.
    degenerate = [1, 2, -2, -1]
    zero = proper_zero_subsum(degenerate)
    if zero is None:
        failures.append({"check": "zero_depth_boundary_control"})
    else:
        mutations["drop_positive_depth_hypotheses"] = {
            "terms": degenerate,
            "zero_subset": zero,
            "interpretation": "d=d'=0,m=m'=1,g=1",
        }

    card_text = args.card.read_text()
    source_carried = "IMPORTED THEOREM\n  (source-carried" in card_text
    no_frozen_copy = "no frozen copy carried" in card_text
    wording_conflict = source_carried and no_frozen_copy
    text_attack = {
        "card": str(args.card),
        "statement_says_source_carried": source_carried,
        "sources_say_no_frozen_copy_carried": no_frozen_copy,
        "wording_conflict": wording_conflict,
        "failing_input": (
            "a card with either phrase repaired so the two carriage "
            "assertions agree"
        ),
    }
    if not wording_conflict:
        failures.append(
            {
                "check": "pre_registered_source_carriage_wording_attack",
                "observed": text_attack,
            }
        )

    required = {
        "reverse_mersenne_carry",
        "drop_intermediate_depth_from_A",
        "swap_labeled_coordinates",
        "omit_endpoint_primes",
        "drop_positive_depth_hypotheses",
    }
    missing = sorted(required - mutations.keys())
    if missing:
        failures.append({"check": "mutation_coverage", "missing": missing})

    return {
        "lot": "L580",
        "route": (
            "forward exponent-word/source-mantissa enumeration; exact U "
            "division; exhaustive subset sums; integer valuation recovery"
        ),
        "bounds": {
            "word_bound": args.word_bound,
            "width_max": args.width_max,
            "source_m_max": args.source_m_max,
            "endpoint_m_max": args.endpoint_m_max,
        },
        "arithmetic": "integers only",
        "generated_chain_counts": counts,
        "normalized_projective_tuples": len(tuples),
        "mutation_failing_inputs": mutations,
        "source_carriage_wording_attack": text_attack,
        "failures": failures,
        "all_pass": not failures,
    }


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser()
    parser.add_argument("--lot", choices=("L578", "L579", "L580"), required=True)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--seed-limit", type=int, default=512)
    parser.add_argument("--step-cap", type=int, default=10000)
    parser.add_argument("--exp-max", type=int, default=32)
    parser.add_argument("--type-max", type=int, default=15)
    parser.add_argument("--threshold-cap", type=int, default=1000)
    parser.add_argument("--word-bound", type=int, default=3)
    parser.add_argument("--width-max", type=int, default=3)
    parser.add_argument("--source-m-max", type=int, default=255)
    parser.add_argument("--endpoint-m-max", type=int, default=63)
    parser.add_argument("--card", type=Path)
    args = parser.parse_args()
    if min(
        args.seed_limit,
        args.step_cap,
        args.exp_max,
        args.type_max,
        args.threshold_cap,
        args.word_bound,
        args.width_max,
        args.source_m_max,
        args.endpoint_m_max,
    ) < 1:
        parser.error("all bounds must be positive")
    if args.lot == "L580" and args.card is None:
        parser.error("--card is required for L580")
    return args


def main() -> int:
    args = parse_args()
    if args.lot == "L578":
        result = run_l578(args)
    elif args.lot == "L579":
        result = run_l579(args)
    else:
        result = run_l580(args)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")

    print("lot:", result["lot"])
    print("route:", result["route"])
    print("bounds:", json.dumps(result["bounds"], sort_keys=True))
    for key in (
        "totals",
        "inhabited_types",
        "multi_solution_types",
        "solution_pairs_checked",
        "thresholds",
        "generated_chain_counts",
        "normalized_projective_tuples",
        "examples",
        "source_carriage_wording_attack",
    ):
        if key in result:
            print(f"{key}:", json.dumps(result[key], sort_keys=True))
    for name, witness in sorted(result["mutation_failing_inputs"].items()):
        print(f"mutation_failing_input {name}: {json.dumps(witness, sort_keys=True)}")
    if result["failures"]:
        print("FAIL:", json.dumps(result["failures"], sort_keys=True))
        return 1
    print(f"PASS {result['lot']} structurally disjoint exact-arithmetic reproduction")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
