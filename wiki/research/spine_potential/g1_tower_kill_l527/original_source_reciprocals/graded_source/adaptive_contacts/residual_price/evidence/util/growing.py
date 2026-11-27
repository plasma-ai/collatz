"""The complete growing-band module on one literal source, with integral sections.

Exact integer/rational checks; guards remain active under Python -O.
"""

from math import comb, gcd
from flint import fmpz_mat
from .exact import source, kernel, basis, v2


def mul(a, b, N):
    out = [0] * N
    for i, x in enumerate(a):
        for j, y in enumerate(b[: N - i]):
            out[i + j] += x * y
    return out


def image(v, cols, d, s):
    out = [0] * (d + 1)
    for x, (j, a) in zip(v, cols):
        value = x * 2**a * 3 ** (s + j - a)
        for k in range(j + 1):
            out[k] += (-1) ** k * comb(j, k) * value
    return out


def make(x, d, s, N):
    c = source(x, N + 2)
    gs = []
    total = 1
    for v in c:
        total += v
        gs.append(total)
        if not (total > 0 and total & total - 1 == 0):
            raise ArithmeticError(
                'Failed exact obligation: total > 0 and total & total - 1 == 0'
            )
    cols = [(j, a) for j in range(d + 1) for a in range(s + j + 1)]
    powers = [[1] + [0] * (N + 1)]
    for j in range(d):
        powers.append(mul(powers[-1], gs, N + 2))
    raw = [[powers[j][l - a] if l >= a else 0 for j, a in cols] for l in range(N + 2)]
    reduced = []
    for row in raw[:N]:
        g = gcd(*row)
        reduced.append([a // g for a in row] if g else row)
    K = kernel(reduced)
    J = [image(v, cols, d, s) for v in K]
    H, U = fmpz_mat(J).hnf(transform=True)
    if not (U * fmpz_mat(J) == H and abs(int(U.det())) == 1):
        raise ArithmeticError(
            'Failed exact obligation: U * fmpz_mat(J) == H and abs(int(U.det())) == 1'
        )
    keep = [i for i in range(H.nrows()) if any((H[i, j] for j in range(d + 1)))]
    zeros = [i for i in range(H.nrows()) if i not in keep]
    B = [[int(H[i, j]) for j in range(d + 1)] for i in keep]
    trans = [
        [sum((int(U[i, l]) * K[l][a] for l in range(len(K)))) for a in range(len(cols))]
        for i in range(len(K))
    ]
    sections = [trans[i] for i in keep]
    Z = [trans[i] for i in zeros]
    if not all((image(v, cols, d, s) == [0] * (d + 1) for v in Z)):
        raise ArithmeticError(
            'Failed exact obligation: all((image(v, cols, d, s) == [0] * (d + 1) for v in Z))'
        )
    for i, v in enumerate(sections):
        if not image(v, cols, d, s) == B[i]:
            raise ArithmeticError(
                'Failed exact obligation: image(v, cols, d, s) == B[i]'
            )
    return (B, sections, Z, cols, raw, K)


def update(x, d, s, N):
    B, L, Z, cols, M, K = make(x, d, s, N)
    R = M[N]
    ri = [sum((a * b for a, b in zip(v, R))) for v in L]
    rz = [sum((a * b for a, b in zip(v, R))) for v in Z]
    relations = kernel([ri + rz])
    new = basis(
        [
            [sum((t[i] * B[i][j] for i in range(len(B)))) for j in range(d + 1)]
            for t in relations
        ]
    )
    direct, *_ = make(x, d, s, N + 1)
    if not new == direct:
        raise ArithmeticError('Failed exact obligation: new == direct')
    for t in relations:
        vv = [sum((t[i] * v[a] for i, v in enumerate(L + Z))) for a in range(len(cols))]
        if not all((sum((a * b for a, b in zip(vv, row))) == 0 for row in M[: N + 1])):
            raise ArithmeticError(
                'Failed exact obligation: all((sum((a * b for a, b in zip(vv, row))) == 0 for row in M[:N + 1]))'
            )
    C = x + 1
    ev = lambda b: sum((a * C**j for j, a in enumerate(b)))
    g0 = gcd(*(ev(b) for b in B))
    g1 = gcd(*(ev(b) for b in new))
    h = gcd(*rz) if rz else 0
    return dict(
        x=x,
        C=C,
        d=d,
        s=s,
        old_N=N,
        new_N=N + 1,
        old_kernel_rank=len(K),
        old_image_rank=len(B),
        zero_image_rank=len(Z),
        new_image_rank=len(new),
        old_value_gcd=g0,
        new_value_gcd=g1,
        old_W=v2(g0) if g0 else None,
        new_W=v2(g1) if g1 else None,
        residual_correction_gcd=h,
        correction_v2=v2(h) if h else None,
        correction_odd=h // (h & -h) if h else None,
        old_image=B,
        new_image=new,
        section_residual=ri,
        zero_image_residual=rz,
    )
