#!/usr/bin/env python3
# evidence: args --seed-limit 3000 --hop-cap 20000 --output {output}/L578_verify_results.json
"""Structurally disjoint exact-arithmetic attack harness for L578.

The frozen author program advances the shortcut-T orbit one step at a time and
computes D3 by a reverse suffix recurrence.  This program instead jumps between
maximal-odd-run anchors using the closed batch map, reconstructs odd window
values from the formula 3^t 2^(d-t) m - 1, and computes clearance and pd status
by direct comparisons of all later anchor scores.  Thus it shares neither the
author's orbit-generation primitive nor its suffix-max algorithm.

Every claim-bearing comparison uses Python integers or Fraction.  There are no
floating-point decisions and no third-party dependencies.  All loops have
command-line bounds.
"""

from __future__ import annotations

import argparse
import json
from dataclasses import asdict, dataclass
from fractions import Fraction
from pathlib import Path
from typing import Any


@dataclass(frozen=True)
class Anchor:
    r: int
    x: int
    d: int
    m: int
    e: int
    x_exit: int
    g: int
    next_x: int


def v2(n: int) -> int:
    if n <= 0:
        raise ValueError("v2 expects a positive integer")
    return (n & -n).bit_length() - 1


def first_anchor(seed: int) -> tuple[int, int]:
    if seed <= 0:
        raise ValueError("seed must be positive")
    if seed & 1:
        return 0, seed
    h = v2(seed)
    return h, seed >> h


def anchor_chain(seed: int, hop_cap: int, terminal_anchors: int = 4) -> list[Anchor]:
    """Generate anchors by one closed batch operation per maximal odd run."""
    r, x = first_anchor(seed)
    out: list[Anchor] = []
    terminal = 0
    for _ in range(hop_cap):
        if x % 2 != 1:
            raise AssertionError(("anchor not odd", seed, r, x))
        d = v2(x + 1)
        m = (x + 1) >> d
        e = r + d
        x_exit = pow(3, d) * m - 1
        g = v2(x_exit)
        next_x = x_exit >> g
        out.append(Anchor(r, x, d, m, e, x_exit, g, next_x))
        if x == 1:
            terminal += 1
            if terminal >= terminal_anchors:
                return out
        r = e + g
        x = next_x
    raise RuntimeError(
        f"seed {seed} did not reach {terminal_anchors} terminal anchors "
        f"within hop_cap={hop_cap}"
    )


def odd_run_values(a: Anchor) -> list[int]:
    """Values at the d odd step-starts of an anchor block, formula-direct."""
    return [
        pow(3, t) * pow(2, a.d - t) * a.m - 1
        for t in range(a.d)
    ]


def odd_window_values(chain: list[Anchor], source: int, witness: int) -> list[int]:
    """Odd step-starts in [source exit, witness anchor), without T-stepping."""
    out: list[int] = []
    for k in range(source + 1, witness):
        out.extend(odd_run_values(chain[k]))
    return out


def first(store: dict[str, Any], key: str, value: Any) -> None:
    if key not in store:
        store[key] = value


def score(a: Anchor) -> int:
    return 3 * a.d - 2 * a.r


def analyze_seed(
    seed: int,
    hop_cap: int,
    counts: dict[str, int],
    failures: list[dict[str, Any]],
    witnesses: dict[str, Any],
) -> dict[str, int]:
    chain = anchor_chain(seed, hop_cap)
    n = len(chain)
    scores = [score(a) for a in chain]

    # The represented terminal 1-anchors have scores decreasing by four per
    # cycle, hence the last represented maximum dominates the omitted tail.
    pd = [
        scores[i] >= max(scores[i + 1 :], default=-(10**100))
        for i in range(n)
    ]
    q: list[int] = []
    for i, a in enumerate(chain):
        demands = [
            3 * chain[j].d - 2 * (chain[j].r - a.e)
            for j in range(i + 1, n)
        ]
        q.append(max([0] + demands))

    local = {"anchors": n, "windows": 0, "o_zero_windows": 0}
    counts["seeds"] += 1
    counts["anchors"] += n

    for i in range(n - 1):
        a = chain[i]

        # Batch-hop consistency, independently useful for localizing failures.
        b = chain[i + 1]
        if a.e + a.g != b.r or a.next_x != b.x:
            failures.append(
                {"check": "anchor_batch_link", "seed": seed, "i": i,
                 "a": asdict(a), "b": asdict(b)}
            )

        # L578(a), including a falsifiable coefficient mutation.
        if pd[i]:
            if q[i] > 5 * a.d or pow(2, a.d) > a.x + 1:
                failures.append(
                    {"check": "a_pd_cap", "seed": seed, "i": i,
                     "q": q[i], "d": a.d, "x": a.x}
                )
            if q[i] > 4 * a.d:
                first(
                    witnesses,
                    "mutation_a_coefficient_5_to_4",
                    {"seed": seed, "i": i, "q": q[i], "d": a.d},
                )

        if q[i] <= 0:
            continue
        later = [
            (3 * chain[j].d - 2 * (chain[j].r - a.e), j)
            for j in range(i + 1, n)
        ]
        best = max(value for value, _ in later)
        jstar = min(j for value, j in later if value == best)
        w = chain[jstar]
        tau = w.r - a.e
        D = w.d
        odd_values = odd_window_values(chain, i, jstar)
        O = len(odd_values)
        E = tau - O
        A = 1
        B = 1
        for x in odd_values:
            if x % 2 != 1:
                failures.append(
                    {"check": "odd_window_reconstruction", "seed": seed,
                     "i": i, "jstar": jstar, "x": x}
                )
            A *= 3 * x + 1
            B *= 3 * x

        local["windows"] += 1
        counts["windows"] += 1
        if O == 0:
            local["o_zero_windows"] += 1
            counts["o_zero_windows"] += 1
            first(
                witnesses,
                "boundary_d_O_zero_log_undefined",
                {"seed": seed, "source_i": i, "source_r": a.r,
                 "exit_e": a.e, "witness_i": jstar,
                 "witness_r": w.r, "Q": q[i], "tau": tau, "E": E, "O": O},
            )

        # L578(b): identity, exact certificate, and E >= the source gap.
        if q[i] != 3 * D - 2 * tau:
            failures.append(
                {"check": "b_accounting", "seed": seed, "i": i,
                 "q": q[i], "D": D, "tau": tau}
            )
        if not (E >= a.g >= 1):
            failures.append(
                {"check": "b_E_ge_g", "seed": seed, "i": i,
                 "E": E, "g": a.g}
            )
        left = pow(2, q[i] + 5 * tau) * pow(B, 3)
        rhs = 8 * pow(a.x_exit, 3) * pow(3, 3 * O) * pow(A, 3)
        if left > rhs:
            failures.append(
                {"check": "b_integer_certificate", "seed": seed, "i": i,
                 "left": left, "right": rhs, "O": O, "E": E}
            )

        # The plan-proposed 5*tau -> 4*tau mutation is monotone weaker and can
        # never fail.  Use the falsifiable strengthening 5*tau -> 6*tau.
        mut6 = pow(2, q[i] + 6 * tau) * pow(B, 3)
        if mut6 > rhs:
            first(
                witnesses,
                "mutation_b_exponent_5tau_to_6tau",
                {"seed": seed, "i": i, "Q": q[i], "tau": tau,
                 "left_mutated": mut6, "right": rhs},
            )
        rhs4 = 4 * pow(a.x_exit, 3) * pow(3, 3 * O) * pow(A, 3)
        if left > rhs4:
            first(
                witnesses,
                "mutation_b_rhs_8_to_4",
                {"seed": seed, "i": i, "left": left, "right_mutated": rhs4},
            )
        rhs_swap = 8 * pow(a.x_exit, 3) * pow(3, 3 * E) * pow(A, 3)
        if left > rhs_swap:
            first(
                witnesses,
                "mutation_b_swap_O_E",
                {"seed": seed, "i": i, "O": O, "E": E,
                 "left": left, "right_mutated": rhs_swap},
            )

        # L578(c): exact tail-floor consequences when its local floor holds.
        # The empty odd set is admitted vacuously; its product is exactly one.
        if all(x >= 6 for x in odd_values):
            funding = Fraction(A, B)
            if funding > Fraction(pow(19, O), pow(18, O)):
                failures.append(
                    {"check": "c_floor_funding", "seed": seed, "i": i,
                     "funding": str(funding), "O": O}
                )
            if not (pow(32, E) < 8 * pow(a.x_exit, 3)):
                failures.append(
                    {"check": "c_even_budget", "seed": seed, "i": i,
                     "E": E, "x_e": a.x_exit}
                )
            if not (pow(32, a.g) < 8 * pow(a.x_exit, 3)):
                failures.append(
                    {"check": "c_gap_budget", "seed": seed, "i": i,
                     "g": a.g, "x_e": a.x_exit}
                )
            if pow(64, E) >= 8 * pow(a.x_exit, 3):
                first(
                    witnesses,
                    "mutation_c_even_base_32_to_64",
                    {"seed": seed, "i": i, "E": E, "x_e": a.x_exit},
                )

        # L134(iii)'s exact packing majorization, including O=0 separately.
        funding = Fraction(A, B)
        packing = Fraction(1, 1)
        for h in range(1, O + 1):
            packing *= Fraction(3 * (2 * h - 1) + 1, 3 * (2 * h - 1))
        if funding > packing:
            failures.append(
                {"check": "d_exact_packing", "seed": seed, "i": i,
                 "funding": str(funding), "packing": str(packing), "O": O}
            )
        if O > 0:
            # Falsifiable packing mutation: delete the +1 funding.
            if funding > 1:
                first(
                    witnesses,
                    "mutation_d_funding_cap_to_one",
                    {"seed": seed, "i": i, "funding": str(funding), "O": O},
                )

        # L578(e)'s per-anchor canonical witness and score telescope.
        if pd[i]:
            next_pd = next((j for j in range(i + 1, n) if pd[j]), None)
            if next_pd is None or next_pd != jstar:
                failures.append(
                    {"check": "e_canonical_next_pd", "seed": seed, "i": i,
                     "jstar": jstar, "next_pd": next_pd}
                )
            if i + 1 != jstar:
                first(
                    witnesses,
                    "mutation_e_next_anchor_instead_of_next_pd",
                    {"seed": seed, "i": i, "next_anchor": i + 1,
                     "next_pd": jstar},
                )
            S = scores[i]
            Snext = scores[jstar]
            if S - Snext != 5 * a.d - q[i] or 5 * a.d - q[i] < 0:
                failures.append(
                    {"check": "e_score_drop", "seed": seed, "i": i,
                     "S": S, "Snext": Snext, "d": a.d, "Q": q[i]}
                )

    # Pairwise-disjoint canonical windows.  On a convergent test orbit,
    # positive-Q pd sources may be separated by Q=0 pd anchors; H1 rules that
    # out only eventually, so do not telescope across such a separator.
    pd_positive = [i for i in range(n - 1) if pd[i] and q[i] > 0]
    intervals: list[tuple[int, int, int]] = []
    for i in pd_positive:
        later = [
            (3 * chain[j].d - 2 * (chain[j].r - chain[i].e), j)
            for j in range(i + 1, n)
        ]
        best = max(value for value, _ in later)
        jstar = min(j for value, j in later if value == best)
        intervals.append((chain[i].e, chain[jstar].r, i))
    for left, right in zip(intervals, intervals[1:]):
        if left[1] >= right[0]:
            failures.append(
                {"check": "e_windows_disjoint", "seed": seed,
                 "left": left, "right": right}
            )
    # Telescope along every maximal edge-connected pd segment for which each
    # source Q is positive.  Check every prefix of each segment, not just its
    # endpoint.
    pd_indices = [i for i in range(n) if pd[i]]
    segment_start: int | None = None
    subtotal = 0
    for u, v in zip(pd_indices, pd_indices[1:]):
        if q[u] <= 0:
            segment_start = None
            subtotal = 0
            continue
        if segment_start is None:
            segment_start = u
        subtotal += 5 * chain[u].d - q[u]
        if subtotal != scores[segment_start] - scores[v]:
            failures.append(
                {"check": "e_telescope", "seed": seed,
                 "segment_start": segment_start, "segment_end": v,
                 "subtotal": subtotal,
                 "endpoint_drop": scores[segment_start] - scores[v]}
            )

    if seed == 9:
        if not (
            chain[0].r == 0
            and chain[0].d == 1
            and q[0] == 7
            and not pd[0]
            and q[0] > 5 * chain[0].d
        ):
            failures.append(
                {"check": "a_seed_9_necessity", "chain0": asdict(chain[0]),
                 "Q": q[0], "pd": pd[0]}
            )
        else:
            first(
                witnesses,
                "a_seed_9_necessity",
                {"seed": 9, "r": 0, "d": 1, "Q": 7, "pd": False},
            )
    return local


def exact_constant_certificates() -> dict[str, bool]:
    """Integer-only certificates for every algebraic logarithm comparison."""
    return {
        "c_positive_3cubed_lt_2pow5": pow(3, 3) < pow(2, 5),
        "c6_positive_19cubed_lt_32_times_6cubed":
            pow(19, 3) < 32 * pow(6, 3),
        "kappa_gt_1_over_30_3pow5_lt_2pow8": pow(3, 5) < pow(2, 8),
        "log_induction_base_5cubed_lt_2_times_4cubed":
            pow(5, 3) < 2 * pow(4, 3),
        "charge_ratio_gt_20": pow(32, 4) < 2 * pow(27, 4),
        "even_improvement_gt_409":
            pow(6912, 409) < 32 * pow(6859, 409),
        "log_bound_bases_N_1_to_4":
            all(pow(N, 3) <= pow(2, N + 3) for N in range(1, 5)),
        "log_bound_induction_step_at_4":
            pow(5, 3) <= 2 * pow(4, 3),
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--seed-limit", type=int, required=True)
    parser.add_argument("--hop-cap", type=int, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    if args.seed_limit < 9 or args.hop_cap < 4:
        raise SystemExit("require seed-limit >= 9 and hop-cap >= 4")

    skeletons = [
        pow(2, N) - c
        for N in (32, 64, 128, 256)
        for c in (1, 3, 5)
    ]
    extras = [27, 703, 26623]
    seeds = list(range(1, args.seed_limit + 1))
    for seed in extras + skeletons:
        if seed not in seeds:
            seeds.append(seed)

    counts = {"seeds": 0, "anchors": 0, "windows": 0, "o_zero_windows": 0}
    failures: list[dict[str, Any]] = []
    witnesses: dict[str, Any] = {}
    saturation: list[dict[str, int]] = []
    for seed in seeds:
        local = analyze_seed(seed, args.hop_cap, counts, failures, witnesses)
        if seed in skeletons:
            saturation.append({"seed": seed, **local})

    constants = exact_constant_certificates()
    for name, ok in constants.items():
        if not ok:
            failures.append({"check": f"constant:{name}"})

    required_witnesses = [
        "a_seed_9_necessity",
        "mutation_a_coefficient_5_to_4",
        "mutation_b_exponent_5tau_to_6tau",
        "mutation_b_rhs_8_to_4",
        "mutation_b_swap_O_E",
        "mutation_c_even_base_32_to_64",
        "mutation_d_funding_cap_to_one",
        "mutation_e_next_anchor_instead_of_next_pd",
        "boundary_d_O_zero_log_undefined",
    ]
    for key in required_witnesses:
        if key not in witnesses:
            failures.append({"check": "missing_failing_input", "control": key})

    result = {
        "route": {
            "author": "stepwise shortcut-T simulation plus reverse suffix recurrence",
            "verifier": "closed anchor-batch generation plus formula-reconstructed "
            "odd values plus direct all-later-score comparisons",
            "shared_bug_class": False,
        },
        "bounds": {"seed_limit": args.seed_limit, "hop_cap": args.hop_cap},
        "counts": counts,
        "saturation_skeletons": saturation,
        "exact_constant_certificates": constants,
        "rejected_decorative_control": {
            "mutation": "replace 5*tau by 4*tau on the certificate LHS",
            "reason": "tau >= 1, so this strictly decreases the LHS and cannot "
            "falsify an upper bound that already holds",
            "replacement": "replace 5*tau by 6*tau",
        },
        "mutation_and_boundary_failing_inputs": witnesses,
        "failures": failures,
        "all_claim_checks_pass": not failures,
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")

    print("route: anchor-batch generation; formula-reconstructed odd windows; "
          "direct all-later-score maxima")
    print(f"bounds: seed_limit={args.seed_limit} hop_cap={args.hop_cap}")
    print(
        f"work: seeds={counts['seeds']} anchors={counts['anchors']} "
        f"positive-Q windows={counts['windows']} O=0 windows={counts['o_zero_windows']}"
    )
    print("saturation skeletons:")
    for row in saturation:
        print(
            f"  seed={row['seed']} anchors={row['anchors']} "
            f"windows={row['windows']} O0={row['o_zero_windows']}"
        )
    print("exact constant certificates:")
    for name in sorted(constants):
        print(f"  {name}: {constants[name]}")
    print("mutation/boundary failing inputs:")
    for name in sorted(witnesses):
        print(f"  {name}: {json.dumps(witnesses[name], sort_keys=True)}")
    print("rejected control: 5*tau -> 4*tau is monotone weaker; no failing input exists")
    if failures:
        print(f"FAIL ({len(failures)} issues)")
        for failure in failures[:30]:
            print("  " + json.dumps(failure, sort_keys=True))
        return 1
    print("PASS all L578 finite identity, cap, canonical-witness, and telescope checks")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
