"""Exact arithmetic helpers; every certificate obligation is checked under Python -O."""

from fractions import Fraction as Q
from math import gcd, lcm, isqrt
from flint import fmpz_mat, fmpq_mat
from .exact import kernel, hnf_rows, ev, norm_C


def bits(x):
    return int(abs(x)).bit_length()


def weighted(vs, w):
    return [[a * b for a, b in zip(v, w)] for v in vs]


def babai(target, basis):
    """Exact nearest-plane reduction of target against an LLL-reduced basis."""
    if not basis:
        return list(target)
    n = len(basis)
    Bs = []
    for b in basis:
        v = [Q(x) for x in b]
        for u in Bs:
            uu = sum((x * x for x in u))
            mu = sum((Q(x) * y for x, y in zip(b, u))) / uu
            v = [x - mu * y for x, y in zip(v, u)]
        Bs.append(v)
    t = list(target)
    for i in range(n - 1, -1, -1):
        u = Bs[i]
        c = round(sum((Q(x) * y for x, y in zip(t, u))) / sum((x * x for x in u)))
        if c:
            t = [x - c * y for x, y in zip(t, basis[i])]
    return t


def lll(rows):
    if not rows:
        return []
    L = fmpz_mat(rows).lll()
    if hnf_rows(L.tolist()) != hnf_rows(rows):
        raise ArithmeticError('LLL must preserve the full integer row lattice')
    return [[int(L[i, j]) for j in range(L.ncols())] for i in range(L.nrows())]


def fiber_price(mod, v, Z):
    """Weighted complete fiber v+Z: perpendicular part, Babai minimum, full phase."""
    w = mod.weights()
    vw = [a * b for a, b in zip(v, w)]
    if not Z:
        l1 = sum((abs(x) for x in vw))
        return dict(
            rank_Z=0,
            best_lift_l1_bits=bits(l1),
            perp_bits=bits(isqrt(sum((x * x for x in vw)))),
            phase_order_bits=0,
            dual_lower_bits=None,
        )
    Bw = lll(weighted(Z, w))
    best = babai(vw, Bw)
    l1 = sum((abs(x) for x in best))
    G = fmpz_mat(Bw) * fmpz_mat(Bw).transpose()
    D = int(G.det())
    adj = fmpq_mat(G).inv() * D
    adj = [[int(adj[i, j]) for j in range(adj.ncols())] for i in range(adj.nrows())]
    Bv = [sum((x * y for x, y in zip(b, vw))) for b in Bw]
    a = [sum((adj[i][k] * Bv[k] for k in range(len(Bv)))) for i in range(len(Bv))]
    order = 1
    for ai in a:
        order = lcm(order, D // gcd(ai, D))
    proj = Q(sum((x * y for x, y in zip(Bv, a))), D)
    perp2 = sum((x * x for x in vw)) - proj
    best_nu = Q(0)
    dirs = [[int(i == j) for j in range(len(a))] for i in range(len(a))]
    try:
        R, T = fmpz_mat(adj).lll(transform=True, rep='gram')
        dirs += [[int(T[i, j]) for j in range(T.ncols())] for i in range(T.nrows())]
    except Exception:
        pass
    for z in dirs:
        za = sum((x * y for x, y in zip(z, a))) % D
        dist = min(za, D - za)
        q = sum((z[i] * adj[i][k] * z[k] for i in range(len(z)) for k in range(len(z))))
        if q:
            nu2 = Q(dist * dist, D * q)
            best_nu = max(best_nu, nu2)
    return dict(
        rank_Z=len(Z),
        gram_det_bits=bits(D),
        phase_order_bits=bits(order) - 1,
        perp_bits=bits(isqrt(int(perp2))) if perp2 > 0 else 0,
        best_lift_l1_bits=bits(l1),
        dual_lower_bits=bits(isqrt(int(best_nu))) if best_nu >= 1 else 0,
    )


def lift_of(J, B, lifts):
    """Integral lift of J in the image basis (odd-denominator clearing reported)."""
    X = (
        fmpq_mat([J])
        * fmpq_mat(B).transpose()
        * (fmpq_mat(B) * fmpq_mat(B).transpose()).inv()
    )
    if not X * fmpq_mat(B) == fmpq_mat([J]):
        raise ArithmeticError(
            'Exact obligation failed: X * fmpq_mat(B) == fmpq_mat([J])'
        )
    den = 1
    for i in range(X.ncols()):
        den = lcm(den, int(X[0, i].denominator))
    coeff = [int(X[0, i] * den) for i in range(X.ncols())]
    v = [
        sum((coeff[i] * lifts[i][a] for i in range(len(B))))
        for a in range(len(lifts[0]))
    ]
    return (den, v)


def selected(mod, B, C):
    """Shortest C-weighted nonroot basis vector after weighted LLL (upper witness),
    and the value-generator section reduced modulo the actual-root sublattice."""
    n = len(B[0])
    W = [abs(C) ** k for k in range(n)]
    L = lll(weighted(B, W))
    cand = [[x // y for x, y in zip(r, W)] for r in L]
    nonroot = [J for J in cand if ev(J, C)]
    jmin = min(nonroot, key=lambda J: norm_C(J, C)) if nonroot else None
    vals = [ev(J, C) for J in B]
    root_coords = kernel([vals], len(B))
    roots = [
        [sum((t[i] * B[i][k] for i in range(len(B)))) for k in range(n)]
        for t in root_coords
    ]
    g = 0
    for x in vals:
        g = gcd(g, x)
    sec = [0] * n
    acc = 0
    for J, x in zip(B, vals):
        if x == 0:
            continue
        if acc == 0:
            acc, sec = (x, list(J))
            continue
        a0, b0, gg = egcd(acc, x)
        sec = [a0 * s + b0 * t for s, t in zip(sec, J)]
        acc = gg
    if acc < 0:
        acc, sec = (-acc, [-s for s in sec])
    rw = lll(weighted(roots, W))
    red = babai([s * w for s, w in zip(sec, W)], rw)
    jsec = [x // w for x, w in zip(red, W)]
    if not ev(jsec, C) == acc == abs(g):
        raise ArithmeticError('Exact obligation failed: ev(jsec, C) == acc == abs(g)')
    return (jmin, jsec, abs(g))


def egcd(a, b):
    x0, y0, x1, y1 = (1, 0, 0, 1)
    while b:
        q = a // b
        a, b = (b, a - q * b)
        x0, x1 = (x1, x0 - q * x1)
        y0, y1 = (y1, y0 - q * y1)
    return (x0, y0, a)
