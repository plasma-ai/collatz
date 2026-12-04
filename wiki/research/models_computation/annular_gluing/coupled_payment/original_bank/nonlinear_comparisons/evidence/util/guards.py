"""Exhaustive quadratic-plane check and a compatible three-row witness."""

from itertools import product
from fractions import Fraction as F


def need(ok, msg):
    if not ok:
        raise RuntimeError(msg)


def projective(dim, p):
    for first in range(dim):
        for rest in product(range(p), repeat=dim - first - 1):
            yield (0,) * first + (1,) + rest


def value(q, x, p):
    return sum(c * pow(x, j, p) for j, c in enumerate(q)) % p


def planes(p):
    all_q = list(projective(3, p))
    rootsets = {q: {x for x in range(p) if not value(q, x, p)} for q in all_q}
    bad = []
    total = 0
    witnesses = []
    for normal in projective(3, p):
        polys = [q for q in all_q if sum(a * b for a, b in zip(normal, q)) % p == 0]
        need(len(polys) == p + 1, 'projective line size')
        common = set(range(p))
        for q in polys:
            common &= rootsets[q]
        guards = [q for q in polys if not rootsets[q]]
        need(bool(guards) == (not common), 'quadratic-pencil root-free equivalence')
        if not guards:
            need(len(common) == 1, 'deficient pencil has one finite base point')
            a = next(iter(common))
            canon = [1, a, a * a % p]
            need(list(normal) == canon, 'moment-curve normal')
            bad.append(a)
        elif len(witnesses) < 2:
            witnesses.append(dict(normal=normal, guard=guards[0]))
        total += 1
    need(sorted(bad) == list(range(p)), 'all and only finite evaluation planes fail')
    return dict(prime=p, planes=total, bad_planes=len(bad), examples=witnesses)


def conv(a, b):
    c = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            c[i + j] += x * y
    return c


def product_rows(a, b):
    out = [[0] * 3 for _ in range(3)]
    for i, part in enumerate(a):
        for j, other in enumerate(b):
            prod = conv(part, other)
            for l, x in enumerate(prod):
                out[i + j][l] += x
    return out


def triple():
    # For F=X+O(X^2), L_a=(72a-(81a+8)X)Z-72aX
    # has order >=2. At X=8/9, Z=-9Y its cleared value is
    # 576(Y-a), up to the chosen common sign.
    P, Q, R, N, d, Y = 9, 8, 1, 4, 2, 56
    w = [0, 1, 1, 0]
    roots = tuple(Y + j * Q**N for j in (1, 2, 3))
    # Every candidate root is compatible with this whole prefix, not just
    # a positive integer surviving an overly broad algebraic guard.
    root_paths = []
    for a in roots:
        state = a
        path = [state]
        for e in w:
            need((state + e) % Q == 0, 'candidate root is compatible with whole prefix')
            state = (P * state + e) // Q
            path.append(state)
        root_paths.append(path)
    linears = {a: [[0, -72 * a], [72 * a, -(81 * a + 8)]] for a in roots}
    ps = [[1, 0, 0, 0], w, conv(w, w)[:N]]
    rows = []
    for a, b in ((roots[0], roots[1]), (roots[0], roots[2]), (roots[1], roots[2])):
        A = product_rows(linears[a], linears[b])
        for i in range(N):
            need(
                sum(
                    c * ps[j][i - l]
                    for j, part in enumerate(A)
                    for l, c in enumerate(part)
                    if i >= l
                )
                == 0,
                'same-word comparison to order four',
            )
        U = [sum(c * Q**l * P ** (d - l) for l, c in enumerate(part)) for part in A]
        cs = [(-P) ** j * U[j] for j in range(3)]
        expected = [576**2 * a * b, -(576**2) * (a + b), 576**2]
        need(cs == expected, 'prescribed positive roots')
        T = sum(
            P**j * sum(abs(c) * Q**l * P ** (d - l) for l, c in enumerate(part))
            for j, part in enumerate(A)
        )
        D = sum(c * Y**j for j, c in enumerate(cs))
        need(
            D % Q**N == 0 and 0 < D < (Y + 1) ** 2 * T,
            'actual source dividend and price',
        )
        rows.append(dict(roots=[a, b], A=A, D=cs, T=T))
    for a, b in ((0, 1), (0, 2), (1, 2)):
        need(
            set(rows[a]['roots']) & set(rows[b]['roots']),
            'every pair has a positive root',
        )
    need(
        not set.intersection(*(set(row['roots']) for row in rows)),
        'triple has no common root',
    )
    # This is one actual original, not a concatenation of the three roots.
    state = Y
    states = [state]
    for e in w:
        need((state + e) % Q == 0, 'native original retained')
        state = (P * state + e) // Q
        states.append(state)
    return dict(
        Y=Y,
        odd_original=2 * Y - 5,
        states=states,
        word=w,
        rows=rows,
        root_paths=root_paths,
        price_squared=str(F(Q**N, max(row['T'] for row in rows))),
    )
