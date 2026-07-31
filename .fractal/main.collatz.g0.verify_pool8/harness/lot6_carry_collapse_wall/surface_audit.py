#!/usr/bin/env python3
"""Page/source-coupled consequence and reproducibility audit."""

from __future__ import annotations

import argparse
import re
from pathlib import Path


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--page", type=Path, required=True)
    ap.add_argument("--evidence-index", type=Path, required=True)
    ap.add_argument("--main-source", type=Path, required=True)
    ap.add_argument("--addendum", type=Path, required=True)
    args = ap.parse_args()
    page = args.page.read_text()
    index = args.evidence_index.read_text()
    main_source = args.main_source.read_text()
    addendum = args.addendum.read_text()

    controls = re.search(r"main\.py --control \{([^}]+)\}", index)
    if not controls:
        print("SURFACE_FAIL control list absent")
        return 1
    names = [s.strip() for s in controls.group(1).split(",")]
    if names != ["shift-endpoint", "swap-endpoints", "twin-sign", "alter-period"]:
        print("SURFACE_FAIL unexpected main control list", names)
        return 1
    if "five controls" not in page or "with five controls" not in index:
        print("SURFACE_FAIL frozen control-count contradiction absent")
        return 1
    print(
        "REFUTATION control_inventory: page/index say five main.py controls; "
        f"the index command surface and implementation expose {len(names)}: {names}"
    )

    if "python3 resolve_wall.py" not in addendum:
        print("SURFACE_FAIL frozen wrong usage filename absent")
        return 1
    if (args.addendum.parent / "resolve_wall.py").exists():
        print("SURFACE_FAIL resolve_wall.py unexpectedly exists")
        return 1
    print(
        "REFUTATION rerun_filename: resolution_addendum.py advertises "
        "python3 resolve_wall.py, but no such committed sibling exists"
    )

    if r"exactly when \(M>R\)" not in page:
        print("SURFACE_FAIL cylinder iff sentence absent")
        return 1
    residues = {n % 2 for n in (1, 2)}
    if len(residues) != 2:
        print("SURFACE_FAIL internal endpoint witness")
        return 1
    print(
        "REFUTATION cylinder_iff: M=R=2 and integer interval (0,2]={1,2}; "
        "each residue mod 2 occurs once, so the residue pins although M>R is false"
    )

    polynomial_sentence = (
        r"**any" + "\n" + r"  polynomial of degree \(<c^*\) in window-bounded quantities**"
    )
    if polynomial_sentence not in page:
        print("SURFACE_FAIL polynomial consequence absent")
        return 1
    print(
        "REFUTATION polynomial_quantifier: the constant polynomial E=Delta has "
        "degree 0<c*, Delta|E, and E!=0; degree alone does not imply |E|<Delta "
        "without coefficient/term-count bounds"
    )

    # Exact member of the addendum's own bounded probe. Two factor-pairs have
    # the same scale and carry product, but neither start- nor end-point product
    # agrees. The source increments every equality without checking either.
    cycle = (23, 37, 58, 29, 46)
    if tuple((3 * z + 5) // 2 if z & 1 else z // 2 for z in cycle) != (
        37,
        58,
        29,
        46,
        23,
    ):
        print("SURFACE_FAIL q=5 witness is not a cycle")
        return 1
    # U: 23->37, S=5, (K,A)=(1,1); V: 23->58, S=25, (2,2);
    # W: 37->58, S=5, (1,1). (U,V) and (V,W) share scale (3,3).
    if not (5 * 25 == 25 * 5 == 125):
        print("SURFACE_FAIL carry product witness")
        return 1
    if (23 * 23 == 23 * 37) or (37 * 58 == 58 * 58):
        print("SURFACE_FAIL orbit-product witness")
        return 1
    if "coincidences += 1\n                        # orbit-product coincidence must accompany it" not in addendum:
        print("SURFACE_FAIL equality branch changed")
        return 1
    print(
        "REFUTATION equality_classification: q=5 cycle (23,37,58,29,46), "
        "pairs (U,V) and (V,W) have carry product 125 at scale (3,3), while "
        "start products are 529/851 and end products 2146/3364; the engine "
        "increments the equality count without testing an orbit-point product"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
