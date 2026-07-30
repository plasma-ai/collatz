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
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2) + "\n")
    print(f"PASS specification clauses: {len(REQUIRED_PHRASES)} required clauses present")
    print("PASS sign control: plus seed -1; twin seed +1; twin cycle 5->7->10->5")
    print("PASS ghost fails exact +1 carry at first marked transition: 12 != 13")
    print("PASS sign-blind mutation fired")
    print(f"PASS wrote {args.output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

