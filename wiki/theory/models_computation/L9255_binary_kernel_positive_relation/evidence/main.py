"""Exact Farkas and signed-selector certificates for L9255.
uv run --no-sync python wiki/theory/models_computation/L9255_binary_kernel_positive_relation/evidence/main.py
Python integers only; under one second. Checks the complete displayed word,
all positive row-space entries and the signed repair. No infinite inference.
"""

from __future__ import annotations

from tools import Checker, evidence_parser


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    c = Checker()
    m = 7
    e = list(map(int, '0000001001010111011111'))
    w = [-29, -4, -3, 19, 25, 12]
    M = [[e[i + j] - e[i] for i in range(16)] for j in range(1, m)]
    margins = [sum(w[j] * M[j][i] for j in range(6)) for i in range(16)]
    c.check(
        'strict Farkas witness',
        margins == [12, 25, 19, 9, 21, 2, 2, 27, 5, 32, 12, 4, 1, 3, 4, 29]
        and min(margins) > 0,
    )
    g = [0] * 16
    g[0] = -1
    g[3] = g[13] = 1
    c.check(
        'signed kernel member',
        all(sum(x * y for x, y in zip(row, g)) == 0 for row in M),
    )
    num = sum(g[i] * 243**i * 128 ** (15 - i) for i in range(16))
    c.check('signed separation', 106 * abs(num) * 243**m > 3 * 128 ** (m + 15))
    return c.finish()


if __name__ == '__main__':
    raise SystemExit(main())
