"""Exact tests of cross-edge exceptional units, including a Kummer circuit.

Calculations take place in Q[z,t1,t2]/(z^2+z+1,t1^3-r1,t2^3-r2).
No floating-point embeddings or guessed fundamental unit bases are used.
"""
from fractions import Fraction as Q
from itertools import product
import math
from . import fixtures as ft
RATIO_BOX = {}

def modrank(rows, p=3):
    a = [[int(v) % p for v in row] for row in rows]
    r = 0
    for j in range(len(a[0])):
        pivot = next((i for i in range(r, len(a)) if a[i][j]), None)
        if pivot is None:
            continue
        a[r], a[pivot] = (a[pivot], a[r])
        q = pow(a[r][j], -1, p)
        a[r] = [v * q % p for v in a[r]]
        for i in range(len(a)):
            if i != r and a[i][j]:
                q = a[i][j]
                a[i] = [(v - q * w) % p for v, w in zip(a[i], a[r])]
        r += 1
        if r == len(a):
            break
    return r

class Algebra:

    def __init__(self, r1, r2):
        self.rs = [r1, r2]
        self.zero = (Q(0),) * 18
        self.one = self.basis(0, 0, 0)
        self.z = self.basis(0, 0, 1)
        self.table = {}
        for i, j in product(range(18), repeat=2):
            es = [i % 3 + j % 3, i // 3 % 3 + j // 3 % 3]
            zs = i // 9 + j // 9
            coefficient = Q(1)
            for h in range(2):
                if es[h] >= 3:
                    es[h] -= 3
                    coefficient *= self.rs[h]
            index = es[0] + 3 * es[1]
            self.table[i, j] = [(index, -coefficient), (index + 9, -coefficient)] if zs == 2 else [(index + 9 * zs, coefficient)]

    def basis(self, a, b, z):
        x = list(self.zero)
        x[a + 3 * b + 9 * z] = Q(1)
        return tuple(x)

    def add(self, x, y):
        return tuple((a + b for a, b in zip(x, y)))

    def scale(self, x, c):
        return tuple((c * a for a in x))

    def mul(self, x, y):
        out = list(self.zero)
        for i, a in enumerate(x):
            if not a:
                continue
            for j, b in enumerate(y):
                if not b:
                    continue
                for h, c in self.table[i, j]:
                    out[h] += a * b * c
        return tuple(out)

    def ratios(self, theta, rho):
        roots = [self.one, self.z, self.mul(self.z, self.z)]
        theta2 = self.mul(theta, theta)
        if not self.mul(theta2, theta) == self.scale(self.one, rho):
            raise ValueError('Failed exact obligation: self.mul(theta2, theta) == self.scale(self.one, rho)')
        u = [self.add(theta, self.scale(r, -1)) for r in roots]
        ui = [self.scale(self.add(self.add(theta2, self.mul(theta, r)), self.mul(r, r)), 1 / (rho - 1)) for r in roots]
        for a, b in zip(u, ui):
            if not self.mul(a, b) == self.one:
                raise ValueError('Failed exact obligation: self.mul(a, b) == self.one')
        return [(self.mul(u[0], ui[1]), self.mul(u[1], ui[0])), (self.mul(u[1], ui[2]), self.mul(u[2], ui[1]))]

def search(pairs, radius, circuit_scalar=None, full23=False, factors=False):
    global RATIO_BOX
    rhos = [B / A for A, B in pairs]
    ring = Algebra(*rhos[:2])
    theta = [ring.basis(1, 0, 0), ring.basis(0, 1, 0)]
    if circuit_scalar is not None:
        if not math.prod(rhos) == circuit_scalar ** 3:
            raise ValueError('Failed exact obligation: math.prod(rhos) == circuit_scalar ** 3')
        theta.append(ring.scale(ring.basis(2, 2, 0), circuit_scalar / (rhos[0] * rhos[1])))
    if full23:
        theta += [ring.scale(ring.basis(1, 2, 0), 1 / rhos[1]), ring.scale(ring.basis(2, 2, 0), 1 / rhos[0])]
    if factors:
        if not full23:
            raise ValueError('Failed exact obligation: full23')
        a, b = (ring.basis(1, 0, 0), ring.basis(1, 1, 0))
        alpha_beta = [(a, ring.one), (b, a), (ring.mul(a, a), b), (ring.mul(b, b), ring.scale(ring.one, 2))]
        roots = [ring.one, ring.z, ring.mul(ring.z, ring.z)]
        generators = []
        for alpha, beta in alpha_beta:
            u = [ring.add(alpha, ring.scale(ring.mul(z, beta), -1)) for z in roots]
            if not ring.mul(ring.mul(u[0], u[1]), u[2]) == ring.one:
                raise ValueError('Failed exact obligation: ring.mul(ring.mul(u[0], u[1]), u[2]) == ring.one')
            generators += [(u[0], ring.mul(u[1], u[2])), (u[1], ring.mul(u[0], u[2]))]
    else:
        generators = [g for t, r in zip(theta, rhos) for g in ring.ratios(t, r)]
    elements = {ring.one: ()}
    for g, gi in generators:
        powers = {0: ring.one}
        for i in range(1, radius + 1):
            powers[i] = ring.mul(powers[i - 1], g)
            powers[-i] = ring.mul(powers[-i + 1], gi)
        changed = {}
        for x, label in elements.items():
            for exponent, h in powers.items():
                value = ring.mul(x, h)
                if not value not in changed:
                    raise ValueError('Failed exact obligation: value not in changed')
                changed[value] = label + (exponent,)
        elements = changed
    group = {}
    roots = [ring.one, ring.z, ring.mul(ring.z, ring.z)]
    for x, label in elements.items():
        for t, z in enumerate(roots):
            y = ring.mul(x, z)
            for sign in (1, -1):
                value = ring.scale(y, sign)
                if not value not in group:
                    raise ValueError('Failed exact obligation: value not in group')
                group[value] = label + (t, sign)
    if full23 and (not factors):
        RATIO_BOX = dict(group)
    if full23 and factors:
        for value, label in RATIO_BOX.items():
            translated = []
            for i in range(4):
                a, b = label[2 * i:2 * i + 2]
                translated += [a + b, -a + 2 * b]
            translated = tuple(translated) + label[-2:]
            if value in group:
                if not group[value] == translated:
                    raise ValueError('Failed exact obligation: group[value] == translated')
            group[value] = translated
    found = []
    mixed = []
    for x, label in group.items():
        y = ring.add(ring.one, ring.scale(x, -1))
        if y not in group:
            continue
        other = group[y]
        found.append([label, other])
        edges = {j for j in range(len(pairs)) if any(label[2 * j:2 * j + 2]) or any(other[2 * j:2 * j + 2])}
        if len(edges) > 1:
            mixed.append([label, other])
    outside_ratio_lattice = []
    if factors:
        for solution in found:
            if any(((row[2 * i] + row[2 * i + 1]) % 3 for row in solution for i in range(4))):
                outside_ratio_lattice.append(solution)
    labels = {tuple(x) for x, y in found}

    def inverse_label(x):
        return tuple((-a for a in x[:-2])) + (-x[-2] % 3, x[-1])

    def negative_quotient_label(x, y):
        return tuple((a - b for a, b in zip(x[:-2], y[:-2]))) + ((x[-2] - y[-2]) % 3, -x[-1] * y[-1])
    symmetry_closed = all((label in labels for x, y in found for label in [tuple(x), tuple(y), inverse_label(x), inverse_label(y), negative_quotient_label(x, y), negative_quotient_label(y, x)]))
    if full23:
        if not symmetry_closed:
            raise ValueError('Failed exact obligation: symmetry_closed')
    return {'pairs': [[str(A), str(B)] for A, B in pairs], 'radius': radius, 'circuit_scalar': str(circuit_scalar), 'factor_generators': factors, 'searched': len(group), 'solutions': found, 'mixed': mixed, 'count': len(found), 'mixed_count': len(mixed), 'symmetry_closed': symmetry_closed, 'outside_ratio_lattice': outside_ratio_lattice, 'outside_ratio_lattice_count': len(outside_ratio_lattice)}

def run():
    out = {'valuation_ranks_mod_3': {}, 'searches': {}}
    for name, f in ft.FIX.items():
        rhos = [Q(2 ** a * y, f['mult'] * n) for n, a, y in f['rows']]
        primes = ft.support(rhos)
        rank = modrank([ft.val_vec(r, primes) for r in rhos])
        out['valuation_ranks_mod_3'][name] = {'edges': len(rhos), 'rank': rank}
    for name in ['M5', 'F13', 'F17', 'R47']:
        f = ft.FIX[name]
        pairs = [(small, big) for big, small in ft.pairs_of(f['rows'], f['mult'], f['c'], f['denom'])[:2]]
        result = search(pairs, radius=2)
        out['searches'][name + '_two_edges'] = result
    rows = ft.cycle_rows(19, 3, 37)
    if not rows == [(19, 1, 47), (47, 1, 89), (89, 4, 19)]:
        raise ValueError('Failed exact obligation: rows == [(19, 1, 47), (47, 1, 89), (89, 4, 19)]')
    pairs = [(Q(3 * n, 37), Q(2 ** a * y, 37)) for n, a, y in rows]
    for A, B in pairs:
        if not B - A == 1:
            raise ValueError('Failed exact obligation: B - A == 1')
    result = search(pairs, radius=1, circuit_scalar=Q(4, 3))
    out['searches']['rational_37_circuit'] = result
    pairs = [(Q(A), Q(A + 1)) for A in [1, 2, 3, 8]]
    for factors in [False, True]:
        result = search(pairs, radius=1, full23=True, factors=factors)
        key = 'full_23_factors' if factors else 'full_23_ratios'
        out['searches'][key] = result
    return out
