"""Weighted rook polynomial, retaining every selected phase and diagonal."""

from collections import defaultdict
from itertools import permutations
from .cylinders import require


def add(*args):
    out = [0] * 4
    for a in args:
        for i, x in enumerate(a):
            out[i] += x
    return out


def scale(a, c):
    return [x * c for x in a]


def mul(a, b):
    out = [0] * 4
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            if i + j < 4:
                out[i + j] += x * y
    return out


def powp(a, n):
    out = [1, 0, 0, 0]
    for _ in range(n):
        out = mul(out, a)
    return out


def rectangular(f, p):
    q = len(f)
    require(len(p) == q, "len(p) == q")
    w = [[[1, q * int(a == b) - 1, 0, 0] for b in range(q)] for a in range(q)]
    R = [add(*(scale(w[a][b], p[b]) for b in range(q))) for a in range(q)]
    C = [add(*(scale(w[a][b], f[a]) for a in range(q))) for b in range(q)]
    A = add(*(scale(R[a], f[a]) for a in range(q)))
    R2 = add(*(scale(powp(R[a], 2), f[a]) for a in range(q)))
    C2 = add(*(scale(powp(C[b], 2), p[b]) for b in range(q)))
    R3 = add(*(scale(powp(R[a], 3), f[a]) for a in range(q)))
    C3 = add(*(scale(powp(C[b], 3), p[b]) for b in range(q)))
    S2 = add(
        *(scale(powp(w[a][b], 2), f[a] * p[b]) for a in range(q) for b in range(q))
    )
    S3 = add(
        *(scale(powp(w[a][b], 3), f[a] * p[b]) for a in range(q) for b in range(q))
    )
    T = add(
        *(
            scale(mul(mul(w[a][b], R[a]), C[b]), f[a] * p[b])
            for a in range(q)
            for b in range(q)
        )
    )
    U = add(
        *(
            scale(mul(R[a], powp(w[a][b], 2)), f[a] * p[b])
            for a in range(q)
            for b in range(q)
        )
    )
    V = add(
        *(
            scale(mul(C[b], powp(w[a][b], 2)), f[a] * p[b])
            for a in range(q)
            for b in range(q)
        )
    )
    K2 = add(scale(R2, -1), scale(C2, -1), S2)
    K3 = add(
        scale(R3, 2),
        scale(C3, 2),
        scale(T, 6),
        scale(U, -6),
        scale(V, -6),
        scale(S3, 4),
    )
    return (A, K2, K3)


def cumulants(f, p):
    n = f * p
    return (
        n,
        -n * (f + p - 1),
        2 * n * (f * f + p * p + 3 * f * p - 3 * f - 3 * p + 2),
    )


def value(c):
    n, k2, k3 = c
    return n**3 + 3 * n * k2 + k3


def child_cumulants(f, p, shift=0):
    cs = [cumulants(f[a], p[(a - shift) % 3]) for a in range(3)]
    return tuple((sum((c[i] for c in cs)) for i in range(3)))


def rectangles(bands, m):
    result = []
    for b, (F, P) in enumerate(bands, 3):
        fd = defaultdict(lambda: [0, 0, 0])
        pd = defaultdict(lambda: [0, 0, 0])
        for a in F:
            fd[a % m][a // m % 3] += 1
        for p in P:
            pd[p % m][p // m % 3] += 1
        for u in sorted(fd.keys() & pd.keys()):
            result.append((b, u, fd[u], pd[u]))
    return result


def phase_polynomial(rects):
    sums = [[0] * 4 for _ in range(3)]
    for _, _, f, p in rects:
        cs = rectangular(f, p)
        sums = [add(sums[i], cs[i]) for i in range(3)]
    A, K2, K3 = sums
    G = add(powp(A, 3), scale(mul(A, K2), 3), K3)
    require(G[1] % 3 == G[2] % 3 == 0, "G[1] % 3 == G[2] % 3 == 0")
    return G


def literal_test():
    bands = [([1, 2, 5], [0, 2, 4]), ([8, 9], [8, 11])]
    for m in (1, 2, 3, 4, 6):
        edges = [
            (b, a, p)
            for b, (F, P) in enumerate(bands, 3)
            for a in F
            for p in P
            if (a - p) % m == 0
        ]
        literal = [0] * 4
        for tt in permutations(edges, 3):
            if len({e[1] for e in tt}) != 3 or len({e[2] for e in tt}) != 3:
                continue
            c = [3 * int((a - p) // m % 3 == 0) - 1 for _, a, p in tt]
            poly = [1, 0, 0, 0]
            for x in c:
                poly = mul(poly, [1, x, 0, 0])
            literal = add(literal, poly)
        require(
            phase_polynomial(rectangles(bands, m)) == literal,
            "phase_polynomial(rectangles(bands, m)) == literal",
        )
    return True
