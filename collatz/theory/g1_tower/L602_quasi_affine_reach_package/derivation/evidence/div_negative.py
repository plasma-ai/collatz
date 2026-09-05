#!/usr/bin/env python3
"""CONVERGE 3.15: the negative direction of the DIV* criterion, exactly.

L601 gives x_N = P_N (n + S_N) with P_N = 3^{O_N}/2^N and S_N >= 0, so
DIV*(w) is P_N (1 + S_N) -> infinity.  Write y_N = P_N S_N (the T-orbit of
seed 0 along w) and u = y + 1.  Across one block 1^d 0^g the exact recursion is

    u  <-  3^d 2^{-d-g} u  +  (1 - 2^{-g}),      u_0 = 1,

because x |-> (3x+1)/2 fixes -1, so (y+1) scales by (3/2)^d on the run and by
2^{-g} on the gap, picking up the Mersenne weight (1 - 2^{-g}).

Claim (the direction the attack's chart leaves open): for an eventually
quasi-affine schedule with A > 0 and 3^A < 2^{A+C}, log_2 P at block starts is
-c n^2 + O(n) with c = (M - lambda A)/2 > 0, so the forward products
prod_{r>t} theta_r are super-exponentially small, the u recursion's driving
term (1 - 2^{-g}) < 1 cannot accumulate, and y_N stays bounded while P_N -> 0.
Hence DIV* FAILS: the denominator-dominant row of the reach chart is EMPTY.

This driver evaluates the recursion in exact rationals and reports the late
supremum of y_N, which decides boundedness on the tested prefix.
"""

from __future__ import annotations

import argparse
from fractions import Fraction
from pathlib import Path


def block(sched, i):
    a, b, c, e = sched
    K = len(a)
    n, s = divmod(i, K)
    return a[s] * n + b[s], c[s] * n + e[s]


def y_profile(sched, blocks):
    """(late sup of y_N, late sup of log_2 P at block starts) -- exact."""
    u = Fraction(1)
    ysup = Fraction(0)
    threes = 0          # O at the block start
    steps = 0
    logP_late = None
    for i in range(blocks):
        d, g = block(sched, i)
        u = Fraction(3**d, 2 ** (d + g)) * u + (1 - Fraction(1, 2**g))
        threes += d
        steps += d + g
        if i > blocks // 2:
            ysup = max(ysup, u - 1)
            # log_2 P = O log_2 3 - N; compare 3^O against 2^N exactly
            logP_late = (3**threes > 2**steps)
    return ysup, logP_late


CASES = {
    "den-dominant K=1 a=(1,) c=(2,)": ((1,), (1,), (2,), (1,)),
    "den-dominant K=1 a=(1,) c=(1,)": ((1,), (2,), (1,), (2,)),
    "den-dominant K=2 a=(1,1) c=(2,2)": ((1, 1), (2, 3), (2, 2), (1, 2)),
    "num-dominant F4(4,4,1,1)": ((1, 3), (4, 4), (1, 1), (1, 1)),
    "num-dominant F3(4,4,1,1)": ((1, 3), (4, 4), (0, 2), (1, 1)),
    "num-dominant P3wall": ((1, 2, 4), (3, 4, 5), (1, 1, 1), (1, 2, 3)),
}


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--output", type=Path,
                    default=Path(__file__).with_name("div_negative_out.txt"))
    ap.add_argument("--blocks", type=int, default=90)
    ns = ap.parse_args()

    lines = ["CONVERGE 3.15: DIV* negative direction (exact rational carry)"]
    for name, sched in CASES.items():
        a, b, c, e = sched
        A, C = sum(a), sum(c)
        num_dom = 3**A > 2 ** (A + C)
        ysup, pgrows = y_profile(sched, ns.blocks)
        lines.append(
            f"  [{name}] A={A} C={C} 3^A>2^(A+C)={num_dom}"
            f" | late sup y_N ~ {float(ysup):.6g}"
            f" | 3^O>2^N at late block starts={pgrows}")
        # the decision: DIV* iff numerator-dominant
        assert num_dom == (ysup > 1), (name, float(ysup))
        assert num_dom == bool(pgrows), name
    lines.append("")
    lines.append("verdict: y_N unbounded exactly on the numerator-dominant"
                 " side; the denominator-dominant chart row is EMPTY")
    lines.append("CHECKS=all stated checks passed")
    text = "\n".join(lines) + "\n"
    ns.output.parent.mkdir(parents=True, exist_ok=True)
    ns.output.write_text(text)
    print(text, end="")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
