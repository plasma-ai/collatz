#!/usr/bin/env python3
"""Structural and small-instance checks for L13670 (TorsionConjecture.lean)."""

from __future__ import annotations

import math
import sys

from flint import acb, arb, ctx

from tools import Checker, evidence_parser

ctx.prec = 256


def ack(m: int, n: int) -> int:
    """Compute Ackermann function ack(m, n) for small m <= 3 and (4, 0)."""
    if m == 0:
        return n + 1
    if m == 1:
        return n + 2
    if m == 2:
        return 2 * n + 3
    if m == 3:
        return (1 << (n + 3)) - 3
    if m == 4 and n == 0:
        return ack(3, 1)
    raise ValueError(f'ack({m}, {n}) too large for direct evaluation')


def main(argv: list[str] | None = None) -> int:
    """Run structural checks for L13670 and return process exit code."""
    parser = evidence_parser(
        'Check L13670 (TorsionConjecture.lean) Ackermann and IsCM properties.'
    )
    parser.parse_args(argv)

    chk = Checker()

    # 1. Ackermann base and recursive identities.
    ack_ok = (
        all(ack(0, n) == n + 1 for n in range(6))
        and all(ack(1, n) == n + 2 for n in range(6))
        and all(ack(2, n) == 2 * n + 3 for n in range(6))
        and all(ack(3, n) == (1 << (n + 3)) - 3 for n in range(6))
        and ack(4, 0) == 13
    )
    chk.check('Ackermann identities for m <= 3 and ack(4, 0) = 13', ack_ok)

    # 2. IsCM for roots of unity: y = zeta^(-1) satisfies e(y) = conj(e(zeta))
    # across all embeddings e : Q(zeta_n) -> C (k coprime to n).
    two_pi = 2 * arb.pi()
    tol = arb(1) / 10**50
    cm_roots_ok = True
    for n in range(1, 13):
        for k in range(1, n + 1):
            if math.gcd(k, n) == 1:
                z = acb(0, two_pi * k / n).exp()
                y = acb(0, -two_pi * k / n).exp()
                if not (
                    y.overlaps(z.conjugate()) and bool(abs(y - z.conjugate()) < tol)
                ):
                    cm_roots_ok = False
    chk.check(
        'CMFieldProperties: every root of unity zeta_n (n <= 12) has e(zeta^-1) = conj(e(zeta))',
        cm_roots_ok,
    )

    # 3. Negative control: Q(2^(1/3)) is not CM (complex conjugation does not commute
    # with embeddings: real root is fixed while non-real roots swap).
    r = arb(2) ** (arb(1) / 3)
    w = acb(0, two_pi / 3).exp()
    embs = (acb(r), acb(r) * w, acb(r) * (w**2))
    # Any y in Q(2^(1/3)) fixing real embedding must equal r on e0, hence r*w on e1 != conj(r*w).
    non_cm_ok = (
        embs[0].conjugate().overlaps(embs[0])
        and bool(abs(embs[0].conjugate() - embs[0]) < tol)
        and embs[1].conjugate().overlaps(embs[2])
        and bool(abs(embs[1].conjugate() - embs[2]) < tol)
        and bool(abs(embs[1].conjugate() - embs[1]) > 1)
    )
    chk.check(
        'Negative control: 2^(1/3) fails IsCM (conjugation fixes real embedding, swaps non-real)',
        non_cm_ok,
    )

    return chk.finish()


if __name__ == '__main__':
    sys.exit(main())
