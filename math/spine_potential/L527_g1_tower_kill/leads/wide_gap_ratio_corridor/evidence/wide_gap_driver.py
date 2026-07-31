#!/usr/bin/env python3
"""Exact calibration of the geometric wide-gap corridor.

This is an implementation audit for WIDE_GAP.md.  It deliberately uses the
carrying card's *prior* depth sum A_i.  All decisions use Python integers and
fractions.Fraction.  The optional positional argument is the JSON destination;
the default is beside this driver.
"""

from __future__ import annotations

import argparse
from fractions import Fraction
import json
from pathlib import Path


HERE = Path(__file__).resolve().parent


def floor_log2(q: Fraction) -> int:
    assert q > 0
    n, d = q.numerator, q.denominator
    k = n.bit_length() - d.bit_length()
    if k >= 0:
        if n < (d << k):
            k -= 1
    elif (n << (-k)) < d:
        k -= 1
    lo = Fraction(1 << k) if k >= 0 else Fraction(1, 1 << (-k))
    hi = Fraction(1 << (k + 1)) if k + 1 >= 0 else Fraction(1, 1 << (-k - 1))
    assert lo <= q < hi
    return k


def advance_virtual_height(x: Fraction, d: int, g: int) -> Fraction:
    """Apply a block 1^d 0^g to the affine virtual seed-one height."""
    after_ones = Fraction(pow(3, d) * (x + 1) - pow(2, d), pow(2, d))
    assert after_ones > 0
    return after_ones / pow(2, g)


def schedule_case(
    name: str,
    R: Fraction,
    beta: Fraction,
    d0: int,
    blocks: int,
    expected_sign: str,
) -> dict:
    ds = [d0]
    while len(ds) < blocks:
        ds.append((R.numerator * ds[-1]) // R.denominator)
    gs = [(beta.numerator * d) // beta.denominator for d in ds]
    assert all(ds[i + 1] > ds[i] for i in range(blocks - 1))

    A = G = 0
    H = Fraction(1)
    xhat = Fraction(1)
    rows = []
    h1_transitions = []
    pd_depth_lower_numerators = []

    for i, (d, g) in enumerate(zip(ds, gs)):
        r = A + G
        E = Fraction(pow(2, r), pow(3, A))
        if i:
            H += E
        P = Fraction(pow(3, A), pow(2, r))
        phi = Fraction(pow(2, d), 1) / (P * H)
        virtual_lock = Fraction(pow(2, d), 1) / xhat
        comparison = xhat <= 2 * P * H

        transition = None
        depth_floor_num = None
        if i + 1 < blocks:
            # D_i is the loss in the run-start score.  D_i>=0 says the
            # next start does not eclipse this start.  A pd position inside
            # this run must occur no later than D_i/5, hence its remaining
            # depth is at least (3*d_(i+1)-2*g_i)/5.
            D = 5 * d + 2 * g - 3 * ds[i + 1]
            transition = D >= 0
            depth_floor_num = 3 * ds[i + 1] - 2 * g
            h1_transitions.append(transition)
            pd_depth_lower_numerators.append(depth_floor_num)

        rows.append(
            {
                "i": i,
                "d_i": d,
                "g_i": g,
                "A_i_prior_sum": A,
                "G_i_prior_sum": G,
                "r_i": r,
                "run_start_score": 3 * d - 2 * r,
                "H1_start_transition": transition,
                "five_times_pd_depth_lower_bound": depth_floor_num,
                "floor_log2_P_i": floor_log2(P),
                "floor_log2_H_i": floor_log2(H),
                "floor_log2_Phi_i": floor_log2(phi),
                "floor_log2_virtual_lock_quotient": floor_log2(virtual_lock),
                "xhat_le_2_P_H": comparison,
                "conductor_floor_fires": pow(2, d) > pow(3, A),
            }
        )
        assert comparison
        xhat = advance_virtual_height(xhat, d, g)
        A += d
        G += g

    pd_depth_growth = all(
        a < b for a, b in zip(pd_depth_lower_numerators, pd_depth_lower_numerators[1:])
    )
    h1_holds = (
        all(h1_transitions)
        and all(n > 0 for n in pd_depth_lower_numerators)
        and pd_depth_growth
    )
    phi_change = rows[-1]["floor_log2_Phi_i"] - rows[4]["floor_log2_Phi_i"]
    lock_change = (
        rows[-1]["floor_log2_virtual_lock_quotient"]
        - rows[4]["floor_log2_virtual_lock_quotient"]
    )
    if expected_sign == "positive":
        assert h1_holds
        assert phi_change > 100 and lock_change > 100
    else:
        assert expected_sign == "negative"
        assert phi_change < -100

    return {
        "name": name,
        "parameters": {
            "R": f"{R.numerator}/{R.denominator}",
            "beta": f"{beta.numerator}/{beta.denominator}",
            "d0": d0,
            "blocks": blocks,
            "d_next": "floor(R*d_i)",
            "g_i": "floor(beta*d_i)",
        },
        "correct_asymptotic_coefficient": f"R+beta-log2(3) ({expected_sign})",
        "H1_transition_and_pd_depth_certificate": h1_holds,
        "pd_depth_lower_bound_strictly_grows": pd_depth_growth,
        "phi_floor_log2_change_from_block_4": phi_change,
        "virtual_lock_floor_log2_change_from_block_4": lock_change,
        "all_xhat_le_2_P_H": all(r["xhat_le_2_P_H"] for r in rows),
        "rows": rows,
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "output",
        nargs="?",
        default=str(HERE / "output" / "wide_gap_report.json"),
        help="JSON report destination",
    )
    args = parser.parse_args()
    destination = Path(args.output)
    destination.parent.mkdir(parents=True, exist_ok=True)

    corridor = [
        ("advertised_17_10", Fraction(17, 10), Fraction(1, 10), 100, 12),
        ("near_lower_edge", Fraction(167, 100), Fraction(1, 100), 300, 10),
        ("interior_7_4", Fraction(7, 4), Fraction(3, 20), 300, 10),
        ("near_upper_edge", Fraction(53, 30), Fraction(4, 25), 300, 10),
    ]
    cases = [
        schedule_case(name, R, beta, d0, blocks, "positive")
        for name, R, beta, d0, blocks in corridor
    ]
    control = schedule_case(
        "below_threshold_sign_control",
        Fraction(3, 2),
        Fraction(0),
        300,
        12,
        "negative",
    )

    primary = cases[0]
    primary_rows = primary["rows"]
    tail_conductor = [
        row["i"]
        for row in primary_rows
        if row["i"] >= 2 and row["conductor_floor_fires"]
    ]
    battery = {
        "H1": "holds: exact start transitions plus a growing lower bound on every pd depth",
        "DIV_star": "holds analytically because beta < log2(3)-1; see WIDE_GAP.md",
        "block_height": "FIRES, contrary to the proposed blind-spot verdict",
        "virtual_LOCK": "FIRES: xhat_i <= 2 P_i H_i makes the lock quotient at least Phi_i/2",
        "surplus_demand": (
            "not independently adjudicated here; block height and virtual LOCK already "
            "reverse the claimed all-instruments-silent verdict"
        ),
        "conductor_floor": f"tail-silent on the sampled primary schedule; tail firing indices={tail_conductor}",
        "pd_free_discharge": "inapplicable because persistent run anchors remain",
        "return_band": "inapplicable: gaps are fixed fractions rather than the return band",
        "polynomial_height": "inapplicable: the virtual height is exponential on block scale",
        "Tschakaloff_AP_quadratic": "inapplicable to geometrically varying depths",
        "measure_ramp_fiber": "inapplicable: this is not a ramp fiber",
        "chain_discharge": "inapplicable because DIV* holds",
    }

    report = {
        "scope": (
            "finite exact implementation audit for four corridor points and one sign control; "
            "the universal asymptotic argument is in WIDE_GAP.md"
        ),
        "arithmetic": "Python integers and fractions.Fraction only",
        "indexing_obstruction": (
            "A_i=sum_{h<i}d_h, so d_i/A_i tends R-1, not (R-1)/R; "
            "therefore log2(Phi_i)/A_i tends R+beta-log2(3)"
        ),
        "integer_sign_certificate": {
            "3_cubed_lt_2_fifth": pow(3, 3) < pow(2, 5),
            "meaning": "5/3-log2(3)>0",
        },
        "corridor_cases": cases,
        "below_threshold_mutation_control": control,
        "primary_battery": battery,
        "verdict": (
            "The advertised geometric wide-gap corridor is not a blind spot: block height "
            "and virtual LOCK both fire.  This does not rule out nongeometric schedules."
        ),
        "checks": 5,
        "failures": 0,
    }
    assert report["integer_sign_certificate"]["3_cubed_lt_2_fifth"]
    destination.write_text(json.dumps(report, indent=2, sort_keys=True) + "\n")
    print(
        "PASS wide_gap_driver corridor_cases=4 sign_controls=1 "
        "block_height=FIRES virtual_LOCK=FIRES CHECKS=5 FAILURES=0"
    )


if __name__ == "__main__":
    main()
