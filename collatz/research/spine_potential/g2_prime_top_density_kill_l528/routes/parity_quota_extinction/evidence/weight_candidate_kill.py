#!/usr/bin/env python3
"""Try and kill the natural inverse-Jacobian normalized edge law."""

from __future__ import annotations

from fractions import Fraction
import json
from pathlib import Path
import sys
import time


ROOT = next(
    parent for parent in Path(__file__).resolve().parents
    if (parent / "collatz" / "lemmas.md").is_file()
)
SOURCE = (
    ROOT
    / "collatz/research/spine_potential/g2_prime_top_density_kill_l528/routes"
    / "parity_quota_extinction/evidence/util/pattern_census.json"
)


def main() -> None:
    if len(sys.argv) != 2:
        raise SystemExit("REGISTERED-DOMAIN GUARD: one output path only")
    started = time.monotonic()
    census = json.loads(SOURCE.read_text())
    rows = []
    for class_row in census["rows"]:
        for rotation in class_row["rotations"]:
            pattern = [int(d) for d in rotation["pattern"]]
            weight = Fraction(1)
            for d in pattern:
                # inverse multiplier for z -> 3^d z / 2^(1+d) + 1
                weight *= Fraction(2 ** (1 + d), 3**d)
            expected = Fraction(2 ** class_row["E"], 3 ** class_row["Delta"])
            assert weight == expected
            assert weight < 1  # census contains only supercritical patterns
            rows.append(
                {
                    "pattern": pattern,
                    "rail_fixed_point": rotation["fixed_point"],
                    "cycle_weight": str(weight),
                    "cycle_weight_below_one": True,
                }
            )

    # The same local d=2 weight is assigned to the registered realized
    # twin b=1 ray.  It decays despite the exact path remaining alive.
    twin_hops = 400
    twin_weight = Fraction(8, 9) ** twin_hops
    assert twin_weight < 1
    result = {
        "probe": "inverse_Jacobian_weight_candidate",
        "edge_law": "w(d)=2^(1+d)/3^d",
        "rail_rotations_checked": len(rows),
        "all_filed_negative_rails_priced_below_one": True,
        "rows": rows,
        "twin_control": {
            "ray": "registered twin b=1, d=2 forever",
            "hops": twin_hops,
            "candidate_weight_after_hops": str(twin_weight),
            "exact_ray_alive": True,
            "spectral_decay_would_falsely_signal_extinction": True,
        },
        "candidate_faithful_for_extinction": False,
        "registered_twin_kill_fires": True,
        "elapsed_seconds": time.monotonic() - started,
    }
    Path(sys.argv[1]).write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")
    print(
        "RESULT "
        + json.dumps(
            {
                "rail_rotations_checked": len(rows),
                "all_filed_negative_rails_priced_below_one": True,
                "candidate_faithful_for_extinction": False,
                "registered_twin_kill_fires": True,
                "elapsed_seconds": result["elapsed_seconds"],
            },
            sort_keys=True,
        )
    )


if __name__ == "__main__":
    main()

