#!/usr/bin/env python3
"""Executable controls for TRANSFER_SPEC.md.

Checks the exact plus/twin sign control, the first-step ghost exclusion, and
the presence of every required scope/sign/ghost clause in the specification.
The mutation makes the transfer sign-blind and must be contradicted by the
twin fixed point.
"""

from __future__ import annotations

import argparse
import json
from fractions import Fraction
from pathlib import Path


REQUIRED_PHRASES = [
    "every infinite adaptive word",
    "No finite-profile or almost-everywhere substitute",
    "Archimedean input",
    "2-adic output",
    "lifted endpoint",
    "On high lift",
    "On low lift",
    "correct sign, anchor, and integer lift",
    "The sign-site",
    "L683 has no twin counterpart",
    "Ghost answer",
    "Divergence is consumed once",
    "uniform adaptive coset/anchored floor is open",
]


def shortcut_twin(x: int) -> int:
    return (3 * x - 1) // 2 if x & 1 else x // 2


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--spec",
        type=Path,
        default=Path(__file__).with_name("TRANSFER_SPEC.md"),
    )
    parser.add_argument(
        "--output",
        type=Path,
        default=Path(__file__).with_name("spec_controls_results.json"),
    )
    args = parser.parse_args()
    text = args.spec.read_text()
    normalized = " ".join(text.split())
    missing = [phrase for phrase in REQUIRED_PHRASES if " ".join(phrase.split()) not in normalized]
    assert not missing, missing

    plus_fixed = Fraction(-1)
    twin_fixed = Fraction(1)
    assert 8 * plus_fixed == 9 * plus_fixed + 1
    assert 8 * twin_fixed == 9 * twin_fixed - 1
    assert plus_fixed != twin_fixed

    cycle = [5]
    for _ in range(3):
        cycle.append(shortcut_twin(cycle[-1]))
    assert cycle == [5, 7, 10, 5]

    # L34's explicit size ray starts 4 -> 6 while its abstract itinerary
    # marks an odd step.  It fails the exact +1 affine relation immediately.
    ghost_lhs = 2 * 6
    ghost_rhs = 3 * 4 + 1
    assert ghost_lhs != ghost_rhs

    # Firing mutation: a sign-blind transfer would use the plus fixed point
    # for the twin.  The twin recurrence rejects it.
    sign_blind_mutation_holds = 8 * plus_fixed == 9 * plus_fixed - 1
    assert not sign_blind_mutation_holds

    # Reconciliation controls for the old CAP filing.  With gamma=1/4,
    # h=1, K=1, p(K)=2^K and Phi(n)=2^(1+n/4), fourth powers avoid
    # radicals and give Phi(2)^4=64 < (2^1+2)^4=256.  Thus an every-K
    # non-firing claim is false.  The boundary Phi(n)=2^n gives equality.
    cap_mutation = {
        "gamma": "1/4",
        "h": 1,
        "K": 1,
        "p_K": 2,
        "phi_p_fourth_power": 64,
        "threshold_fourth_power": 256,
    }
    assert cap_mutation["phi_p_fourth_power"] < cap_mutation["threshold_fourth_power"]
    assert 2**2 == 2**1 + 2

    # A period has at most one length-K factor per cyclic starting position.
    # This member has positive drift but bounded memberwise complexity, so
    # family cardinality cannot be transported to each member.
    period = "10" + "110" * 3
    assert len(period) == 11 and period.count("1") == 7
    assert 3**7 > 2**11

    result = {
        "result": "PASS",
        "required_spec_clauses": len(REQUIRED_PHRASES),
        "missing": missing,
        "sign_control": {
            "plus_fixed_seed": -1,
            "twin_fixed_seed": 1,
            "twin_cycle": cycle,
        },
        "ghost_control": {
            "claimed_marked_transition": [4, 6],
            "2*x_next": ghost_lhs,
            "3*x+1": ghost_rhs,
            "fails_exact_carry_input": True,
        },
        "mutation": {
            "claim": "the plus seed -1 also satisfies the twin recurrence",
            "status": "FIRED",
        },
        "cap_reconciliation": {
            "every_K_mutation": cap_mutation,
            "strict_boundary": {"phi_p": 4, "threshold": 4},
            "survivor": "eventual finite localization only",
        },
        "memberwise_transport_control": {
            "period": period,
            "ones": 7,
            "length": 11,
            "positive_drift": True,
            "subword_complexity_upper_bound": 11,
        },
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2) + "\n")
    print(f"PASS specification clauses: {len(REQUIRED_PHRASES)} required clauses present")
    print("PASS sign control: plus seed -1; twin seed +1; twin cycle 5->7->10->5")
    print("PASS ghost fails exact +1 carry at first marked transition: 12 != 13")
    print("PASS sign-blind mutation fired")
    print("PASS CAP every-K mutation: 64 < 256; strict boundary: 4 = 4")
    print("PASS memberwise transport control: period 11, 7 ones, 3^7 > 2^11")
    print(f"PASS wrote {args.output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
