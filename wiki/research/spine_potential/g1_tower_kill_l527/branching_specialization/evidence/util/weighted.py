"""Exact nearest-plane first test inside the saturated contact kernel.

Not an exhaustive closest-vector search. Rational Gram-Schmidt and all
contacts and norms are exact. Only reported logarithms are floating point.
"""
from flint import fmpz_mat, fmpq as Qm
from fractions import Fraction as F
from math import log2, gcd
from .sources import coefficients, shallow_coefficients
from .sources import v2
import json
import sys
q = F(2, 3)

def nearest_plane(basis, target, functionals=()):
    k = len(basis)
    dot = lambda u, v: sum((a * b for a, b in zip(u, v)))
    gram = [[dot(a, b) for b in basis] for a in basis]
    mu = [[Qm(0)] * k for _ in range(k)]
    norms = []
    tdots = []
    for i in range(k):
        for j in range(i):
            mu[i][j] = (gram[i][j] - sum((mu[i][h] * mu[j][h] * norms[h] for h in range(j)))) / norms[j]
        norms.append(Qm(gram[i][i]) - sum((mu[i][j] ** 2 * norms[j] for j in range(i))))
        tdots.append(Qm(dot(target, basis[i])) - sum((mu[i][j] * tdots[j] for j in range(i))))
        if not norms[-1] > 0:
            raise ValueError('Exact arithmetic obligation failed: norms[-1] > 0')
    coeff = [0] * k
    for i in range(k - 1, -1, -1):
        c = tdots[i] / norms[i] - sum((coeff[j] * mu[j][i] for j in range(i + 1, k)))
        coeff[i] = int((2 * c.numerator + c.denominator) // (2 * c.denominator))
    lattice = [sum((coeff[i] * basis[i][j] for i in range(k))) for j in range(len(target))]
    perp = Qm(dot(target, target)) - sum((tdots[i] ** 2 / norms[i] for i in range(k)))
    if not perp >= 0:
        raise ValueError('Exact arithmetic obligation failed: perp >= 0')
    directional = []
    for functional in functionals:
        functional = [Qm(v.numerator, v.denominator) for v in functional]
        gs = []
        for i in range(k):
            gs.append(dot(functional, basis[i]) - sum((mu[i][j] * gs[j] for j in range(i))))
        center = dot(functional, target) - sum((tdots[i] * gs[i] / norms[i] for i in range(k)))
        radius = sum((abs(g) for g in gs)) / 2
        directional.append((F(int(center.numerator), int(center.denominator)), F(int(radius.numerator), int(radius.denominator))))
    radius2 = perp + sum(norms) / 4
    return ([target[j] - lattice[j] for j in range(len(target))], F(int(radius2.numerator), int(radius2.denominator)), directional)

def section(kind, L, N, include_witness=False, cutoff=0, coefficient_source=None, known_bank=None):
    source = coefficient_source if coefficient_source is not None else shallow_coefficients if kind == 'shallow' else lambda n: coefficients(kind, n)
    c = source(N)
    columns = list(range(L, cutoff, -1))
    nvars = len(columns)
    if not nvars > N - L:
        raise ValueError('Exact arithmetic obligation failed: nvars > N - L')
    M = fmpz_mat([[c[n - j] for n in range(L + 1, N + 1)] for j in columns])
    H, T = M.hnf(transform=True)
    residual = [-c[n] for n in range(L + 1, N + 1)]
    xs = []
    rank = N - L
    for i in range(rank):
        pivot = int(H[i, i])
        if not pivot or residual[i] % pivot:
            return dict(kind=kind, L=L, N=N, cutoff=cutoff, integer_section=False)
        xi = residual[i] // pivot
        xs.append(xi)
        for j in range(i, rank):
            residual[j] -= xi * int(H[i, j])
    sol = [sum((xs[i] * int(T[i, j]) for i in range(rank))) for j in range(nvars)]
    weights = [2 ** j * 3 ** (L - j) for j in columns]
    integral_kernel = fmpz_mat([[int(T[i, j]) for j in range(nvars)] for i in range(rank, nvars)]).hnf()
    kernel = fmpz_mat([[int(integral_kernel[i, j]) * weights[j] for j in range(nvars)] for i in range(nvars - rank)])
    reduced = kernel.lll()
    basis = [[int(reduced[i, j]) for j in range(nvars)] for i in range(nvars - rank)]
    target = [-sol[j] * weights[j] for j in range(nvars)]
    partial = [F(0)]
    for i in range(L + 1):
        partial.append(partial[-1] + c[i] * q ** i)
    functionals = ([F(1)] * nvars, [partial[L - j + 1] for j in columns])
    error, radius2, directions = nearest_plane(basis, target, functionals)
    ac = [0] * (L + 1)
    ac[0] = 1
    for j, w, e in zip(columns, weights, error):
        if not e % w == 0:
            raise ValueError('Exact arithmetic obligation failed: e % w == 0')
        ac[j] = -e // w
    for n in range(L + 1, N + 1):
        if not sum((ac[j] * c[n - j] for j in range(L + 1))) == 0:
            raise ValueError('Exact arithmetic obligation failed: sum((ac[j] * c[n - j] for j in range(L + 1))) == 0')
    bc = [sum((ac[j] * c[n - j] for j in range(n + 1))) for n in range(L + 1)]
    aa = int(sum((F(a) * q ** j for j, a in enumerate(ac))) * 3 ** L)
    bb = int(sum((F(b) * q ** j for j, b in enumerate(bc))) * 3 ** L)
    if aa == bb == 0:
        return dict(kind=kind, L=L, N=N, zero_image=True)
    gg = gcd(aa, bb)
    aa //= gg
    bb //= gg
    E = sum((abs(ac[j]) * q ** j for j in range(1, L + 1)))
    W = int(sum((F(abs(a) + abs(b)) * q ** j for j, (a, b) in enumerate(zip(ac, bc)))) * 3 ** L)
    prec = 4 * N + 256
    full = source(prec)
    mod = 1 << prec
    eta = sum((cn * pow(2, i, mod) * pow(pow(3, i, mod), -1, mod) % mod for i, cn in enumerate(full))) % mod
    if kind == 'digit_minus_seven':
        if not eta == -7 % mod:
            raise ValueError('Exact arithmetic obligation failed: eta == -7 % mod')
    if known_bank is not None:
        if not eta == known_bank % mod:
            raise ValueError('Exact arithmetic obligation failed: eta == known_bank % mod')
    res = (aa * eta - bb) % mod
    nu = v2(res) if res else None
    if E < 1:
        if not aa * bb > 0:
            raise ValueError('Exact arithmetic obligation failed: aa * bb > 0')
    cost = log2(W) - log2(gg)
    cover2 = F(nvars) * radius2 / 9 ** L
    lower_a = 1 - (directions[0][0] + directions[0][1]) / 3 ** L
    lower_b = partial[L + 1] - (directions[1][0] + directions[1][1]) / 3 ** L
    report = dict(kind=kind, L=L, N=N, cutoff=cutoff, integer_section=True, variation_log2=log2(E.numerator) - log2(E.denominator) if E else None, near_constant=E < 1, positive_pair=aa * bb > 0, exact_contact=nu, contact_at_least=prec if nu is None else nu, literal_cost=cost, margin=nu - cost if nu is not None else None, integer_bank_zero=kind == 'digit_minus_seven' and -7 * aa - bb == 0 or (known_bank is not None and known_bank * aa - bb == 0), covering_bound_log2=(log2(cover2.numerator) - log2(cover2.denominator)) / 2, covering_guarantees_near_constant=cover2 < 1, directional_rounding_guard=lower_a > 0 and lower_b > 0)
    if include_witness:
        report.update(A=ac, B=bc, primitive_image=[aa, bb], full_image_content=gg)
    return report
if __name__ == '__main__':
    for kind in sys.argv[1:] or ('per2', 'tm', 'shallow', 'critical_h1', 'digit_minus_seven'):
        for L in (40, 80):
            for tenth in (16, 17, 18):
                print(json.dumps(section(kind, L, tenth * L // 10)), flush=True)
