"""Price the explicit odd multiplier at a declared exact common degree.

The declared degree is the maximum assignment weight minus the common
lowest monomial weight. No claim of optimality after polynomial cancellation
is made. Failure of this construction is only a finite-window assertion.
"""

from __future__ import annotations

import json
from fractions import Fraction

import flint
from util.algebra import log2int, require, setup


def run(n):
    M, eps, u, c = setup('tm', n)
    cols = list(range(c, 2 * n + 1))
    dp = [None] * (n + 1)
    dp[0] = (0, [])
    for k in reversed(cols):
        for i in range(n, 0, -1):
            if dp[i - 1] is not None:
                candidate = (dp[i - 1][0] + u(i - k), dp[i - 1][1] + [k])
                if dp[i] is None or candidate[0] > dp[i][0]:
                    dp[i] = candidate
    W, chosen = dp[n]
    v = n * u(1 - c)
    Wglobal = W
    pivot = cols[:n]
    subsets = [pivot]
    subsets += [pivot[:j] + pivot[j + 1 :] + [k] for k in cols[n:] for j in range(n)]
    graph_choice = max(
        subsets,
        key=lambda ss: sum(
            (u(i - k) for i, k in enumerate(sorted(ss, reverse=True), 1))
        ),
    )
    W = max(
        (
            sum((u(i - k) for i, k in enumerate(sorted(ss, reverse=True), 1)))
            for ss in subsets
        )
    )
    L = W - v
    rows = []
    S = 0
    for i in range(1, n + 1):
        us = [u(i - k) for k in cols[:n]]
        top = max(us)
        S += top
        rows.append([8**a * 9 ** (top - a) for a in us])
    det = int(flint.fmpz_mat(rows).det())
    Dq = Fraction(det, 9**S) * Fraction(9, 8) ** v
    scalar = Dq * 9**L
    require(
        scalar.denominator == 1 and scalar.numerator % 2, 'exact certificate obligation'
    )
    d = abs(scalar.numerator)
    R = 9 ** (n * n + 1) * 2 ** (16 * n * n)
    require(L == {6: 72, 12: 474, 24: 3083, 36: 9574}[n], 'declared graph degree')
    require((d <= R) == (n != 36), 'finite multiplier price verdict')
    print(
        json.dumps(
            dict(
                n=n,
                c=c,
                degree=L,
                W=W,
                v=v,
                graph_columns=sorted(graph_choice),
                global_assignment_degree=Wglobal - v,
                multiplier_bits=log2int(d),
                budget_bits=log2int(R),
                multiplier_alone_paid=d <= R,
            )
        ),
        flush=True,
    )


if __name__ == '__main__':
    for n in [6, 12, 24, 36]:
        run(n)
