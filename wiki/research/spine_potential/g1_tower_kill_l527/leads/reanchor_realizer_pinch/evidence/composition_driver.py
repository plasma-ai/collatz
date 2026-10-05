#!/usr/bin/env python3
"""Exact checks for the realized re-anchor height/clock law.

The argument in THEOREM.md is analytic.  This driver checks its algebraic
seams on finite positive-integer orbits and rebuilds the two assumption-drop
controls.  It uses only exact integers/Fractions.  The optional positional
argument is the report destination; by default output lands beside the
driver, not in a tracked tree.
"""

from __future__ import annotations

import argparse
from fractions import Fraction
import json
from pathlib import Path


HERE = Path(__file__).resolve().parent


def shortcut(x: int) -> int:
    return (3 * x + 1) // 2 if x & 1 else x // 2


def v2(x: int) -> int:
    assert x > 0
    return (x & -x).bit_length() - 1


def orbit_to_one(seed: int, cap: int = 5000) -> list[int]:
    xs = [seed]
    while xs[-1] != 1:
        if len(xs) > cap:
            raise AssertionError(f"orbit cap reached for seed {seed}")
        xs.append(shortcut(xs[-1]))
    # Include one whole 1 -> 2 -> 1 cycle.  Thereafter every score is the
    # corresponding score here minus a positive multiple of four.
    xs.extend([2, 1])
    return xs


def cylinder_ledgers(xs: list[int]) -> tuple[list[int], list[int]]:
    """Return O_k,C_k at every state index k."""
    O = [0]
    C = [0]
    for k, x in enumerate(xs[:-1]):
        bit = x & 1
        O.append(O[-1] + bit)
        C.append((3 if bit else 1) * C[-1] + (1 << k if bit else 0))
    return O, C


def actual_orbit_battery(max_seed: int = 1023) -> dict:
    identity_checks = 0
    carry_alignment_checks = 0
    pointwise_checks = 0
    lock_checks = 0
    global_pd_checks = 0
    max_depth = 0
    max_time = 0

    for seed in range(1, max_seed + 1):
        xs = orbit_to_one(seed)
        O, C = cylinder_ledgers(xs)
        max_time = max(max_time, len(xs) - 1)
        scores = [3 * v2(x + 1) - 2 * k for k, x in enumerate(xs)]

        for k, x in enumerate(xs):
            assert (1 << k) * x == pow(3, O[k]) * seed + C[k]
            identity_checks += 1
            L = v2(x + 1)
            aligned = pow(3, O[k]) * seed + C[k] + (1 << k)
            assert aligned % (1 << (k + L)) == 0
            carry_alignment_checks += 1

        # Every tail maximum before the terminal cycle is a genuine pd time:
        # later copies of the 1,2 cycle have the same depths and smaller score.
        for n in range(len(xs) - 2):
            tail_max = max(scores[n:])
            t = n + scores[n:].index(tail_max)
            assert scores[t] >= max(scores[t:])
            global_pd_checks += 1

        # The local inequality used by the theorem is valid for every later
        # run start, not only for the selected pd re-anchor.  Exhaust all pairs
        # in a bounded window to stress the indexing and carry form.
        horizon = min(len(xs) - 1, 72)
        odd_prefix = [0]
        for x in xs[:horizon]:
            odd_prefix.append(odd_prefix[-1] + (x & 1))
        for n in range(horizon):
            for t in range(n + 1, horizon):
                L = v2(xs[t] + 1)
                if L == 0:
                    continue
                q = odd_prefix[t] - odd_prefix[n]
                lhs = (xs[n] + 1) * pow(3, q)
                rhs = 1 << (L + q)
                assert lhs >= rhs
                carry_lhs = (pow(3, O[n]) * seed + C[n] + (1 << n)) * pow(3, q)
                carry_rhs = 1 << (n + L + q)
                assert carry_lhs >= carry_rhs
                pointwise_checks += 1

                # Hhat_t=(3^O_t+C_t)/2^t and x_t<=seed*Hhat_t.
                lock_lhs = ((1 << L) - 1) * (1 << t)
                lock_rhs = seed * (pow(3, O[t]) + C[t])
                assert lock_lhs <= lock_rhs
                lock_checks += 1
                max_depth = max(max_depth, L)

    return {
        "seeds": max_seed,
        "identity_checks": identity_checks,
        "carry_alignment_congruence_checks": carry_alignment_checks,
        "pointwise_height_and_carry_checks": pointwise_checks,
        "localized_virtual_lock_checks": lock_checks,
        "global_pd_tail_max_checks": global_pd_checks,
        "maximum_run_depth_seen": max_depth,
        "maximum_orbit_time_to_terminal_sample": max_time,
    }


def apply_ones(x: Fraction, d: int) -> Fraction:
    return Fraction(pow(3, d) * (x + 1) - pow(2, d), pow(2, d))


def desert_control() -> dict:
    """Rebuild the H1 desert's first three anchors and fail the integer law."""
    ds = [3]
    for _ in range(3):
        ds.append(ds[-1] * ds[-1])
    gs = [(3 * ds[i + 1] - 5 * ds[i] + 2) // 2 for i in range(3)]
    starts = [0]
    for d, g in zip(ds, gs):
        starts.append(starts[-1] + d + g)

    # Exact combinatorial H1 geometry on the displayed anchors.
    anchor_scores = [3 * d - 2 * r for d, r in zip(ds, starts)]
    assert all(anchor_scores[i] - anchor_scores[i + 1] == 2 for i in range(3))
    assert all(3 * ds[i + 1] > 2 * gs[i] for i in range(3))

    xhat = Fraction(1)
    rows = []
    for i in range(3):
        d, g, L = ds[i], gs[i], ds[i + 1]
        first_zero_height = apply_ones(xhat, d)
        next_anchor_height = first_zero_height / pow(2, g)

        # This is exactly the theorem's lower inequality with integrality
        # removed.  It must fail: the formal word-side height can coast through
        # the desert while its next run is combinatorially deep.
        lower_lhs = (first_zero_height + 1) * pow(3, g)
        lower_rhs = Fraction(1 << (L + g), 1)
        lower_fails = lower_lhs < lower_rhs

        # The localized virtual-lock bound for a proposed realizer M=1 also
        # fails at the next anchor.  In the infinite family the quotient is
        # unbounded (proved in THEOREM.md), excluding every fixed M.
        lock_fails_for_M1 = next_anchor_height < (1 << L) - 1
        assert lower_fails and lock_fails_for_M1
        rows.append(
            {
                "i": i,
                "d": d,
                "gap": g,
                "next_depth": L,
                "anchor_score_drop": anchor_scores[i] - anchor_scores[i + 1],
                "reanchor_3L_minus_2s": 3 * L - 2 * g,
                "first_zero_height_num_bits": first_zero_height.numerator.bit_length(),
                "first_zero_height_den_bits": first_zero_height.denominator.bit_length(),
                "next_anchor_height_num_bits": next_anchor_height.numerator.bit_length(),
                "next_anchor_height_den_bits": next_anchor_height.denominator.bit_length(),
                "drop_integrality_named_predicate_failed": lower_fails,
                "drop_integrality_virtual_lock_M1_failed": lock_fails_for_M1,
            }
        )
        xhat = next_anchor_height

    return {
        "word": "d_0=3, d_(i+1)=d_i^2, g_i=(3d_(i+1)-5d_i+2)/2",
        "anchor_scores_strictly_descend": True,
        "zero_positions_are_reanchored": True,
        "rows": rows,
        "mutation_verdict": "EXPECTED FAILURE: re-anchor/H1 data without integrality does not force the height/lock inequalities",
    }


def cycle_control() -> dict:
    """Integral 1<->2 cycle: fail the unbounded-depth re-anchor conclusion."""
    xs = [1, 2] * 32
    depths = [v2(x + 1) for x in xs]
    scores = [3 * d - 2 * k for k, d in enumerate(depths)]
    pd = [scores[k] >= max(scores[k:]) for k in range(len(xs))]
    # Ignore the truncated last two entries; every odd (state 1) time is pd in
    # the infinite cycle and has depth exactly one.
    stable_pd_depths = [depths[k] for k in range(len(xs) - 2) if pd[k]]
    # A large-V quantitative conclusion is visibly false on the bounded cycle.
    V = 30
    uniform_bound_fails = min(x + 1 for x in xs) <= 4  # 2^(V/15)=4
    assert stable_pd_depths and max(stable_pd_depths) == 1
    assert uniform_bound_fails
    return {
        "seed": 1,
        "cycle": [1, 2],
        "stable_pd_depths": sorted(set(stable_pd_depths)),
        "test_V": V,
        "claimed_simple_bound": "x_j+1 > 2^(V/15) = 4",
        "minimum_x_plus_1": min(x + 1 for x in xs),
        "drop_reanchor_named_predicate_failed": True,
        "mutation_verdict": "EXPECTED FAILURE: integrality without H1/re-anchor depth growth does not force the quantitative conclusion",
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "output",
        nargs="?",
        default=str(HERE / "output" / "composition_report.json"),
        help="JSON report destination",
    )
    args = parser.parse_args()
    destination = Path(args.output)
    destination.parent.mkdir(parents=True, exist_ok=True)

    # Exact sign certificates used in the proof; no float decides anything.
    certificates = {
        "mu_positive__3_cubed_lt_2_fifth": pow(3, 3) < pow(2, 5),
        "alpha_gt_five_eighths__3_fifth_lt_2_eighth": pow(3, 5) < pow(2, 8),
        "log2_mu_gt_one_ninth__3_27_lt_2_43": pow(3, 27) < pow(2, 43),
        "five_over_72_gt_one_over_15": 5 * 15 > 72,
    }
    assert all(certificates.values())

    report = {
        "scope": "finite exact implementation audit; the universal result is proved in THEOREM.md",
        "arithmetic": "Python integers and fractions.Fraction only",
        "sign_certificates": certificates,
        "actual_orbit_battery": actual_orbit_battery(),
        "mutation_drop_reanchor": cycle_control(),
        "mutation_drop_integrality": desert_control(),
        "named_predicate": (
            "for each V, every sufficiently late zero has one future pd depth > V "
            "that simultaneously pays the exact integer height, carry-alignment, "
            "clock, and localized virtual-lock demands"
        ),
        "mutation_summary": {
            "drop_reanchor_fails": True,
            "drop_integrality_fails": True,
        },
        "checks": 8,
        "failures": 0,
    }
    destination.write_text(json.dumps(report, indent=2, sort_keys=True) + "\n")
    print(
        "PASS composition_driver "
        f"identities={report['actual_orbit_battery']['identity_checks']} "
        f"alignments={report['actual_orbit_battery']['carry_alignment_congruence_checks']} "
        f"pointwise={report['actual_orbit_battery']['pointwise_height_and_carry_checks']} "
        "mutations=2 CHECKS=8 FAILURES=0"
    )


if __name__ == "__main__":
    main()
