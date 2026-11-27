"""Small exact fundamental-circuit and degree-cancellation first tests.

No minimal-module, saturation, Mahler-root, or asymptotic conclusion.
"""

import itertools
import math
from flint import ctx, fmpq, fmpq_mat, fmpz_poly as P


def require(condition, message):
    if not condition:
        raise ValueError(message)


ctx.threads = 1
q = fmpq(8, 9)


def valuation(p):
    return next((i for i, a in enumerate(p.coeffs()) if a))


def run(n):
    eps = [i.bit_count() % 2 for i in range(12 * n)]
    C = [0]
    for bit in eps:
        C.append(C[-1] + bit)
    phi = lambda h: h * (h - 1) // 2 + C[8 * n + h] - C[8 * n]
    o = [n * n - k * k // 4 for k in range(2 * n + 1)]
    s = [(4 * n * n + 4 * n * k - 3 * k * k) // 4 for k in range(2 * n + 1)]
    perms = [
        (p, (-1) ** sum((p[i] > p[j] for i in range(n) for j in range(i + 1, n))))
        for p in itertools.permutations(range(n))
    ]
    cache = {}

    def minor(cols):
        if cols not in cache:
            c = {}
            for perm, sign in perms:
                e = sum((phi(i + 1 - cols[perm[i]]) for i in range(n)))
                c[e] = c.get(e, 0) + sign
            cache[cols] = P([c.get(i, 0) for i in range(max(c) + 1)])
        return cache[cols]

    def metrics(row):
        a = max((o[k] - valuation(p) for k, p in enumerate(row) if p))
        t = max(0, max((a + p.degree() - s[k] for k, p in enumerate(row) if p)))
        H = max((sum((abs(int(x)) for x in p.coeffs())) for p in row))
        span = max((p.degree() - valuation(p) for p in row if p))
        return dict(
            t=t, logH=math.log2(H), span=span, cost=2 * t * math.log2(3) + math.log2(H)
        )

    def verify(row):
        require(
            all(
                (
                    sum((p.left_shift(phi(i - k)) for k, p in enumerate(row)), P([]))
                    == 0
                    for i in range(1, n + 1)
                )
            ),
            'Exact circuit check: all((sum((p.left_shift(phi(i - k)) for k, p in enumerate(row)), P([])) == 0 for i in range(1, n + 1)))',
        )

    base = tuple(range(n))
    require(minor(base)(q) != 0, 'Exact circuit check: minor(base)(q) != 0')
    rows = []
    gcds = []
    for extra in range(n, 2 * n + 1):
        S = base + (extra,)
        raw = [(-1) ** j * minor(S[:j] + S[j + 1 :]) for j in range(n + 1)]
        g = P([])
        for p in raw:
            g = g.gcd(p)
        require(g(q) != 0, 'Exact circuit check: g(q) != 0')
        require(
            g.right_shift(valuation(g)) == P([-1, 1]) ** (n - 1),
            'Exact circuit check: g.right_shift(valuation(g)) == P([-1, 1]) ** (n - 1)',
        )
        row = [P([]) for _ in range(2 * n + 1)]
        for k, p in zip(S, raw):
            a, b = divmod(p, g)
            require(not b, 'Exact circuit check: not b')
            row[k] = a
        verify(row)
        require(row[extra](q) != 0, 'Exact circuit check: row[extra](q) != 0')
        rows.append(row)
        gcds.append(dict(support=S, gcd_span=g.degree() - valuation(g), **metrics(row)))
    require(
        fmpq_mat([[p(q) for p in row] for row in rows]).rank() == n + 1,
        'Exact circuit check: fmpq_mat([[p(q) for p in row] for row in rows]).rank() == n + 1',
    )

    def cancel(batch):
        batch = [[P(p) for p in row] for row in batch]
        steps = 0
        while True:
            leads = [
                max(((p.degree() - s[k], k) for k, p in enumerate(row) if p))
                for row in batch
            ]
            pair = next(
                (
                    (i, j)
                    for i in range(len(batch))
                    for j in range(i + 1, len(batch))
                    if leads[i][1] == leads[j][1]
                ),
                None,
            )
            if pair is None:
                break
            i, j = pair
            if leads[i] > leads[j]:
                i, j = (j, i)
            k = leads[i][1]
            shift = leads[j][0] - leads[i][0]
            A = batch[i][k].leading_coefficient()
            B = batch[j][k].leading_coefficient()
            new = [A * v - B * u.left_shift(shift) for u, v in zip(batch[i], batch[j])]
            content = math.gcd(*(int(x) for p in new for x in p.coeffs()))
            require(content, 'Exact circuit check: content')
            batch[j] = [p // content for p in new]
            verify(batch[j])
            steps += 1
            require(steps < 10000, 'Exact circuit check: steps < 10000')
        require(
            fmpq_mat([[p(q) for p in row] for row in batch]).rank() == len(batch),
            'Exact circuit check: fmpq_mat([[p(q) for p in row] for row in batch]).rank() == len(batch)',
        )
        return dict(steps=steps, rows=[metrics(row) for row in batch])

    return dict(
        n=n,
        full_point_rank=n + 1,
        circuits=gcds,
        cancellation={str(r): cancel(rows[:r]) for r in (2, 3, n + 1)},
    )


def check():
    results = [run(n) for n in range(4, 8)]
    require(
        sum(len(data['circuits']) for data in results) == 26,
        'All 26 fixed-base circuits are checked',
    )
    expected = [
        [8, 11, 14, 16, 19],
        [16, 19, 24, 29, 32, 36],
        [30, 35, 39, 44, 50, 54, 59],
        [49, 55, 61, 66, 73, 79, 85, 92],
    ]
    require(
        [[c['t'] for c in data['circuits']] for data in results] == expected,
        'Exact reported circuit cutoffs',
    )
    require(
        [
            max(row['t'] for row in data['cancellation'][str(data['n'] + 1)]['rows'])
            for data in results
        ]
        == [15, 32, 49, 78],
        'Exact reported full-family reduced cutoffs',
    )
    return results
