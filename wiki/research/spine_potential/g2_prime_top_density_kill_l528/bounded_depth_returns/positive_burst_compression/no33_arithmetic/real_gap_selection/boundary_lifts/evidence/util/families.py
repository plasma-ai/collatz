"""Counter-test germ concentration; exact repair; and formal-section truncation."""

import sys, json
from common import *
from boundary import determinant, germ_stats
from lattices import WORDS, deep, shift
from flint import fmpq_mat


def gaussian(n, m):
    row = [ONE]
    for s in range(1, n + 1):
        row = [
            (row[j] if j < len(row) else ZERO)
            + (mono(s - j) * row[j - 1] if j else ZERO)
            for j in range(s + 1)
        ]
    return row[m]


def constant(n, j):
    return [
        (-1) ** (k - j) * mono(j * (j + n - k)) * gaussian(n, k - j)
        if j <= k <= j + n
        else ZERO
        for k in range(2 * n + 1)
    ]


def concentrated(n):
    bits = WORDS['zero'](n)
    ph = phi_bits(n, bits)
    ell = 8 * n + 3
    basis = [constant(n, j) for j in range(n + 1)]
    rows = [basis[0]] + [
        [a + mono(ell) * b for a, b in zip(basis[0], r)] for r in basis[1:]
    ]
    require(
        all((poly_kernel_ok(n, ph, r) for r in rows)),
        'all((poly_kernel_ok(n, ph, r) for r in rows))',
    )
    require(all((r[0] == ONE for r in rows)), 'all((r[0] == ONE for r in rows))')
    vals = [evaluate(r) for r in rows]
    pairs = [full_pair(n, r, bits) for r in vals]
    require(
        rank(vals) == n + 1 and rank(pairs) == 2,
        'rank(vals) == n + 1 and rank(pairs) == 2',
    )
    stats = [
        germ_stats(determinant(n, ph, rows[i], rows[j]))
        for i in range(n + 1)
        for j in range(i + 1, n + 1)
    ]
    require(
        all((s['actual'] is None or s['actual'] >= 3 * ell for s in stats)),
        "all((s['actual'] is None or s['actual'] >= 3 * ell for s in stats))",
    )
    repaired = []
    for j in range(1, n + 1):
        row = []
        for a, b in zip(rows[j], rows[0]):
            q, r = divmod(a - b, mono(ell))
            require(not r, 'not r')
            row.append(q)
        require(row == basis[j], 'row == basis[j]')
        repaired.append(row)


def section(n, name, L):
    bits = WORDS[name](n)
    ph = phi_bits(n, bits)
    m = n + 1
    b = bits[8 * n - 1]
    J = list(range(1 + b, n + 2 + b))
    require(max(J) <= 2 * n, 'max(J) <= 2 * n')
    ex = [[ph[i - k] for k in J] for i in range(1, n + 2)]
    A0 = fmpq_mat([[int(e == 0) for e in row] for row in ex])
    inv = A0.inv()
    require(
        abs(A0.det()) == 1
        and all((inv[i, j].q == 1 for i in range(m) for j in range(m))),
        'abs(A0.det()) == 1 and all((inv[i, j].q == 1 for i in range(m) for j in range(m)))',
    )
    inv = [[int(inv[i, j]) for j in range(m)] for i in range(m)]
    require(
        max((abs(a) for row in inv for a in row)) <= 1,
        'max((abs(a) for row in inv for a in row)) <= 1',
    )
    output = []
    for typ in (0, 1):
        u = [[0] * m for _ in range(L + 1)]
        for a in range(L + 1):
            rhs = [
                -int(a == ph[i]) if typ == 0 else int(i == n + 1 and a == 0)
                for i in range(1, n + 2)
            ]
            for i in range(m):
                for j in range(m):
                    e = ex[i][j]
                    if 0 < e <= a:
                        rhs[i] -= u[a - e][j]
            u[a] = [sum((inv[i][j] * rhs[j] for j in range(m))) for i in range(m)]
        row = [ZERO for _ in range(2 * n + 1)]
        row[0] = ONE if typ == 0 else ZERO
        for j, k in enumerate(J):
            row[k] = P([u[a][j] for a in range(L + 1)])
        residual = []
        for i in range(1, n + 2):
            v = sum((mono(ph[i - k]) * p for k, p in enumerate(row)), ZERO) - (
                ONE if typ == 1 and i == n + 1 else ZERO
            )
            require(
                all((v[a] == 0 for a in range(L + 1))),
                'all((v[a] == 0 for a in range(L + 1)))',
            )
            residual.append(
                min((a for a in range(v.degree() + 1) if v[a]), default=None)
            )
        r = evaluate(row)
        D = degree(row)
        H = max((abs(int(c)) for p in row for c in p.coeffs()))
        E, V = E_V(n)
        M = 8 * n
        C = sum(bits[:M])
        guaranteed = min(
            [V]
            + [
                3 * (M * (M - 1) // 2 + M * i + C + a) + 7 * (M + i)
                for i, a in enumerate(residual[:n], 1)
                if a is not None
            ]
        )
        actual_price = (
            math.log2(5) + math.log2(max((abs(x) for x in r))) + E * math.log2(3)
        )
        output.append(
            dict(
                type=typ,
                degree=D,
                log_height=math.log2(H),
                residual_orders=residual,
                old_surplus=surplus_of(n, r),
                guaranteed_precision=guaranteed,
                guaranteed_surplus=guaranteed - actual_price,
            )
        )
    return output


def boundary_failure():
    n = 2
    bits = WORDS['zero'](n)
    ph = phi_bits(n, bits)
    K = deep(n, ph, 1)
    D = deep(n, ph, 2)
    require(len(K) == 3 and len(D) == 1, 'len(K) == 3 and len(D) == 1')
    require(
        rank(D + [shift(r, 1) for r in D]) == 2,
        'rank(D + [shift(r, 1) for r in D]) == 2',
    )
