"""Lift a characteristic-two free input by exact polynomial adjugates.

Keep the full determinant, then remove only a common polynomial divisor.
This tests whether that divisor can turn the arithmetic-height problem into
a quadratic-degree problem for a lift with controlled initial l1 height.
"""

from common import require
import math
import time
from math import gcd
import flint
from mod2 import run as mod2
from common import word

flint.ctx.threads = 1
P = flint.fmpz_poly


def exact(a, b):
    q, r = divmod(a, b)
    require(not r, 'not r')
    return q


def solve_adjugate(B, rhs):
    n = len(B)
    A = [list(row) + [x] for row, x in zip(B, rhs)]
    last = P([1])
    for i in range(n - 1):
        pivot = A[i][i]
        require(pivot and abs(int(pivot[0])) == 1, 'pivot and abs(int(pivot[0])) == 1')
        for j in range(i + 1, n):
            left = A[j][i]
            for k in range(i + 1, n + 1):
                A[j][k] = exact(pivot * A[j][k] - left * A[i][k], last)
            A[j][i] = P([])
        last = pivot
    determinant = A[n - 1][n - 1]
    numerator = [P([]) for _ in range(n)]
    for i in range(n - 1, -1, -1):
        numerator[i] = exact(
            determinant * A[i][n]
            - sum((A[i][j] * numerator[j] for j in range(i + 1, n)), P([])),
            A[i][i],
        )
    require(
        all(
            (
                sum((a * x for a, x in zip(row, numerator)), P([])) == determinant * y
                for row, y in zip(B, rhs)
            )
        ),
        'all((sum((a * x for a, x in zip(row, numerator)), P([])) == determinant * y for row, y in zip(B, rhs)))',
    )
    return (determinant, numerator)


def frombits(v):
    return P([v >> j & 1 for j in range(v.bit_length())])


def run(n, name):
    start = time.monotonic()
    low = mod2(n, name)
    M = 18 * n
    eps = word(name, M + 5 * n + 10, 17)
    C = [0]
    for b in eps:
        C.append(C[-1] + b)
    u = {h: h * (h - 1) // 2 + C[M + h] - C[M] for h in range(-2 * n, n + 2)}
    a = -1 if u[-1] == 0 else 0
    pivots = [j - a for j in range(1, n + 1)]
    free = [k for k in range(1, 2 * n + 1) if k not in pivots]
    powers = {h: P([0] * e + [1]) for h, e in u.items()}
    Rbar = [P([])] + [frombits(v) for v in low['witness']]
    B = [[powers[i - k] for k in pivots] for i in range(1, n + 1)]
    rhs = [
        -sum((powers[i - k] * Rbar[k] for k in free), P([])) for i in range(1, n + 1)
    ]
    D, selected = solve_adjugate(B, rhs)
    raw = [P([]) for _ in range(2 * n + 1)]
    for k in free:
        raw[k] = D * Rbar[k]
    for k, v in zip(pivots, selected):
        raw[k] = v
    gg = P([])
    for p in raw:
        gg = gg.gcd(p)
    require(gg, 'gg')
    R = [exact(p, gg) for p in raw]
    require(
        all(
            (
                sum((powers[i - k] * R[k] for k in range(2 * n + 1)), P([])) == 0
                for i in range(1, n + 1)
            )
        ),
        'all((sum((powers[i - k] * R[k] for k in range(2 * n + 1)), P([])) == 0 for i in range(1, n + 1)))',
    )
    tag = sum((int(R[k][0]) for k in range(2 * n + 1) if u[n + 1 - k] == 0))
    require(tag % 2 == 1, 'tag % 2 == 1')
    degree = max((p.degree() for p in R))
    d0 = low['min_odd_degree']
    Cbound = n * math.factorial(n) * (d0 + 1)
    require(
        max((sum((abs(int(x)) for x in p)) for p in raw)) <= Cbound,
        'max((sum((abs(int(x)) for x in p)) for p in raw)) <= Cbound',
    )
    require(
        max((abs(int(x)) for p in R for x in p)) <= 2**degree * Cbound,
        'max((abs(int(x)) for p in R for x in p)) <= 2 ** degree * Cbound',
    )
    rv = []
    for p in R:
        z = 0
        for j, x in enumerate(p):
            z += int(x) * 8**j * 9 ** (degree - j)
        rv.append(z)
    gvalue = 0
    for z in rv:
        gvalue = gcd(gvalue, z)
    rv = [z // gvalue for z in rv]
    require(gvalue % 2 == 1, 'gvalue % 2 == 1')
    return dict(
        n=n,
        name=name,
        input_degree=d0,
        determinant_degree=D.degree(),
        raw_degree=max((p.degree() for p in raw)),
        gcd_degree=gg.degree(),
        primitive_degree=degree,
        degree_budget=4 * n * n,
        raw_l1_bits=max((sum((abs(int(x)) for x in p)) for p in raw)).bit_length(),
        primitive_coeff_bits=max((abs(int(x)) for p in R for x in p)).bit_length(),
        evaluated_primitive_bits=max(map(abs, rv)).bit_length(),
        paid_R_bits=(9 ** (n * n + 1) * 2 ** (16 * n * n)).bit_length(),
        primitive_tag=str(tag),
        gcd_constant=str(gg[0]),
        vector=rv,
        seconds=round(time.monotonic() - start, 3),
    )
