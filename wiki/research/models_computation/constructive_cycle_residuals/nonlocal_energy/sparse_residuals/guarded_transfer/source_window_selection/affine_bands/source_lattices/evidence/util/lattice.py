"""Joint endpoint reduction of actual source-row flux; exact rank-two lattice.

Retains row coefficients and replays literal costs. No lattice
volume or finite success is treated as ordinary-source forcing.
"""

import gmpy2
from gmpy2 import mpz, mpq
from flint import fmpz_mat

from .common import need, numerators, exact_profile, affine_at, divide, literal_constant


def add(u, v, scale=1):
    return [a + scale * b for a, b in zip(u, v)]


def nearest(x):
    y = x + mpq(1, 2)
    return int(y.numerator // y.denominator)


def lift_reducer(kernel, weights, anchor_weight):
    """Reduce a lift modulo the exact affine kernel, retaining row prices."""

    def embed(row):
        return [c * a for c, a in zip(row, weights)] + [anchor_weight * sum(row)]

    matrix = fmpz_mat([embed(row) for row in kernel])
    reduced, transform = matrix.lll(transform=True)
    need(reduced == transform * matrix, 'exact kernel LLL transform')
    need(abs(int(transform.det())) == 1, 'unimodular kernel transform')
    kb = fmpz_mat(kernel)
    short = transform * kb
    raw = [[int(short[i, j]) for j in range(len(weights))] for i in range(len(kernel))]
    orthogonal = []
    norms = []
    for row in raw:
        vv = [mpq(c) for c in embed(row)]
        for u, nu in zip(orthogonal, norms):
            factor = sum(a * b for a, b in zip(vv, u)) / nu
            vv = add(vv, u, -factor)
        nu = sum(c * c for c in vv)
        need(nu > 0, 'independent exact kernel basis')
        orthogonal.append(vv)
        norms.append(nu)

    def apply(row):
        out = list(row)
        for u, star, nu in reversed(list(zip(raw, orthogonal, norms))):
            factor = nearest(sum(a * b for a, b in zip(embed(out), star)) / nu)
            out = add(out, u, -factor)
        return out

    return apply


def reduce_basis(basis, lo, hi):
    # The first two entries are affine coefficients, the rest row weights.
    mid, half = (lo + hi) / 2, (hi - lo) / 2

    def inner(u, v):
        return (u[0] * mid + u[1]) * (v[0] * mid + v[1]) + u[0] * v[0] * half * half

    u, v = basis
    steps = 0
    while True:
        steps += 1
        need(steps < 20000, 'Gauss termination guard')
        if inner(v, v) < inner(u, u):
            u, v = v, u
        n = nearest(inner(u, v) / inner(u, u))
        if not n:
            break
        v = add(v, u, -n)
    return [u, v], steps


def prepare(w, cap):
    k = len(w)
    d, ns = numerators(w)
    need(d > 0, 'positive-conductor test domain')
    anchor = next((i for i in range(k) if w[i] == w[(i + 1) % k]), None)
    need(anchor is not None, 'zero-charge anchor')
    r = min(range(k), key=lambda i: ns[i])
    _, _, lo, hi, _, _ = exact_profile(w[r:] + w[:r], 0)
    need(lo < hi, 'rank-two endpoint geometry requires nondegenerate interval')
    charges = []
    for i in range(k):
        a = (1 << w[i]) - (1 << w[(i + 1) % k])
        if a:
            charges.append((i, a, a * ns[(i + 2) % k]))
    chosen = sorted(charges, key=lambda z: abs(z[2]))[:cap]
    aff = []
    denominator = mpz(1)
    for i, a, n in chosen:
        aa, bb = affine_at(w, r, (i + 2) % k)
        aa, bb = a * aa, a * bb
        need(aa * mpq(ns[r], d) + bb == mpq(n, d), 'source-coupled affine charge')
        aff.append((aa, bb))
        denominator = gmpy2.lcm(denominator, aa.denominator, bb.denominator)
    matrix = fmpz_mat(
        [[int(aa * denominator), int(bb * denominator)] for aa, bb in aff]
    )
    h, transform = matrix.hnf(transform=True)
    need(h == transform * matrix, 'exact HNF transformation')
    need(abs(int(transform.det())) == 1, 'unimodular HNF transform')
    nonzero = [i for i in range(len(chosen)) if h[i, 0] or h[i, 1]]
    need(len(nonzero) == 2, 'rank-two source-affine lattice')
    basis = []
    for i in nonzero:
        weights = [int(transform[i, j]) for j in range(len(chosen))]
        basis.append(
            [mpq(int(h[i, 0]), denominator), mpq(int(h[i, 1]), denominator)] + weights
        )
    kernel = [
        [int(transform[i, j]) for j in range(len(chosen))]
        for i in range(len(chosen))
        if i not in nonzero
    ]
    if kernel:
        reducer = lift_reducer(
            kernel, [3 + (1 << w[z[0]]) for z in chosen], 3 + (1 << w[anchor])
        )
        for row in basis:
            row[2:] = reducer(row[2:])
        for row in basis:
            need(
                sum(c * a for c, (a, b) in zip(row[2:], aff)) == row[0]
                and sum(c * b for c, (a, b) in zip(row[2:], aff)) == row[1],
                'reduced affine lift',
            )
    else:
        reducer = lambda row: row
    return d, ns, r, lo, hi, anchor, chosen, basis, denominator, reducer


def congruence_basis(basis, chosen, modulus):
    ns = [sum(c * z[2] for c, z in zip(row[2:], chosen)) for row in basis]
    g = int(gmpy2.gcd(ns[0], modulus))
    h = int(gmpy2.gcd(ns[1], g))
    period, z2 = modulus // g, g // h
    rr = (
        int((-ns[1] // h * gmpy2.invert(ns[0] // g, period)) % period)
        if period > 1
        else 0
    )
    # Every z satisfying n_0 z_0+n_1 z_1=0 mod M is generated by these rows.
    result = [
        [period * x for x in basis[0]],
        add([rr * x for x in basis[0]], [z2 * x for x in basis[1]]),
    ]
    for row in result:
        need(
            sum(c * z[2] for c, z in zip(row[2:], chosen)) % modulus == 0,
            'congruence sublattice',
        )
    return result, period * z2


def certificate(w, data, row, modulus):
    d, ns, r, lo, hi, anchor, chosen, _, _, reducer = data
    k = len(w)
    aa, bb = row[:2]
    n = sum(c * z[2] for c, z in zip(row[2:], chosen))
    need(n % modulus == 0, 'selected numerator divisibility')
    need(aa * mpq(ns[r], d) + bb == mpq(n, d), 'selected affine identity')
    if not n:
        return None
    primitive, t2 = gmpy2.remove(abs(n), 2)
    primitive, t3 = gmpy2.remove(primitive, 3)
    norm = (mpz(1) << t2) * mpz(3) ** t3
    endpoint = max(abs(aa * lo + bb), abs(aa * hi + bb)) / norm
    if endpoint >= 1:
        return None
    lifted = reducer(row[2:])
    need(
        sum(c * z[2] for c, z in zip(lifted, chosen)) == n,
        'kernel lift preserves source image',
    )
    rebuilt_a = rebuilt_b = mpq(0)
    for c, (i, factor, _) in zip(lifted, chosen):
        ai, bi = affine_at(w, r, (i + 2) % k)
        rebuilt_a += c * factor * ai
        rebuilt_b += c * factor * bi
    need((rebuilt_a, rebuilt_b) == (aa, bb), 'kernel lift preserves both endpoints')
    crows = {z[0]: c for c, z in zip(lifted, chosen) if c}
    crows[anchor] = -sum(crows.values())
    original, form = {}, {}
    for i, c in crows.items():
        original[i] = original.get(i, 0) - 3 * c
        j = (i + 1) % k
        original[j] = original.get(j, 0) + (1 << w[i]) * c
        a = (1 << w[i]) - (1 << w[(i + 1) % k])
        if a * c:
            form[('x', (i + 2) % k)] = c * a
    original = {i: c for i, c in original.items() if c}
    need(sum(c * ns[i] for i, c in original.items()) == 0, 'literal original zero')
    need(sum(original.values()) % 2 == 0, 'original even parity')
    need(
        sum(c * ns[(i + 1) % k] for i, c in original.items()) == n, 'shifted zero image'
    )
    lit = divide(w, divide(w, form, 2, int(t2)), 3, int(t3))
    num = sum(c * ns[j] for (_, j), c in lit.items())
    need(num * norm == n and sum(lit.values()) % 2 == 1, 'compiled odd literal image')
    need(0 < abs(num) < d, 'exact strict odd band')
    even = {key: -c for key, c in lit.items()}
    literal_constant(w, even, 1)
    need(
        sum(c * ns[j] for (_, j), c in even.items()) == d - num, 'even literal identity'
    )
    need(
        sum(even.values()) % 2 == 0 and 0 < d - num < 2 * d, 'even strict contradiction'
    )
    return dict(
        row_coefficients=sorted((i, int(c)) for i, c in crows.items() if c),
        original_zero=sorted((i, int(c)) for i, c in original.items()),
        original_mass=int(sum(abs(c) for c in original.values())),
        original_sum=int(sum(original.values())),
        original_support=len(original),
        levels=[int(t2), int(t3)],
        normalized_affine=[str(aa / norm), str(bb / norm)],
        vector=[[j, int(c)] for (_, j), c in sorted(even.items())],
        mass=int(sum(abs(c) for c in even.values())),
        height=int(max(abs(c) for c in even.values())),
        support=len(even),
        endpoint_millionth_ceiling=int(
            -((-endpoint * 1000000).numerator // (-endpoint * 1000000).denominator)
        ),
        odd_image=float(mpq(num, d)),
        even_image=float(mpq(d - num, d)),
    )
