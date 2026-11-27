"""Exact finite evidence for L5110; the general theorem has a written proof.

From the repository root:
uv run --no-sync python wiki/theory/models_computation/L5110_anchored_parity_defect/evidence/main.py

Reconstruct the complete binary model on 0,...,64 and every coefficient
identity whose endpoints lie there. Fit the integer triangular system and
check its two displayed residuals and boundary path. Also test all 494
doubling-invariant prefixes in the family described in the evidence index.
Inputs are embedded, arithmetic is integral, dependencies are the standard
library and tools.Checker, and runtime is a few seconds or less. No solver,
source document, network access or cached output is needed. No finite test
establishes the infinite formal-series lemma by itself.
"""

from itertools import product

from tools import Checker, evidence_parser


def fit(b, m):
    """Back substitution after reversing columns of the unit-triangular fit."""
    c = [0] * (m + 1)
    for i in range(m + 1):
        j = m - i
        c[j] = b[i + m + 1] - sum(c[t] * b[i + t] for t in range(j + 1, m + 1))
    return c


def residual(b, c, n):
    return b[n + len(c)] - sum(x * b[n + j] for j, x in enumerate(c))


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    check = Checker(quiet=True)
    ones = {15, 23, 30, 35, 46, 53, 60}
    b = [int(n in ones) for n in range(65)]
    check.check('zero and terminal bits', b[0] == b[1] == 0)
    for n in range(65):
        if 2 * n <= 64:
            check.check(f'doubling identity at {n}', b[2 * n] == b[n])
        if 3 * n + 2 <= 64:
            check.check(f'odd identity at {n}', b[2 * n + 1] == b[3 * n + 2])
    c = fit(b, 15)
    expected = [-1, 1] + [0] * 6 + [1] + [0] * 7
    check.check('displayed fitted coefficients', c == expected)
    check.check('all sixteen fitted rows', all(residual(b, c, i) == 0 for i in range(16)))
    check.check('earlier defect at row nineteen', residual(b, c, 19) == 1)
    check.check('parity defect at row twenty-two', residual(b, c, 22) == -2)
    path = [53, 80, 40, 20, 10, 5, 8, 4, 2, 1]
    check.check('complete boundary trajectory', all(
        ((3 * n + 1) // 2 if n % 2 else n // 2) == following
        for n, following in zip(path, path[1:])
    ))
    check.check('boundary closure contradicts assigned bits', b[53] == 1 and b[40] == 0)

    cases = 0
    for m in range(3, 16, 2):
        odd_indices = list(range(m + 2, 2 * m + 2, 2))
        for choices in product((0, 1), repeat=len(odd_indices)):
            support = {m} | {n for n, bit in zip(odd_indices, choices) if bit}
            k = min((n for n in support if m < n < 2 * m), default=None)
            if k is None:
                continue
            b = [0] * (3 * m + 1)
            for n in range(1, len(b)):
                b[n] = b[n // 2] if n % 2 == 0 else int(n in support)
            c = fit(b, m)
            check.check(f'fitted rows for case {cases}',
                        all(residual(b, c, i) == 0 for i in range(m + 1)))
            check.check(f'odd coefficients for case {cases}',
                        c[1] == 1 and all(c[j] == 0 for j in range(3, m + 1, 2)))
            check.check(f'forced defect for case {cases}', residual(b, c, k - 1) == -2)
            cases += 1
    check.check('declared finite family fully covered', cases == 494)
    print('Finite model and 494 parity instances; the infinite lemma uses the written proof.')
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
