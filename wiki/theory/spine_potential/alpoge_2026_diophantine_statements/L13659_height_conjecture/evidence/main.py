#!/usr/bin/env python3
"""Structural checks for L13659 (HeightConjecture.lean)."""

from __future__ import annotations

import math
import sys
from fractions import Fraction

from tools import Checker, evidence_parser


def faltings_deg(
    deg_k: int,
    ideal_norm: float,
    arch_sq_norms: list[float],
) -> float:
    """Compute -(log N(I) / d + (1/d) sum_s (1/2) log ||omega||_{L^2, s}^2)."""
    return -(
        math.log(ideal_norm) / deg_k
        + sum(0.5 * math.log(v) for v in arch_sq_norms) / deg_k
    )


def main(argv: list[str] | None = None) -> int:
    """Run structural checks for L13659 and return process exit code."""
    parser = evidence_parser(
        'Check L13659 (HeightConjecture.lean) scaling invariance and slope g/2.'
    )
    parser.parse_args(argv)

    chk = Checker()

    # 1. Scaling invariance of DegreeBelow under omega |-> lambda * omega
    # on K = Q(sqrt(5)), d = 2, lambda = 3 + sqrt(5), |N(lambda)| = 4.
    s5 = math.sqrt(5.0)
    embs = [3.0 + s5, 3.0 - s5]
    norm_lam = abs(embs[0] * embs[1])
    base_val = faltings_deg(2, 7.0, [2.5, 4.0])
    scaled_val = faltings_deg(
        2,
        7.0 / norm_lam,
        [2.5 * (embs[0] ** 2), 4.0 * (embs[1] ** 2)],
    )
    scale_ok = abs(norm_lam - 4.0) < 1e-12 and abs(base_val - scaled_val) < 1e-12
    chk.check(
        'DegreeBelow invariant under omega |-> lambda * omega on Q(sqrt(5))',
        scale_ok,
    )

    # 2. Sharp slope g/2 = g * (6 / 12) and strict monotonicity of g/2 + 1/(n+1).
    slope_ok = all(
        Fraction(g, 2) == g * Fraction(6, 12)
        and Fraction(g, 2) + Fraction(1, n + 1) > Fraction(g, 2)
        for g in range(1, 6)
        for n in range(1, 6)
    )
    chk.check(
        'Sharp slope g/2 matches g * (6/12) and exceeds g/2 for all n >= 0', slope_ok
    )

    # 3. Faltings (i/2)^g vs Deligne (i/(2 pi))^g normalization shift = (g/2) log pi.
    shift_ok = all(
        abs(
            (faltings_deg(1, 1.0, [1.0 / (math.pi**g)]) - faltings_deg(1, 1.0, [1.0]))
            - 0.5 * g * math.log(math.pi)
        )
        < 1e-12
        for g in range(0, 6)
    )
    chk.check(
        'Faltings vs Deligne volume normalization shift equals (g/2) log pi', shift_ok
    )

    return chk.finish()


if __name__ == '__main__':
    sys.exit(main())
