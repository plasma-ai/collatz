"""Exact fixed-transient completion tests with free nonnegative output row.

Digit matrices [[1,u_d],[0,H_d]], u_d>=0; output (1,c), c>=0.
All transient inputs are rational. Z3 QF_LRA decides unrestricted u and c.
The even row is nonnegative and has sum one, hence is strictly positive
on every positive transient vector. All tested H_d have positive row sums.
"""

from __future__ import annotations

from fractions import Fraction as Q

import z3

N = ['f', 't', '0', '1', '2']
RULES = [
    ('f', '0', '0', 'f'),
    ('f', '1', '0', 't'),
    ('f', '2', '1', 'f'),
    ('t', '0', '1', 't'),
    ('t', '1', '2', 'f'),
    ('t', '2', '2', 't'),
]
BW = {'0': 't', '1': 'ff', '2': 'ft'}
Matrix = list[list[Q]]


def matmul(A: Matrix, B: Matrix) -> Matrix:
    """Multiply two rational square matrices."""
    return [[sum(x * y for x, y in zip(row, col)) for col in zip(*B)] for row in A]


def mv(A: Matrix, v: list[Q]) -> list[Q]:
    """Apply a rational matrix to a rational vector."""
    return [sum(x * y for x, y in zip(row, v)) for row in A]


def check_transient(H: dict[str, Matrix], a: list[Q]) -> bool:
    """Check all fixed transient hypotheses before solving for the output."""
    for b, e, e2, b2 in RULES:
        left, right = matmul(H[e], H[b]), matmul(H[b2], H[e2])
        if any(x < y for lr, rr in zip(left, right) for x, y in zip(lr, rr)):
            return False
    for e, w in BW.items():
        y = a
        for b in w:
            y = mv(H[b], y)
        if any(x < z for x, z in zip(mv(H[e], a), y)):
            return False
    return all(sum(row) > 0 for M in H.values() for row in M)


def zr(q: Q) -> z3.ArithRef:
    """Transfer a rational into the exact SMT arithmetic."""
    q = Q(q)
    return z3.RealVal(f'{q.numerator}/{q.denominator}')


def dot(u: list[z3.ArithRef], v: list[Q]) -> z3.ArithRef:
    """Form a linear expression with exact rational coefficients."""
    return sum(x * zr(y) for x, y in zip(u, v))


def solve(H: dict[str, Matrix], a: list[Q]) -> tuple[str, dict[str, str] | None]:
    """Decide one fixed-transient completion without coefficient bounds."""
    d = len(a)
    s = z3.SolverFor('QF_LRA')
    s.set(timeout=15000)
    u = {b: [z3.Real(f'u_{b}_{j}') for j in range(d)] for b in N}
    c = [z3.Real(f'c_{j}') for j in range(d)]
    s.add([x >= 0 for row in u.values() for x in row] + [x >= 0 for x in c])
    for b, e, e2, b2 in RULES:
        for j in range(d):
            s.add(
                u[b][j] + dot(u[e], [row[j] for row in H[b]])
                >= u[e2][j] + dot(u[b2], [row[j] for row in H[e2]])
            )
    for e, w in BW.items():
        y = a
        inc = 0
        for b in w:
            inc += dot(u[b], y)
            y = mv(H[b], y)
        s.add(dot(u[e], a) >= inc)
    even = []
    for j in range(d):
        even.append(u['f'][j] + dot(c, [row[j] for row in H['f']]) - c[j])
        s.add(
            u['t'][j]
            - u['2'][j]
            + dot(c, [H['t'][i][j] - H['2'][i][j] for i in range(d)])
            >= 0
        )
    s.add([x >= 0 for x in even])
    s.add(sum(even) == 1)
    result = s.check()
    witness = None
    if result == z3.sat:
        m = s.model()
        witness = {
            str(x): str(m.eval(x, model_completion=True))
            for row in u.values()
            for x in row
        }
        witness.update({str(x): str(m.eval(x, model_completion=True)) for x in c})
    return str(result), witness


def wp(p: tuple[int, ...], lam: Q) -> Matrix:
    """Return the specified rational multiple of a permutation matrix."""
    d = len(p)
    return [[lam if p[j] == i else Q(0) for j in range(d)] for i in range(d)]


def probe() -> list[dict[str, object]]:
    """Recreate and decide the 90 stated rational completion problems."""
    records = []
    for d in (1, 2, 3):
        pf = tuple((j + 1) % d for j in range(d))
        pt = tuple(reversed(range(d)))
        for lam in map(Q, ('1/3', '2/3', '1', '3/2', '2')):
            for akind in (0, 1):
                a = [Q(1) if akind == 0 else Q(j + 1) for j in range(d)]
                for factor in (Q(1), Q(3, 2), Q(2)):
                    mu = max(lam, lam**2) * max(a) / sum(a) * factor
                    H = {'f': wp(pf, lam), 't': wp(pt, lam)}
                    for e in ('0', '1', '2'):
                        H[e] = [[mu] * d for _ in range(d)]
                    if not check_transient(H, a):
                        raise RuntimeError('Invalid fixed transient')
                    result, witness = solve(H, a)
                    rec = {
                        'd': d,
                        'lambda': str(lam),
                        'mu': str(mu),
                        'a': list(map(str, a)),
                        'result': result,
                        'witness': witness,
                    }
                    records.append(rec)
    return records
