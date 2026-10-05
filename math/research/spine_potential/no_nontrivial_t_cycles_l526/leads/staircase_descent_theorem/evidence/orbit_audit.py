#!/usr/bin/env python3
"""Check the D1 coset invariant on every routed census lift."""

from __future__ import annotations

import argparse
import collections
import json
from pathlib import Path

import checker


def label(coord: tuple[int, int], k: int, a: int) -> tuple[int, int]:
    two, three = coord
    quotient, remainder = divmod(two, a)
    return remainder, three + quotient * k


def masses(coeff: checker.Coeff, k: int, a: int) -> dict[tuple[int, int], int]:
    out: dict[tuple[int, int], int] = collections.defaultdict(int)
    for coord, mult in coeff.items():
        out[label(coord, k, a)] += mult
    return {orbit: mult for orbit, mult in out.items() if mult}


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--checker-results", required=True, type=Path)
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()
    data = json.loads(args.checker_results.read_text())
    rows = []
    for cell in data["cells"]:
        k, a = cell["cell"]["K"], cell["cell"]["A"]
        delta = 2**a - 3**k
        for routed in cell["routed"]:
            qs = tuple(routed["positions"])
            x = routed["x"]
            initial = checker.initial_lift(qs, k, a, x)
            initial_mass = masses(initial, k, a)
            residual = checker.carry_coeff(qs, k)
            residual_mass = masses(residual, k, a)
            expected_labels = {label(coord, k, a) for coord in residual}
            assert initial_mass == residual_mass
            assert set(residual_mass) == expected_labels
            assert len(residual_mass) == k
            assert set(residual_mass.values()) == {1}
            assert all(two < a and three < k for two, three in residual)
            assert sum(abs(v) for v in residual_mass.values()) == k
            rows.append({
                "cell": cell["cell"],
                "positions": list(qs),
                "x": x,
                "initial_nonzero_D1_cosets": len(initial_mass),
                "terminal_nonzero_D1_cosets": len(residual_mass),
                "D1_l1_lower_bound": k,
                "terminal_l1": sum(abs(v) for v in residual.values()),
                "terminal_D1_irreducible": True,
            })
    output = {
        "checked_closures": len(rows),
        "all_high_pair_cosets_cancel_to_carry_masses": True,
        "all_terminal_states_have_K_distinct_unit_cosets": True,
        "all_terminal_states_D1_irreducible": True,
        "all_D1_l1_lower_bounds_attained": True,
        "rows": rows,
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(output, indent=2) + "\n")
    print(json.dumps({key: value for key, value in output.items() if key != "rows"}, indent=2))
    print("ORBIT_AUDIT_OK")


if __name__ == "__main__":
    main()
