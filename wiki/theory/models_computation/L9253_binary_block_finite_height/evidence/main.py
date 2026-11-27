"""Exact inequalities for L9253. From the repository root:
uv run --no-sync python wiki/theory/models_computation/L9253_binary_block_finite_height/evidence/main.py
Python integers only; under one second. Checks both trap endpoints, the
symmetric-square dimension, and the final integer height bound. It does not
verify the mathematical recurrence reduction or an infinite exclusion.
"""

from __future__ import annotations

from tools import Checker, evidence_parser


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    c = Checker()
    p, q, V, a, b = 243, 128, 10**100, 133, 4522
    K = 115 * V
    for m in (a, b):
        left = m ** (m + 2) * (K * p ** (2 * m + 1) + q ** (2 * m + 1)) ** 2
        right = 2 ** (2 * m - 2) * q ** (6 * m + 2)
        c.check(f'strict trap at m={m}', left < right)
    N = 2 * b + 1
    c.check('binary realization prefix', a * (a + 3) // 2 < N)
    c.check('available blocks', 3 * b + 1 == 13567)
    bound = p**a * (a + 1) ** (a + 1) * (p * (115 * V - 9) + 115 * a)
    c.check('nonzero integer smaller than its divisor', bound < q**N)
    return c.finish()


if __name__ == '__main__':
    raise SystemExit(main())
