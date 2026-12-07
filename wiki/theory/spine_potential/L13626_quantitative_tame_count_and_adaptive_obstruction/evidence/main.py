#!/usr/bin/env python3
"""Certified 256-bit flint.arb verification for L13626.

Verifies:
  1. Excess-floor slope 10000/9273 in (1.0783996, 1.0783997) and strip
     inequalities Delta_1 + Delta_2 < 0, Delta_1 - Delta_2 > -1.
  2. Greedy adaptive word w^(beta) for beta in {9273/10000, 1/2, 1/5}:
     global upper bound, post-j_1 trapping strip, bit-level H(t), pd
     clearance <= 4, recurring d_j = 1, and tail-sum upper bound.
"""

from __future__ import annotations

import math
import sys
import time

from flint import arb, ctx

from tools import Checker, evidence_parser

ctx.prec = 256

LN2 = arb(2).log()
LOG2_3 = arb(3).log() / LN2
ONE = arb(1)
TWO = arb(2)


def main(argv: list[str] | None = None) -> int:
    """Run the L13626 verification suite and return the process exit code."""
    parser = evidence_parser(
        'Check L13626: L13583 excess slope and greedy adaptive word w^(beta).'
    )
    args = parser.parse_args(argv)
    quick = bool(args.quick)

    chk = Checker()
    t0 = time.time()
    min_blocks = 1500 if quick else 5000
    extra_blocks = 600 if quick else 2000
    print(f'L13626 checks [{"quick" if quick else "full"}, min_blocks={min_blocks}]')

    beta0 = arb(9273) / arb(10000)
    inv_beta0 = ONE / beta0
    delta1 = LOG2_3 - TWO
    delta2 = TWO * LOG2_3 - arb(3)
    chk.check(
        'Excess slope 10000/9273 in (1.0783996, 1.0783997) and strip inequalities',
        bool(arb('1.0783996') < inv_beta0 < arb('1.0783997'))
        and bool(delta1 + delta2 < arb(0))
        and bool(delta1 - delta2 > arb(-1)),
    )

    beta_cases: list[tuple[str, arb]] = [
        ('9273/10000', arb(9273) / arb(10000)),
        ('1/2', arb(1) / arb(2)),
        ('1/5', arb(1) / arb(5)),
    ]

    for label, beta in beta_cases:
        j0_arb = TWO / (beta * delta2 * LN2)
        j0 = math.ceil(float(j0_arb.upper()))
        r_cur = arb(0)
        j1: int | None = None
        d1_after_j1 = 0
        tail_sum = arb(0)
        j_max = max(min_blocks, j0 + extra_blocks)
        d_list: list[int] = []
        inv_ok = True

        for j in range(j_max):
            fj = (TWO / beta) * (arb(j + 2).log() / LN2)
            if not bool(r_cur <= fj + delta2):
                inv_ok = False
            is_le = bool(r_cur <= fj)
            is_gt = bool(r_cur > fj)
            if is_le == is_gt:
                inv_ok = False
            if j >= j0 and j1 is None and is_gt:
                j1 = j
            if j1 is not None and not (
                bool(fj + delta1 - delta2 < r_cur) and bool(r_cur <= fj + delta2)
            ):
                inv_ok = False
            if is_le:
                dj = 2
                r_next = r_cur + delta2
            else:
                dj = 1
                r_next = r_cur + delta1
                if j1 is not None:
                    d1_after_j1 += 1
            d_list.append(dj)
            if j1 is not None:
                h_min = r_cur if bool(r_cur <= r_next) else r_next
                if not bool(h_min > fj - ONE):
                    inv_ok = False
                tail_sum += arb(dj + 1) * (TWO ** (-beta * h_min))
            r_cur = r_next

        t_pos = 0
        anchors: list[tuple[int, int]] = []
        o_cum = 0
        bit_ok = True
        for j, dj in enumerate(d_list):
            fj = (TWO / beta) * (arb(j + 2).log() / LN2)
            anchors.append((t_pos, dj))
            for bit in [1] * dj + [0]:
                if j1 is not None and j >= j1:
                    h_t = arb(o_cum) * LOG2_3 - arb(t_pos)
                    if not bool(h_t > fj - ONE):
                        bit_ok = False
                o_cum += bit
                t_pos += 1

        pd_ok = True
        for idx, (rj, aj) in enumerate(anchors):
            for ri, ai in anchors[idx + 1 : idx + 12]:
                if 3 * ai - 2 * (ri - rj) >= 3 * aj:
                    pd_ok = False
            if idx + 1 < len(anchors) and 3 * anchors[idx + 1][1] - 2 > 4:
                pd_ok = False

        tail_ok = j1 is not None and bool(tail_sum < arb(3) * (TWO**beta) / arb(j1 + 1))
        chk.check(
            f'w^({label}): J={j_max}, j0={j0}, j1={j1}, d=1 count={d1_after_j1}, invariants & tail sum',
            inv_ok and bit_ok and pd_ok and tail_ok and d1_after_j1 > 50,
        )

    print(f'elapsed = {time.time() - t0:.2f}s')
    return chk.finish()


if __name__ == '__main__':
    sys.exit(main())
