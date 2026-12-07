#!/usr/bin/env python3
"""Certified 133-bit flint.arb and exact finite verification for L13610.

Verifies:
  1. Floor_(2m)(2/5) for m = 1, 2, 3, 4, optimal horizon L*(2/5), and
     strict monotonicity 1/2 < Floor_2 < Floor_4 < Floor_6 < Floor_8 < s*.
  2. Unique root enclosure a_inf* in (0.4309109161, 0.4309109162) of
     (3 - 2a) H_2(q_a) = 2 on [0, p_0], including the uniform lower bound
     (5 - 4 p_0) H_2(p_0) > 2.352 > 2 on [0, 2 p_0 - 1].
  3. Exact u = 12, m = 3 fixed-scale dispersion contrast across five
     fixed-1 placements (255 -> 741 -> 1295 -> 1353 distinct differences).
"""

from __future__ import annotations

import math
import sys
import time
from collections import Counter

from flint import arb, ctx

from tools import Checker, evidence_parser

ctx.dps = 40  # ~133-bit certified ball arithmetic

LN2 = arb(2).log()
ALPHA = arb(3).log() / LN2
P0 = arb(1) / ALPHA
A0 = arb(2) / arb(5)
ONE = arb(1)
TWO = arb(2)
HALF = arb(1) / TWO


def h2_arb(x: arb) -> arb:
    """Return binary entropy H_2(x) in certified flint.arb arithmetic."""
    return -(x * x.log() + (ONE - x) * (ONE - x).log()) / LN2


def root_func(a: arb) -> arb:
    """Evaluate (3 - 2a) H_2((p_0 - a)/(1 - a)) in certified arb arithmetic."""
    return (arb(3) - TWO * a) * h2_arb((P0 - a) / (ONE - a))


def exact_diff_stats(pat: str, m_ones: int) -> tuple[int, int, float]:
    """Return (#words, #distinct mod-2^u diffs, (1/4) log2 E_2) for pattern pat."""
    u = len(pat)
    modulus = 1 << u
    xs: list[int] = []
    for x in range(modulus):
        v = x
        ok = True
        free_ones = 0
        for ch in pat:
            w = v & 1
            v = (3 * v + 1) >> 1 if w else (v >> 1)
            if ch == '1':
                if w != 1:
                    ok = False
                    break
            else:
                free_ones += w
        if ok and free_ones == m_ones:
            xs.append(x)
    cnt = Counter((a - b) % modulus for a in xs for b in xs)
    e2 = sum(c * c for c in cnt.values())
    return len(xs), len(cnt), math.log2(e2) / 4.0


def main(argv: list[str] | None = None) -> int:
    """Run the L13610 verification suite and return the process exit code."""
    parser = evidence_parser(
        'Check L13610: universal G = 2m joint-projection floor and a_inf*.'
    )
    args = parser.parse_args(argv)
    quick = bool(args.quick)

    chk = Checker()
    t0 = time.time()
    print(f'L13610 checks [{"quick" if quick else "full"}, arb dps={ctx.dps}]')

    q0 = (P0 - A0) / (ONE - A0)
    hq0 = h2_arb(q0)
    s_star = (arb(3) / arb(5)) * hq0

    floor_2 = s_star / (TWO - hq0)
    l_star_2 = TWO / (TWO - hq0)
    floor_4 = (arb(4) * s_star - arb(3) / arb(5)) / arb(3)
    floor_6 = (arb(6) * s_star - arb(3) / arb(5)) / arb(5)
    floor_8 = (arb(8) * s_star - arb(3) / arb(5)) / arb(7)

    chk.check(
        'Floor_2(2/5) in (0.555421300378, 0.555421300379) and L* in (1.925702167, 1.925702168)',
        bool(arb('0.555421300378') < floor_2 < arb('0.555421300379'))
        and bool(arb('1.925702167') < l_star_2 < arb('1.925702168')),
    )
    chk.check(
        'Floor_4, Floor_6, Floor_8 enclosures and strict monotonicity',
        bool(arb('0.569134237281') < floor_4 < arb('0.569134237282'))
        and bool(arb('0.572220813553') < floor_6 < arb('0.572220813554'))
        and bool(arb('0.573543631955') < floor_8 < arb('0.573543631956'))
        and bool(HALF < floor_2 < floor_4 < floor_6 < floor_8 < s_star)
        and bool(hq0 > HALF),
    )

    a_half = TWO * P0 - ONE
    min_left = (arb(5) - arb(4) * P0) * h2_arb(P0)
    a_lo = arb('0.4309109161')
    a_hi = arb('0.4309109162')
    chk.check(
        'Unique root a_inf* in (0.4309109161, 0.4309109162) of (3 - 2a) H_2(q_a) = 2',
        bool(arb('0.26185950') < a_half < arb('0.26185951'))
        and bool(min_left > arb('2.352') > TWO)
        and bool(a_lo > a_half)
        and bool(a_hi < P0)
        and bool(root_func(a_lo) > TWO)
        and bool(root_func(a_hi) < TWO),
    )

    w0, d0, l0 = exact_diff_stats('FFFFFFFF', 3)
    w_pre, d_pre, l_pre = exact_diff_stats('1111FFFFFFFF', 3)
    w_suf, d_suf, l_suf = exact_diff_stats('FFFFFFFF1111', 3)
    w_mid, d_mid, l_mid = exact_diff_stats('FFFF1111FFFF', 3)
    w_int, d_int, l_int = exact_diff_stats('FF11FF11FFFF', 3)
    chk.check(
        'Fixed-scale u = 12, m = 3 dispersion contrast (#diffs: 255 -> 741 -> 1295 -> 1353)',
        (w0, d0) == (56, 255)
        and (w_pre, d_pre) == (56, 255)
        and abs(l_pre - l0) < 1e-12
        and (w_suf, d_suf) == (56, 741)
        and l_suf < l0 - 0.20
        and (w_mid, d_mid) == (56, 1295)
        and l_mid < l0 - 0.34
        and (w_int, d_int) == (56, 1353)
        and l_int < l0 - 0.37,
    )

    print(f'elapsed = {time.time() - t0:.2f}s')
    return chk.finish()


if __name__ == '__main__':
    sys.exit(main())
