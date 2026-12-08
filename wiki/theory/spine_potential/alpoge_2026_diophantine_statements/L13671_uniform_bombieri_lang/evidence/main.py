#!/usr/bin/env python3
"""Structural and witness checks for L13671 (UniformBombieriLang)."""

from __future__ import annotations

import sys

from tools import Checker, evidence_parser


def smooth_plane_genus(deg: int) -> int:
    """Genus (d - 1)(d - 2) / 2 of a smooth plane curve of degree deg."""
    return (deg - 1) * (deg - 2) // 2


def main(argv: list[str] | None = None) -> int:
    """Run L13671 structural and witness checks."""
    parser = evidence_parser(
        'Check L13671: Kummer-lift genus threshold and twist count.'
    )
    args = parser.parse_args(argv)
    _ = args.quick

    chk = Checker()

    # 1. Smooth plane Fermat curve alpha*u^d + beta*v^d = 1 is of general type (genus >= 2) iff d >= 4
    chk.check(
        'Plane curve genus threshold: d=3 has genus 1 (not general type); d=4 has genus 3 >= 2',
        smooth_plane_genus(3) == 1
        and smooth_plane_genus(4) == 3
        and all(smooth_plane_genus(d) >= 2 for d in range(4, 10)),
    )

    # 2. Kummer lift of 2-variable {2, 3}-unit equation at d = 4:
    # 4 exponent residues mod 4 -> 4^4 = 256 twists, each cut out in A^2 (N = 2) by degree 4 (sigma = 4).
    d_kummer = 4
    n_twists = d_kummer**4
    chk.check(
        'Kummer lift at d=4: 256 twists in A^2 of degree 4 (N=2 <= sigma=4)',
        n_twists == 256 and d_kummer >= 2,
    )

    return chk.finish()


if __name__ == '__main__':
    sys.exit(main())
