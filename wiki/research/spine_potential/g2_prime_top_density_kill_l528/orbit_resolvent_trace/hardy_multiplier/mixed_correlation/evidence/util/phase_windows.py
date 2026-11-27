"""Exact nonlinear filter-cost identities on complete shallow windows."""

from phase_guard import require
from collections import Counter
from flint import fmpq, fmpq_mat, ctx
from phase_orbits import orbit, complete, full_pd
from phase_filters import autocor

ctx.threads = 1


def basis(xs, starts, r):
    N = len(xs)
    H = min(N - 1, max(N.bit_length(), 1 << r))
    count = Counter(
        (
            (h, xs[t + h] - xs[t])
            for t in starts
            if t < N
            for h in range(1, min(H, N - 1 - t) + 1)
        )
    )
    pos = {d for d, k in count.items() if k >= 2}
    return sorted({(0, 0)} | pos | {(-a, -b) for a, b in pos})


def gram(xs, ds, lam):
    ac = autocor(xs)
    return fmpq_mat(
        [
            [int(i == j) + lam * ac[a[0] - b[0], a[1] - b[1]] for j, b in enumerate(ds)]
            for i, a in enumerate(ds)
        ]
    )


def optimize(xs, ds, lam):
    G = gram(xs, ds, lam)
    b = fmpq_mat([[int(d == (0, 0))] for d in ds])
    q = G.solve(b)
    loss = 1 - q[ds.index((0, 0)), 0]
    return (G, q, loss)


def quad(q, G):
    return (q.transpose() * G * q)[0, 0]


def run():
    configs = [
        (1, 4, 8),
        (1, 8, 16),
        (1, 16, 32),
        (16, 4, 8),
        (16, 8, 16),
        (16, 16, 32),
        (27, 64, 70),
        (27, 70, 128),
    ]
    rows = []
    for n, A, B in configs:
        base, K, p = complete(n)
        xs = orbit(n, max(B + 2, len(base)))
        starts = full_pd(xs, K, p, V=2)
        require(A in starts and B in starts, 'A in starts and B in starts')
        for r in [0, 2, 4]:
            lam = fmpq(1, 4**r)
            da = basis(xs[:A], starts, r)
            db = basis(xs[:B], starts, r)
            require(set(da) <= set(db), 'set(da) <= set(db)')
            ga, qa, la = optimize(xs[:A], da, lam)
            gb, qb, lb = optimize(xs[:B], db, lam)
            embed = fmpq_mat([[qa[da.index(d), 0] if d in da else 0] for d in db])
            old_on_new = gram(xs[:A], db, lam)
            tangent = quad(embed, gb - old_on_new)
            curvature = quad(embed - qb, gb)
            require(
                curvature >= 0 and lb - la == tangent - curvature,
                'curvature >= 0 and lb - la == tangent - curvature',
            )
            norm = quad(
                embed,
                fmpq_mat(
                    [[int(i == j) for j in range(len(db))] for i in range(len(db))]
                ),
            )
            tail = autocor(xs[A:B])
            tailmat = fmpq_mat(
                [[tail[a[0] - b[0], a[1] - b[1]] for b in db] for a in db]
            )
            window = lam * quad(embed, tailmat)
            cross = tangent - window
            reference = lam * (B - A) * norm
            source_mixed = tangent - reference
            row = dict(
                n=n,
                A=A,
                B=B,
                scale=r,
                lambda_value=str(lam),
                dimensions=[len(da), len(db)],
                loss_A=str(la),
                loss_B=str(lb),
                window_energy=str(window),
                time_cross_term=str(cross),
                reference_growth=str(reference),
                source_mixed_term=str(source_mixed),
                tangent=str(tangent),
                curvature=str(curvature),
                increment=str(lb - la),
                approx={
                    k: float(v)
                    for k, v in [
                        ('loss_A', la),
                        ('loss_B', lb),
                        ('tangent', tangent),
                        ('curvature', curvature),
                        ('increment', lb - la),
                    ]
                },
            )
            rows.append(row)
    return rows
