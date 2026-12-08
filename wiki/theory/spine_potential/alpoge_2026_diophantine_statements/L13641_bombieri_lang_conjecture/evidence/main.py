#!/usr/bin/env python3
"""Structural and witness checks for L13641 (BombieriLangConjecture)."""

from __future__ import annotations

import sys

from tools import Checker, evidence_parser


def is_bounded(g: int, deg: int, l1_norm: int) -> bool:
    """Check the Bounded g P size primitive: deg P <= g and ||P||_1 <= 2^g."""
    return deg <= g and l1_norm <= (1 << g)


def main(argv: list[str] | None = None) -> int:
    """Run L13641 structural and witness checks."""
    parser = evidence_parser(
        'Check L13641: Bounded size primitive and general-type degree thresholds.'
    )
    args = parser.parse_args(argv)
    _ = args.quick

    chk = Checker()

    # 1. Fermat quartic X^4 + Y^4 - Z^4 = 0 in P^2: deg=4, l1_norm=3, genus=(4-1)(4-2)/2=3 >= 2
    quartic_genus = (4 - 1) * (4 - 2) // 2
    chk.check(
        'Fermat quartic X^4 + Y^4 - Z^4 = 0: Bounded(4) holds, Bounded(3) fails, genus = 3 >= 2',
        is_bounded(4, 4, 3) and not is_bounded(3, 4, 3) and quartic_genus == 3,
    )

    # 2. Smooth hypersurface in P^N is of general type iff d >= N + 2 (adjunction: K_X = O(d - N - 1))
    adj_ok = all(
        (d - (n_dim + 1) > 0) == (d >= n_dim + 2)
        for n_dim in range(1, 6)
        for d in range(1, 10)
    )
    chk.check(
        'Adjunction general-type threshold for smooth hypersurfaces in P^N: d >= N + 2',
        adj_ok,
    )

    # 3. Log general type on (P^1, D) with s reduced points: deg(K + D) = -2 + s > 0 iff s >= 3
    log_ok = all((-2 + s > 0) == (s >= 3) for s in range(6))
    chk.check('Log-general-type threshold on (P^1, s points): s >= 3', log_ok)

    return chk.finish()


if __name__ == '__main__':
    sys.exit(main())
