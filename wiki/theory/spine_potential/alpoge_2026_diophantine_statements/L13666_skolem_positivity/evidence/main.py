#!/usr/bin/env python3
"""Structural and small-instance checks for L13666 (SkolemPositivity.lean)."""

from __future__ import annotations

import math
import sys

from tools import Checker, evidence_parser


def recurrence_step(a: list[int], w: list[int]) -> list[int]:
    """Forward recurrence step: drop head of w and append sum_i a_i * w_i."""
    if not w:
        return []
    nxt = sum(ai * wi for ai, wi in zip(a, w))
    return [*w[1:], nxt]


def list_recurrence(a: list[int], init: list[int], m: int) -> int:
    """Compute listRecurrence a init m matching SkolemPositivity.lean."""
    w = list(init)
    for _ in range(m):
        w = recurrence_step(a, w)
    return w[0] if w else 0


def torsion_bound(d: int) -> int:
    """Compute torsionBound(d) = (2 d)^(d + 1)."""
    return (2 * d) ** (d + 1)


def skolem_period(k: int) -> int:
    """Compute skolemPeriod(k) = (torsionBound(k!))! for small k."""
    return math.factorial(torsion_bound(math.factorial(k)))


def main(argv: list[str] | None = None) -> int:
    """Run structural checks for L13666 and return process exit code."""
    parser = evidence_parser(
        'Check L13666 (SkolemPositivity.lean) recurrence conventions and instances.'
    )
    parser.parse_args(argv)

    chk = Checker()

    # 1. Forward-indexed listRecurrence: u(m+3) = 2 u(m) - u(m+1) + 3 u(m+2).
    a3 = [2, -1, 3]
    init3 = [1, 2, 5]
    seq3 = [list_recurrence(a3, init3, m) for m in range(15)]
    fwd_ok = seq3[:3] == init3 and all(
        seq3[m + 3] == 2 * seq3[m] - seq3[m + 1] + 3 * seq3[m + 2] for m in range(12)
    )
    chk.check(
        'Forward-indexed listRecurrence matches u(m+k) = sum_{i=0}^{k-1} a_i u(m+i)',
        fwd_ok,
    )

    # 2. torsionBound and skolemPeriod small values.
    per_ok = (
        torsion_bound(1) == 4
        and torsion_bound(2) == 64
        and skolem_period(0) == 24
        and skolem_period(1) == 24
        and skolem_period(1) % 2 == 0
    )
    chk.check(
        'torsionBound(1)=4, torsionBound(2)=64, skolemPeriod(0)=skolemPeriod(1)=24',
        per_ok,
    )

    # 3. Order k = 0 edge case.
    zero_ok = all(list_recurrence([], [], m) == 0 for m in range(11))
    chk.check('Order k = 0 edge case: listRecurrence [] [] m = 0', zero_ok)

    # 4. Simple positive vs oscillating recurrences.
    # u_m = 2^m + (-1)^m: chi(X) = (X - 2)(X + 1) = X^2 - X - 2 => a = [2, 1].
    pos_seq = [list_recurrence([2, 1], [2, 1], m) for m in range(20)]
    pos_ok = all(
        pos_seq[m] == (2**m) + ((-1) ** m) and pos_seq[m] * (2**m) > 0
        for m in range(20)
    )
    # v_m = (-2)^m + 1: chi(X) = (X + 2)(X - 1) = X^2 + X - 2 => a = [2, -1].
    osc_seq = [list_recurrence([2, -1], [2, -1], m) for m in range(20)]
    osc_ok = all(
        osc_seq[m] == ((-2) ** m) + 1 and (osc_seq[m] < 0) == (m % 2 == 1)
        for m in range(20)
    )
    chk.check(
        'Simple LRS: positive u_m = 2^m + (-1)^m matches dominant sign; v_m = (-2)^m + 1 oscillates',
        pos_ok and osc_ok,
    )

    return chk.finish()


if __name__ == '__main__':
    sys.exit(main())
