"""Exact useful-image decomposition and inhomogeneous native lifts.

Searches produce representatives, never a shortest-vector certificate.
All rational contact rows are cleared before taking the integer kernel.
"""
from .checks import require
from fractions import Fraction as F
import math
from flint import fmpq, fmpz_mat, fmpq_poly as Poly
from .modules import native
from .lattices import normalize, saturated_kernel, price

def dot(a, b):
    return sum((x * y for x, y in zip(a, b)))

def lattice(source, a, b, n, kind):
    m = 2 * n - 2
    _, full, _ = native(source, a, b, m)
    _, norm, _ = normalize(source, a, b, m)
    blocks = [list(map(F, full)), norm] if kind == 'joint' else [norm if kind == 'normalized' else list(map(F, full))]
    rows = []
    for k in range(m):
        row = [ff[k - j] if 0 <= k - j < m else F(0) for ff in blocks for j in range(n)]
        row += [F(-int(k == j)) for j in range(n)]
        D = math.lcm(*(v.denominator for v in row))
        rows.append([int(D * v) for v in row])
    width = (len(blocks) + 1) * n
    K = saturated_kernel(rows, width)
    weights = [source * 2 ** j for j in range(n)] * len(blocks) + [2 ** j for j in range(n)]
    alpha = [2 ** j for j in range(n)] * len(blocks) + [0] * n
    value = [source * x for x in alpha]
    value[-n:] = [2 ** j for j in range(n)]
    return (m, rows, K, weights, alpha, value)

def nearest_plane(target, basis):
    """Exact rational Gram-Schmidt; all chosen coefficients are integers."""
    orthogonal = []
    norms = []
    for row in basis:
        v = list(map(fmpq, row))
        for star, norm in zip(orthogonal, norms):
            mu = dot(row, star) / norm
            v = [x - mu * y for x, y in zip(v, star)]
        norm = dot(v, v)
        require('norm > 0', norm > 0)
        orthogonal.append(v)
        norms.append(norm)
    v = list(target)
    for row, star, norm in reversed(list(zip(basis, orthogonal, norms))):
        mu = dot(v, star) / norm
        q = int((2 * mu.numerator + mu.denominator) // (2 * mu.denominator))
        v = [x - q * y for x, y in zip(v, row)]
    return v

def improve_l1(v, basis):
    """Finite coordinate descent, with every move certified in the zero lattice."""
    for _ in range(6):
        changed = False
        for row in basis:
            cuts = {0}
            for x, y in zip(v, row):
                if y:
                    q = x // y
                    cuts.update((q, q + 1))
            q = min(cuts, key=lambda q: sum((abs(x - q * y) for x, y in zip(v, row))))
            if sum((abs(x - q * y) for x, y in zip(v, row))) < sum(map(abs, v)):
                v = [x - q * y for x, y in zip(v, row)]
                changed = True
        if not changed:
            break
    return v

def analyze(source, a, b, n, kind):
    m, rows, K, w, alpha, value = lattice(source, a, b, n, kind)
    images = []
    for row in K:
        z = dot(row, value)
        require('z % (1 << m) == 0', z % (1 << m) == 0)
        images.append([z // (1 << m), dot(row, alpha)])
    H, T = fmpz_mat(images).hnf(transform=True)
    require('H == T * fmpz_mat(images) and abs(int(T.det())) == 1', H == T * fmpz_mat(images) and abs(int(T.det())) == 1)
    lifted = T * fmpz_mat(K)
    nonzero = [i for i in range(H.nrows()) if any((H[i, j] for j in range(2)))]
    image_basis = [[int(H[i, j]) for j in range(2)] for i in nonzero]
    qrows = [i for i in nonzero if H[i, 0]]
    if not qrows:
        return dict(source=source, map=[a, b], n=n, kind=kind, rank=len(K), image_basis=image_basis, no_useful_value=True)
    require('len(qrows) == 1', len(qrows) == 1)
    h = qrows[0]
    g = int(H[h, 0])
    require('g > 0', g > 0)
    particular = [int(lifted[h, j]) for j in range(len(w))]
    zero = [[int(lifted[i, j]) for j in range(len(w))] for i in range(len(K)) if i != h]
    require('all((dot(row, value) == 0 for row in zero))', all((dot(row, value) == 0 for row in zero)))
    weighted_zero = fmpz_mat([[x * y for x, y in zip(row, w)] for row in zero])
    L, U = weighted_zero.lll(transform=True)
    require('U * weighted_zero == L and abs(int(U.det())) == 1', U * weighted_zero == L and abs(int(U.det())) == 1)
    reduced = [[int(L[i, j]) for j in range(L.ncols())] for i in range(L.nrows())]
    weighted = [x * y for x, y in zip(particular, w)]
    v = improve_l1(nearest_plane(weighted, reduced), reduced)
    require('all((x % y == 0 for x, y in zip(v, w)))', all((x % y == 0 for x, y in zip(v, w))))
    r = [x // y for x, y in zip(v, w)]
    require('all((dot(r, row) == 0 for row in rows))', all((dot(r, row) == 0 for row in rows)))
    require('dot(r, value) == g * (1 << m)', dot(r, value) == g * (1 << m))
    nb = len(r) // n - 1
    A = Poly([sum((r[k * n + j] for k in range(nb))) for j in range(n)])
    P = Poly(r[-n:])
    pp = price(A, P, source, m)
    require('pp', pp)
    diagonal = None
    if len(nonzero) == 2:
        k = next((i for i in nonzero if H[i, 0] == 0))
        r0, D = (int(H[h, 1]), int(H[k, 1]))
        require('D > 0', D > 0)
        multiplier = D // math.gcd(D, r0 - g)
        content = multiplier * g
        t = (content - multiplier * r0) // D
        require('multiplier * r0 + t * D == content', multiplier * r0 + t * D == content)
        prescribed = [multiplier * int(lifted[h, j]) + t * int(lifted[k, j]) for j in range(len(w))]
        require('dot(prescribed, value) == content * (1 << m)', dot(prescribed, value) == content * (1 << m))
        require('dot(prescribed, alpha) == content', dot(prescribed, alpha) == content)
        joint_zero = [[int(lifted[i, j]) * w[j] for j in range(len(w))] for i in range(len(K)) if i not in nonzero]
        target = [x * y for x, y in zip(prescribed, w)]
        if joint_zero:
            Z = fmpz_mat(joint_zero).lll()
            zr = [[int(Z[i, j]) for j in range(Z.ncols())] for i in range(Z.nrows())]
            target = improve_l1(nearest_plane(target, zr), zr)
        prescribed = [x // y for x, y in zip(target, w)]
        require('all((x % y == 0 for x, y in zip(target, w)))', all((x % y == 0 for x, y in zip(target, w))))
        require('all((dot(prescribed, row) == 0 for row in rows))', all((dot(prescribed, row) == 0 for row in rows)))
        require('dot(prescribed, value) == content * (1 << m)', dot(prescribed, value) == content * (1 << m))
        require('dot(prescribed, alpha) == content', dot(prescribed, alpha) == content)
        Ap = Poly([sum((prescribed[k * n + j] for k in range(nb))) for j in range(n)])
        Pp = Poly(prescribed[-n:])
        xp = price(Ap, Pp, source, m)
        require("xp and xp['original_pair'] == ['1', str((1 << m) - source)]", xp and xp['original_pair'] == ['1', str((1 << m) - source)])
        require("xp['content'] == str(content) and xp['value'] == str(1 << m)", xp['content'] == str(content) and xp['value'] == str(1 << m))
        diagonal = dict(content=str(content), original_price=xp, exact_primitive_valuation=m, polynomials=[prescribed[k * n:(k + 1) * n] for k in range(nb + 1)], polynomial_bill=str(sum(map(abs, target))), polynomial_excess=math.log2(sum(map(abs, target))) - m, refunded_polynomial_excess=math.log2(sum(map(abs, target))) - math.log2(content) - m)
    return dict(source=source, map=[a, b], n=n, m=m, kind=kind, rank=len(K), zero_rank=len(zero), image_basis=image_basis, image_generator=str(g), image_index=str(abs(image_basis[0][0] * image_basis[1][1])) if len(image_basis) == 2 else None, particular_polynomials=[r[k * n:(k + 1) * n] for k in range(nb + 1)], polynomial_bill=str(sum(map(abs, v))), polynomial_excess=math.log2(sum(map(abs, v))) - m, original_price=pp, prescribed_boundary=diagonal)
