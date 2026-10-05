#!/usr/bin/env python3
"""Exact corroboration of the universal 0/1 residue-family collision.

The universal assertion is proved on the parent lead page. This driver
performs finite exact checks designed to catch transcription or definition
mistakes. It uses only Python integer arithmetic.
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path


def conductor(a: int, k: int) -> int:
    return abs(2**a - 3**k)


def reading(nu: int, a: int, d: int) -> tuple[int, int, int, int]:
    """Return (Xhat, residue, lift index, exact lift count)."""
    modulus = 2**a
    xhat = (d * (nu % modulus)) % modulus
    residue, lift_index = xhat % d, xhat // d
    q, s = divmod(modulus, d)
    lift_count = q + (1 if residue < s else 0)
    return xhat, residue, lift_index, lift_count


def residue_family(nu: int, ladder: list[tuple[int, int]]) -> tuple[int, ...]:
    return tuple(reading(nu, a, conductor(a, k))[1] for a, k in ladder)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "output",
        nargs="?",
        type=Path,
        default=Path(__file__).with_name("output") / "rigidity_impossibility.json",
        help="JSON result path (default: output/ beside this script)",
    )
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    checked: list[dict[str, int]] = []

    for a in range(2, 25):
        for k in range(1, 25):
            d = conductor(a, k)
            if not (1 < d < 2**a and d % 2 == 1):
                continue
            x0, r0, i0, ell0 = reading(0, a, d)
            x1, r1, i1, ell1 = reading(1, a, d)
            ceil_ratio = (2**a + d - 1) // d
            assert (x0, r0, i0) == (0, 0, 0)
            assert (x1, r1, i1) == (d, 0, 1)
            assert ell0 >= 2
            assert ell1 >= 2
            assert ceil_ratio >= 2
            checked.append(
                {
                    "A": a,
                    "K": k,
                    "D": d,
                    "ell_at_zero": ell0,
                    "ceil_2A_over_D": ceil_ratio,
                }
            )

    assert checked, "enumeration unexpectedly found no admissible rungs"

    ladder = [(5, 3), (8, 5), (19, 12)]
    target = residue_family(0, ladder)
    fiber = [
        nu
        for nu in range(2 ** ladder[-1][0])
        if residue_family(nu, ladder) == target
    ]
    assert target == (0, 0, 0)
    assert fiber == list(range(7))
    assert residue_family(1, ladder) == target

    result = {
        "arithmetic": "exact Python integers",
        "sampled_domain": {
            "A": [2, 24],
            "K": [1, 24],
            "filter": "D=abs(2^A-3^K) odd and 1<D<2^A",
            "admissible_rungs_checked": len(checked),
        },
        "universal_collision_face": {
            "seeds": [0, 1],
            "residue_at_every_checked_rung": 0,
            "minimum_lift_count_at_zero": min(row["ell_at_zero"] for row in checked),
            "minimum_ceiling_bound": min(row["ceil_2A_over_D"] for row in checked),
        },
        "exhaustive_small_ladder": {
            "ladder": ladder,
            "modulus": 2 ** ladder[-1][0],
            "all_zero_residue_fiber": fiber,
        },
        "scope": (
            "Finite corroboration only; the universal theorem is the direct "
            "0/1 calculation on the parent lead page."
        ),
    }

    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2) + "\n")
    print(
        "PASS: checked",
        len(checked),
        "admissible rungs; exhaustive pinned-ladder zero fiber =",
        fiber,
    )
    print("WROTE", args.output)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
