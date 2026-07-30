#!/usr/bin/env python3
"""Structurally disjoint exact-arithmetic attack leg for pinned L578.

The author's program advances the shortcut orbit one time at a time, computes
future maxima by a reverse suffix recurrence, and checks the financing
certificate in its displayed product form.  This leg instead:

* jumps from anchor to anchor by the closed batch map;
* computes clearance by a direct all-later-anchor scan; and
* reduces the product certificate, via an independently checked endpoint
  telescope, to the single LOCK inequality ``2**D <= 2*x_end``.

Thus the orbit-generation, maximum, and certificate primitives do not share
the relevant bug classes with the author's route.  All claim-bearing decisions
use Python integers or ``Fraction``.  There is no floating-point arithmetic.
The finite orbit battery is evidence only; the divergent/TENDING clauses remain
proof-borne.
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


def anchor_chain(
    seed: int, hop_cap: int, terminal_one_anchors: int = 4
) -> list[Anchor]:
    """Generate a shortcut orbit in whole-anchor batches, never T-stepping."""
    if seed <= 0:
        raise ValueError("seed must be positive")
    if seed & 1:
        r, x = 0, seed
    else:
        opening = v2(seed)
        r, x = opening, seed >> opening
    out: list[Anchor] = []
    terminal = 0
    for _ in range(hop_cap):
        if x & 1 == 0:
            raise AssertionError(("batch source is not odd", seed, r, x))
        d = v2(x + 1)
        m = (x + 1) >> d
        e = r + d
        x_exit = pow(3, d) * m - 1
        g = v2(x_exit)
        next_x = x_exit >> g
        out.append(Anchor(r, x, d, m, e, x_exit, g, next_x))
        if x == 1:
            terminal += 1
            if terminal == terminal_one_anchors:
                return out
        r, x = e + g, next_x
    raise RuntimeError(
        f"seed {seed} did not reach {terminal_one_anchors} terminal "
        f"1-anchors within hop_cap={hop_cap}"
    )


def odd_run_values(a: Anchor) -> list[int]:
    """Odd step-starts in an anchor's maximal odd run, formula-direct."""
    return [
        pow(3, t) * pow(2, a.d - t) * a.m - 1
        for t in range(a.d)
    ]


def full_window_values(
    chain: list[Anchor], source: int, witness: int
) -> list[int]:
    """All step-start values on [source exit, witness anchor), formula-direct."""
    out = [
        chain[source].x_exit >> s
        for s in range(chain[source].g)
    ]
    for k in range(source + 1, witness):
        a = chain[k]
        out.extend(odd_run_values(a))
        out.extend(a.x_exit >> s for s in range(a.g))
    return out


def put_first(
    store: dict[str, Any], key: str, value: dict[str, Any]
) -> None:
    if key not in store:
        store[key] = value


def analyze_seed(
    seed: int,
    hop_cap: int,
    counts: dict[str, int],
    failures: list[dict[str, Any]],
    controls: dict[str, Any],
) -> dict[str, int]:
    chain = anchor_chain(seed, hop_cap)
    scores = [3 * a.d - 2 * a.r for a in chain]
    # Direct all-later scans, not a reverse recurrence.
    pd = [
        all(scores[i] >= scores[j] for j in range(i + 1, len(chain)))
        for i in range(len(chain))
    ]
    q = [
        max(
            [0]
            + [
                3 * chain[j].d - 2 * (chain[j].r - a.e)
                for j in range(i + 1, len(chain))
            ]
        )
        for i, a in enumerate(chain)
    ]

    local = {
        "anchors": len(chain),
        "positive_windows": 0,
        "o_zero_windows": 0,
        "tail_floor_windows": 0,
        "packing_windows": 0,
        "mutated_factor_four_failures": 0,
    }
    counts["seeds"] += 1
    counts["anchors"] += len(chain)

    for i, a in enumerate(chain[:-1]):
        # The algebraic links are checked before any financing computation.
        b = chain[i + 1]
        if a.e + a.g != b.r or a.next_x != b.x:
            failures.append(
                {
                    "check": "anchor_batch_link",
                    "seed": seed,
                    "i": i,
                    "source": asdict(a),
                    "target": asdict(b),
                }
            )

        # Clause (a), plus its necessary-pd boundary mutation.
        if pd[i]:
            if q[i] > 5 * a.d or pow(2, a.d) > a.x + 1:
                failures.append(
                    {
                        "check": "a_pd_lock_cap",
                        "seed": seed,
                        "i": i,
                        "Q": q[i],
                        "d": a.d,
                        "x": a.x,
                    }
                )
            if q[i] > 4 * a.d:
                put_first(
                    controls,
                    "mutation_a_charge_5_to_4",
                    {"seed": seed, "i": i, "Q": q[i], "d": a.d},
                )

        if q[i] == 0:
            continue

        candidates = [
            (
                3 * chain[j].d - 2 * (chain[j].r - a.e),
                j,
            )
            for j in range(i + 1, len(chain))
        ]
        maximum = max(value for value, _ in candidates)
        jstar = min(j for value, j in candidates if value == maximum)
        w = chain[jstar]
        tau = w.r - a.e
        D = w.d

        # The interval begins at the source exit.  Whole odd runs occur only
        # at strictly intermediate anchors.
        odd_values: list[int] = []
        for k in range(i + 1, jstar):
            odd_values.extend(odd_run_values(chain[k]))
        all_values = full_window_values(chain, i, jstar)
        O = sum(chain[k].d for k in range(i + 1, jstar))
        E = tau - O
        if len(odd_values) != O or len(all_values) != tau:
            failures.append(
                {
                    "check": "window_inventory",
                    "seed": seed,
                    "i": i,
                    "jstar": jstar,
                    "formula_O": O,
                    "listed": len(odd_values),
                    "tau": tau,
                    "all_values_listed": len(all_values),
                }
            )
        A = 1
        B = 1
        for x in odd_values:
            if x <= 0 or x % 2 != 1:
                failures.append(
                    {
                        "check": "formula_odd_value",
                        "seed": seed,
                        "i": i,
                        "jstar": jstar,
                        "x": x,
                    }
                )
            A *= 3 * x + 1
            B *= 3 * x

        local["positive_windows"] += 1
        counts["positive_windows"] += 1
        if O == 0:
            local["o_zero_windows"] += 1
            counts["o_zero_windows"] += 1
            put_first(
                controls,
                "boundary_d_O_zero",
                {
                    "seed": seed,
                    "source_i": i,
                    "r": a.r,
                    "e": a.e,
                    "witness_i": jstar,
                    "witness_r": w.r,
                    "Q": q[i],
                    "tau": tau,
                    "E": E,
                    "O": O,
                },
            )

        # Clause (b): accounting and the endpoint telescope.  The latter
        # reduces the displayed product certificate without relying on L521:
        #
        # x_end * 2^tau * B = x_e * 3^O * A,
        #
        # so the certificate is equivalent to
        # 2^(Q+2tau) <= 8*x_end^3, then to 2^D <= 2*x_end.
        if q[i] != 3 * D - 2 * tau or not (E >= a.g >= 1):
            failures.append(
                {
                    "check": "b_accounting_inventory",
                    "seed": seed,
                    "i": i,
                    "Q": q[i],
                    "D": D,
                    "tau": tau,
                    "E": E,
                    "g": a.g,
                }
            )
        endpoint_left = w.x * pow(2, tau) * B
        endpoint_right = a.x_exit * pow(3, O) * A
        if endpoint_left != endpoint_right:
            failures.append(
                {
                    "check": "b_endpoint_telescope",
                    "seed": seed,
                    "i": i,
                    "jstar": jstar,
                    "left": endpoint_left,
                    "right": endpoint_right,
                }
            )
        raw_left = pow(2, q[i] + 5 * tau) * pow(B, 3)
        raw_right = (
            8
            * pow(a.x_exit, 3)
            * pow(3, 3 * O)
            * pow(A, 3)
        )
        reduced_left = pow(2, q[i] + 2 * tau)
        reduced_right = 8 * pow(w.x, 3)
        if (
            raw_left > raw_right
            or reduced_left > reduced_right
            or (raw_left <= raw_right) != (reduced_left <= reduced_right)
            or pow(2, D) > w.x + 1
            or w.x + 1 > 2 * w.x
        ):
            failures.append(
                {
                    "check": "b_certificate_endpoint_reduction",
                    "seed": seed,
                    "i": i,
                    "jstar": jstar,
                    "raw_left": raw_left,
                    "raw_right": raw_right,
                    "reduced_left": reduced_left,
                    "reduced_right": reduced_right,
                }
            )

        raw_right_four = raw_right // 2
        if raw_left > raw_right_four:
            local["mutated_factor_four_failures"] += 1
            put_first(
                controls,
                "mutation_b_endpoint_factor_8_to_4",
                {
                    "seed": seed,
                    "i": i,
                    "left": raw_left,
                    "mutated_right": raw_right_four,
                },
            )
        raw_left_six_tau = pow(2, q[i] + 6 * tau) * pow(B, 3)
        if raw_left_six_tau > raw_right:
            put_first(
                controls,
                "mutation_b_exponent_5tau_to_6tau",
                {
                    "seed": seed,
                    "i": i,
                    "Q": q[i],
                    "tau": tau,
                    "left": raw_left_six_tau,
                    "right": raw_right,
                },
            )
        swapped_right = (
            8
            * pow(a.x_exit, 3)
            * pow(3, 3 * E)
            * pow(A, 3)
        )
        if raw_left > swapped_right:
            put_first(
                controls,
                "mutation_b_swap_O_E",
                {
                    "seed": seed,
                    "i": i,
                    "O": O,
                    "E": E,
                    "left": raw_left,
                    "mutated_right": swapped_right,
                },
            )

        # Clause (c), evaluated when its local value floor holds.  The
        # floor-funding and even-budget forms are integer comparisons.
        if all(x >= 6 for x in odd_values):
            local["tail_floor_windows"] += 1
            counts["tail_floor_windows"] += 1
            floor_ok = A * pow(18, O) <= B * pow(19, O)
            c6_integer_left = pow(2, 5 * tau) * pow(6, 3 * O)
            c6_integer_right = 8 * pow(a.x_exit, 3) * pow(19, 3 * O)
            if (
                not floor_ok
                or not (c6_integer_left < c6_integer_right)
                or not (pow(32, E) < 8 * pow(a.x_exit, 3))
                or not (pow(32, a.g) < 8 * pow(a.x_exit, 3))
            ):
                failures.append(
                    {
                        "check": "c_floor_and_even_budget",
                        "seed": seed,
                        "i": i,
                        "O": O,
                        "E": E,
                        "g": a.g,
                        "x_e": a.x_exit,
                    }
                )
            if pow(64, E) >= 8 * pow(a.x_exit, 3):
                put_first(
                    controls,
                    "mutation_c_even_base_32_to_64",
                    {
                        "seed": seed,
                        "i": i,
                        "E": E,
                        "x_e": a.x_exit,
                    },
                )

        # Clause (d)'s imported distinct-odd packing primitive, checked only
        # on its stated O>=1 domain.  The logarithmic algebra is proof-borne;
        # its integer induction inequality is N^3 <= 2^(N+3).
        distinct = len(set(odd_values)) == O
        if O >= 1 and distinct:
            local["packing_windows"] += 1
            counts["packing_windows"] += 1
            packing = Fraction(1, 1)
            for h in range(1, O + 1):
                packing *= Fraction(6 * h - 2, 6 * h - 3)
            funding = Fraction(A, B)
            if funding > packing or pow(O, 3) > pow(2, O + 3):
                failures.append(
                    {
                        "check": "d_packing_and_log_bound",
                        "seed": seed,
                        "i": i,
                        "O": O,
                        "funding": str(funding),
                        "packing": str(packing),
                    }
                )
            if funding > 1:
                put_first(
                    controls,
                    "mutation_d_funding_bound_to_one",
                    {
                        "seed": seed,
                        "i": i,
                        "O": O,
                        "funding": str(funding),
                    },
                )

        # Clause (e)'s per-anchor canonical witness and telescope.  Its H1
        # TENDING quantifier is not inferred from this finite computation.
        if pd[i]:
            next_pd = next(
                (j for j in range(i + 1, len(chain)) if pd[j]),
                None,
            )
            if jstar != next_pd:
                failures.append(
                    {
                        "check": "e_next_pd_anchor",
                        "seed": seed,
                        "i": i,
                        "jstar": jstar,
                        "next_pd": next_pd,
                    }
                )
            if i + 1 != jstar:
                put_first(
                    controls,
                    "mutation_e_next_anchor_instead_of_next_pd",
                    {
                        "seed": seed,
                        "i": i,
                        "next_anchor": i + 1,
                        "next_pd": jstar,
                    },
                )
            score_drop = scores[i] - scores[jstar]
            if score_drop != 5 * a.d - q[i] or score_drop < 0:
                failures.append(
                    {
                        "check": "e_score_drop",
                        "seed": seed,
                        "i": i,
                        "drop": score_drop,
                        "formula": 5 * a.d - q[i],
                    }
                )

            # Attack the author's disabled reciprocal-c6 predicate exactly.
            if all(x >= 6 for x in all_values):
                wrong_left = pow(2, q[i]) * pow(19, 3 * tau)
                wrong_right = (
                    8 * pow(a.x_exit, 3) * pow(6, 3 * tau)
                )
                if wrong_left > wrong_right:
                    put_first(
                        controls,
                        "author_eq21_pinch_counterexample",
                        {
                            "seed": seed,
                            "i": i,
                            "r": a.r,
                            "e": a.e,
                            "jstar": jstar,
                            "d": a.d,
                            "Q": q[i],
                            "tau": tau,
                            "x_e": a.x_exit,
                            "window_values": all_values,
                            "coded_left": wrong_left,
                            "coded_right": wrong_right,
                        },
                    )

    # Telescope every maximal chain of consecutive pd-anchor edges with Q>0.
    pd_indices = [i for i, value in enumerate(pd) if value]
    segment_start: int | None = None
    subtotal = 0
    for u, v in zip(pd_indices, pd_indices[1:]):
        if q[u] == 0:
            segment_start = None
            subtotal = 0
            continue
        if segment_start is None:
            segment_start = u
        subtotal += 5 * chain[u].d - q[u]
        if subtotal != scores[segment_start] - scores[v]:
            failures.append(
                {
                    "check": "e_telescope",
                    "seed": seed,
                    "segment_start": segment_start,
                    "end": v,
                    "subtotal": subtotal,
                    "endpoint_drop": scores[segment_start] - scores[v],
                }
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
                {
                    "check": "a_seed_9_boundary",
                    "anchor": asdict(chain[0]),
                    "Q": q[0],
                    "pd": pd[0],
                }
            )
        else:
            put_first(
                controls,
                "a_seed_9_pd_hypothesis_necessary",
                {"seed": 9, "r": 0, "d": 1, "Q": 7, "pd": False},
            )
    return local


def constant_certificates() -> dict[str, bool]:
    """Exact integer forms of every logarithmic constant comparison used."""
    return {
        "c_positive_3cubed_lt_2pow5": pow(3, 3) < pow(2, 5),
        # c < 1/4, hence 5/c > 20.
        "odd_charge_ratio_above_20": pow(3, 12) > pow(2, 19),
        "c6_positive": pow(19, 3) < 32 * pow(6, 3),
        # c6 < 5/409 iff (6912/6859)^409 < 32.
        "even_improvement_above_409":
            pow(6912, 409) < 32 * pow(6859, 409),
        "kappa_above_1_over_30": pow(3, 5) < pow(2, 8),
        "log_bound_base_N_1_to_4":
            all(pow(n, 3) <= pow(2, n + 3) for n in range(1, 5)),
        "log_bound_induction_step_at_4": pow(5, 3) < 2 * pow(4, 3),
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--seed-limit", type=int, required=True)
    parser.add_argument("--hop-cap", type=int, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    if args.seed_limit < 2000:
        raise SystemExit("require seed-limit >= 2000 to exercise all controls")
    if args.hop_cap < 4:
        raise SystemExit("require hop-cap >= 4")

    skeletons = [
        pow(2, n) - c
        for n in (32, 64, 128, 256)
        for c in (1, 3, 5)
    ]
    extras = [27, 145, 703, 1915, 26623]
    seeds = list(range(1, args.seed_limit + 1))
    for seed in extras + skeletons:
        if seed not in seeds:
            seeds.append(seed)

    counts = {
        "seeds": 0,
        "anchors": 0,
        "positive_windows": 0,
        "o_zero_windows": 0,
        "tail_floor_windows": 0,
        "packing_windows": 0,
    }
    failures: list[dict[str, Any]] = []
    controls: dict[str, Any] = {}
    saturation: list[dict[str, int]] = []
    for seed in seeds:
        local = analyze_seed(seed, args.hop_cap, counts, failures, controls)
        if seed in skeletons:
            saturation.append({"seed": seed, **local})

    constants = constant_certificates()
    for name, passed in constants.items():
        if not passed:
            failures.append({"check": f"constant:{name}"})

    # A sharpened but false replacement proves the >409 comparison bites.
    if pow(6912, 451) >= 32 * pow(6859, 451):
        controls["mutation_c_ratio_above_451"] = {
            "mutated_threshold": 451,
            "certificate_that_mutation_fails":
                "6912^451 >= 32*6859^451",
        }

    required_controls = [
        "a_seed_9_pd_hypothesis_necessary",
        "mutation_a_charge_5_to_4",
        "mutation_b_endpoint_factor_8_to_4",
        "mutation_b_exponent_5tau_to_6tau",
        "mutation_b_swap_O_E",
        "mutation_c_even_base_32_to_64",
        "mutation_c_ratio_above_451",
        "boundary_d_O_zero",
        "mutation_d_funding_bound_to_one",
        "mutation_e_next_anchor_instead_of_next_pd",
        "author_eq21_pinch_counterexample",
    ]
    for name in required_controls:
        if name not in controls:
            failures.append(
                {"check": "missing_discriminating_input", "control": name}
            )
    for row in saturation:
        if (
            row["o_zero_windows"] == 0
            or row["mutated_factor_four_failures"] == 0
        ):
            failures.append(
                {
                    "check": "decorative_saturation_leg",
                    "seed": row["seed"],
                    "o_zero_windows": row["o_zero_windows"],
                    "mutated_factor_four_failures":
                        row["mutated_factor_four_failures"],
                }
            )

    result = {
        "route": {
            "author":
                "stepwise T generation + reverse suffix maxima + raw product check",
            "verifier":
                "closed anchor jumps + direct all-later maxima + endpoint telescope/LOCK reduction",
            "shared_relevant_bug_class": False,
        },
        "bounds": {
            "seed_limit": args.seed_limit,
            "hop_cap": args.hop_cap,
        },
        "counts": counts,
        "saturation_skeletons": saturation,
        "constant_certificates": constants,
        "mutation_and_boundary_inputs": controls,
        "failures": failures,
        "mathematical_clauses_sampled_pass": not failures,
        "author_evidence_finding":
            "eq21_pinch fails before the source's `or True` bypass",
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")

    print(
        "route: closed anchor jumps; direct all-later maxima; "
        "endpoint-telescope/LOCK certificate reduction"
    )
    print(
        f"bounds: seed_limit={args.seed_limit} hop_cap={args.hop_cap}"
    )
    print(
        "work: "
        + " ".join(f"{key}={value}" for key, value in counts.items())
    )
    print("saturation skeletons:")
    for row in saturation:
        print("  " + json.dumps(row, sort_keys=True))
    print("constant certificates:")
    for name in sorted(constants):
        print(f"  {name}: {constants[name]}")
    print("mutation/boundary failing inputs:")
    for name in sorted(controls):
        print(f"  {name}: {json.dumps(controls[name], sort_keys=True)}")
    if failures:
        print(f"FAIL ({len(failures)} issues)")
        for failure in failures[:50]:
            print("  " + json.dumps(failure, sort_keys=True))
        return 1
    print(
        "PASS mathematical L578 finite identities/caps/canonical windows; "
        "FINDING author eq21_pinch is decorative and its raw predicate fails"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
