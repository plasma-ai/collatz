"""Exact min/max assignment witness for the rowwise tropical sandwich.

Nonzero coordinates are the n+1 consecutive columns. The min-plus Cramer
identity proves every row has a repeated minimum for each valuation.
"""

from __future__ import annotations

import json
import math
import sys

from util.algebra import require, setup


def witness(name, n):
    M, eps, u, c = setup(name, n)
    cols = list(range(c, c + n + 1))
    vlo = []
    vhi = []
    for deleted in range(n + 1):
        ks = [k for j, k in enumerate(cols) if j != deleted]
        vlo.append(sum((u(i - k) for i, k in enumerate(ks, 1))))
        vhi.append(sum((u(i - k) for i, k in enumerate(reversed(ks), 1))))
    av = [v - min(vlo) for v in vlo]
    bv = [max(vhi) - v for v in vhi]
    for i in range(1, n + 1):
        vals2 = [a + u(i - k) for k, a in zip(cols, av)]
        vals3 = [b - u(i - k) for k, b in zip(cols, bv)]
        require(vals2.count(min(vals2)) >= 2, 'exact certificate obligation')
        require(vals3.count(min(vals3)) >= 2, 'exact certificate obligation')
    scale = max((a + b for a, b in zip(av, bv)))
    T = math.log2(9) * scale
    return dict(
        word=name,
        n=n,
        c=c,
        scale=scale,
        height_bits=T,
        height_over_n2=T / n**2,
        a=[3 * a for a in av],
        b=[2 * b for b in bv],
        terminal_a=3 * av[-1],
    )


if __name__ == '__main__':
    for n in map(int, sys.argv[2].split(',')):
        print(json.dumps(witness(sys.argv[1], n)), flush=True)
