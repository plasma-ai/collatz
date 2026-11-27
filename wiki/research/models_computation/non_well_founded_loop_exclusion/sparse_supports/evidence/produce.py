"""Exact-real first test on four surviving sparse support orbits.

Each positive entry is an unrestricted real variable. Normalize a and r
to sum one, and conjugate by the positive Perron vector of F+T so that
its row sums agree. This preserves support and all certificate conditions.
Both orders of each binary pair are checked. QF_NRA timeout is per query;
unknown is not UNSAT. This program discovers, and does not certify, models.
"""

from __future__ import annotations

import json
from pathlib import Path

import z3
from util.elimination import CASES


def query(supports: tuple[int, ...]) -> dict:
    """Run one unrestricted coefficient discovery query with a fixed timeout."""
    sol = z3.SolverFor('QF_NRA')
    sol.set(timeout=8000)

    def matrix(s: int, name: str) -> list[list[z3.ArithRef]]:
        m = [
            [
                z3.Real(f'{name}{i}{j}') if s & (1 << (3 * i + j)) else z3.RealVal(0)
                for j in range(3)
            ]
            for i in range(3)
        ]
        sol.add(
            *[m[i][j] > 0 for i in range(3) for j in range(3) if s & (1 << (3 * i + j))]
        )
        return m

    F, T, A, B, C = [matrix(s, n) for s, n in zip(supports, 'FTABC')]

    def mm(
        X: list[list[z3.ArithRef]], Y: list[list[z3.ArithRef]]
    ) -> list[list[z3.ArithRef]]:
        return [
            [z3.Sum([X[i][k] * Y[k][j] for k in range(3)]) for j in range(3)]
            for i in range(3)
        ]

    def mv(X: list[list[z3.ArithRef]], a: list[z3.ArithRef]) -> list[z3.ArithRef]:
        return [z3.Sum([X[i][k] * a[k] for k in range(3)]) for i in range(3)]

    def vm(r: list[z3.ArithRef], X: list[list[z3.ArithRef]]) -> list[z3.ArithRef]:
        return [z3.Sum([r[k] * X[k][j] for k in range(3)]) for j in range(3)]

    for X, Y, Z, W in (
        (A, F, F, A),
        (B, F, T, A),
        (C, F, F, B),
        (A, T, T, B),
        (B, T, F, C),
        (C, T, T, C),
    ):
        left, right = mm(X, Y), mm(Z, W)
        sol.add(*[left[i][j] == right[i][j] for i in range(3) for j in range(3)])
    a = [z3.Real(f'a{i}') for i in range(3)]
    r = [z3.Real(f'r{i}') for i in range(3)]
    sol.add(*[x > 0 for x in a], *[x >= 0 for x in r], z3.Sum(a) == 1, z3.Sum(r) == 1)
    for X, y in ((A, mv(T, a)), (B, mv(F, mv(F, a))), (C, mv(T, mv(F, a)))):
        sol.add(*[x >= z for x, z in zip(mv(X, a), y)])
    e = [x - y for x, y in zip(vm(r, F), r)]
    o = [x - y for x, y in zip(vm(r, T), vm(r, C))]
    sol.add(*[x >= 0 for x in e + o], z3.Sum(e + o) > 0)
    binary_sums = [z3.Sum(F[i] + T[i]) for i in range(3)]
    ternary_sums = [z3.Sum(A[i] + B[i] + C[i]) for i in range(3)]
    sol.add(binary_sums[0] == binary_sums[1], binary_sums[1] == binary_sums[2])
    sol.add(ternary_sums[0] == ternary_sums[1], ternary_sums[1] == ternary_sums[2])
    result = sol.check()
    out = {
        'supports': supports,
        'result': str(result),
        'solver': z3.get_version_string(),
        'timeout_ms': 8000,
    }
    if result == z3.sat:
        out['unverified_model'] = sol.model().sexpr()
    if result == z3.unknown:
        out['reason'] = sol.reason_unknown()
    return out


def main() -> int:
    """Write all twelve nonlinear discovery decisions to disposable output."""
    output = Path(__file__).resolve().parent / 'output'
    output.mkdir(exist_ok=True)
    with (output / 'nonlinear_search.jsonl').open('w') as stream:
        for f, t, a, b, c in CASES:
            for supports in ((f, t, a, b, c), (t, f, c, b, a)):
                record = query(supports)
                line = json.dumps(record)
                print(line, flush=True)
                stream.write(line + '\n')
                stream.flush()
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
