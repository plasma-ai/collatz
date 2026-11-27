"""Exact two-dimensional successive minima and the Dirichlet comparison.

dirichlet(V, beta, w) is the lattice {(a, w*b): a + b*beta = 0 mod 2^V}.
Every image J of affine forms a + b*rho with v2 >= V is a sublattice of it,
so its successive minima are at least the Dirichlet minima.
"""

from checks import require


def n1(v):
    return abs(v[0]) + abs(v[1])


def lagrange(u, v):
    dot = lambda x, y: x[0] * y[0] + x[1] * y[1]
    if dot(u, u) > dot(v, v):
        u, v = (v, u)
    while True:
        uu = dot(u, u)
        m = (2 * dot(u, v) + uu) // (2 * uu)
        v = (v[0] - m * u[0], v[1] - m * u[1])
        if dot(v, v) >= uu:
            return (u, v)
        u, v = (v, u)


def minima1(u, v):
    """Exact 1-norm successive minima of Z u + Z v (u, v independent).

    After Lagrange reduction |<u,v>| <= |u|^2/2.  If |v| > 1.7|u| (Euclidean),
    every vector with a nonzero v-coefficient has 1-norm >= (sqrt3/2)|v| > |u|_1
    is impossible to beat with b=0 except by u itself, so lambda_1 = |u|_1;
    |b| >= 2 gives 1-norm >= sqrt3 |v| > sqrt2 |v| >= |v|_1, so lambda_2 is a
    minimum over b = 1 of the convex piecewise-linear |v + a u|_1, attained at
    an integer next to a breakpoint.  Otherwise all coefficients are <= 3.
    """
    require(u[0] * v[1] - u[1] * v[0], 'exact obligation: u[0] * v[1] - u[1] * v[0]')
    u, v = lagrange(u, v)
    uu = u[0] ** 2 + u[1] ** 2
    vv = v[0] ** 2 + v[1] ** 2
    if 100 * vv > 289 * uu:
        cand = {0}
        for i in range(2):
            if u[i]:
                f = -v[i] // u[i]
                cand.update({f - 1, f, f + 1})
        best = min(
            (
                (
                    n1((v[0] + a * u[0], v[1] + a * u[1])),
                    (v[0] + a * u[0], v[1] + a * u[1]),
                )
                for a in cand
            )
        )
        return (n1(u), best[0], u, best[1])
    cands = []
    for a in range(-4, 5):
        for b in range(-4, 5):
            if a or b:
                x = (a * u[0] + b * v[0], a * u[1] + b * v[1])
                cands.append((n1(x), x))
    cands.sort()
    l1, x1 = cands[0]
    for l2, x2 in cands:
        if x1[0] * x2[1] - x1[1] * x2[0]:
            return (l1, l2, x1, x2)
    raise AssertionError


def dirichlet(V, beta, w=1):
    mod = 1 << V
    return minima1((-beta % mod, w), (mod, 0))
