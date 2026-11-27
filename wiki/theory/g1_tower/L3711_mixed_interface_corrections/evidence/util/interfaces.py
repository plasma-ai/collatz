"""Complete four-part depth boundary and mixed-interface Gram corrections."""
from checks import require
from pathlib import Path
import argparse
import json
import time
import sympy as sp
from polynomials import orbit, add, multiply, inner, adjoint, clean
from source_checks import source_residue

def boundary(xs, a=3, c=1):
    ds = []
    for x in xs:
        y = (a - 2) * x + c
        require(y > 0, 'y > 0')
        ds.append((y & -y).bit_length() - 1)
    one = {(0, 0): 1}
    ao, ae = ({(0, 0): 1, (1, -1): -1}, {(0, 0): 1, (1, 0): -1})
    q = multiply(ao, ae, 'laurent')
    f = {(t, d): 1 for t, d in enumerate(ds)}
    g = multiply(q, f, 'laurent')
    initial = multiply({(0, ds[0]): 1}, ae, 'laurent') if xs[0] % 2 else ao
    exit_terms, entry_terms = ({}, {})
    for t in range(1, len(xs)):
        if xs[t - 1] % 2 and (not xs[t] % 2):
            exit_terms = add(exit_terms, {(t + 1, 0): 1, (t + 1, -1): -1})
        elif not xs[t - 1] % 2 and xs[t] % 2:
            entry_terms = add(entry_terms, add(multiply({(t, ds[t]): 1}, ae, 'laurent'), multiply({(t, 0): -1}, ao, 'laurent')))
    last = multiply({(len(xs), ds[-1] - 1): -1}, ae, 'laurent') if xs[-1] % 2 else multiply({(len(xs), 0): -1}, ao, 'laurent')
    pieces = {'initial': initial, 'odd_exit': exit_terms, 'even_entry': entry_terms, 'terminal': last}
    total = {}
    for v in pieces.values():
        total = add(total, v)
    require(total == g, 'total == g')
    return (q, f, g, pieces)

def solve(xs, a=3, c=1, rounds=1):
    q, f, g, pieces = boundary(xs, a, c)
    one = {(0, 0): 1}
    basis, names = ([one], ['one'])
    pq = adjoint(q, q, 'laurent', True)
    if pq:
        basis.append(pq)
        names.append('Q*Q')
    for i, gi in pieces.items():
        for j, gj in pieces.items():
            p = adjoint(gi, gj, 'laurent', True)
            if p:
                basis.append(p)
                names.append(i + '*' + j)
    first_count = len(basis)
    layer_indices = list(range(1, first_count))
    for level in range(1, rounds):
        next_indices = []
        for i in layer_indices:
            p = basis[i]
            ap = add(adjoint(q, multiply(q, p, 'laurent'), 'laurent', True), adjoint(g, multiply(g, p, 'laurent'), 'laurent', True))
            if ap:
                next_indices.append(len(basis))
                basis.append(ap)
                names.append('A(' + names[i] + ')')
        layer_indices = next_indices
    images = [(multiply(q, p, 'laurent'), multiply(g, p, 'laurent')) for p in basis]
    gram = sp.Matrix([[inner(v[0], w[0]) + inner(v[1], w[1]) for w in images] for v in images])
    pivots = gram.rref()[1]
    require(pivots[0] == 0, 'pivots[0] == 0')
    gs = gram.extract(pivots, pivots)
    coefs = [sp.Integer(1)] + list(-gs[1:, 1:].inv() * gs[1:, 0])
    energy = (sp.Matrix(coefs).T * gs * sp.Matrix(coefs))[0]
    k = {}
    for i, v in zip(pivots, coefs):
        for z, coeff in basis[i].items():
            k[z] = k.get(z, 0) + v * coeff
    k = clean(k)
    require(k[0, 0] == 1 and all((t > 0 or z == 0 for t, z in k)), 'k[0, 0] == 1 and all((t > 0 or z == 0 for t, z in k))')
    h, hf = (multiply(q, k, 'laurent'), multiply(g, k, 'laurent'))
    require(multiply(h, f, 'laurent') == hf, "multiply(h, f, 'laurent') == hf")
    require(inner(h, h) + inner(hf, hf) == energy, 'inner(h, h) + inner(hf, hf) == energy')
    full_r = add(adjoint(q, q, 'laurent', True), adjoint(g, g, 'laurent', True))
    separated_r = {}
    for p in basis[1:first_count]:
        separated_r = add(separated_r, p)
    require(full_r == separated_r, 'full_r == separated_r')
    qr, gr = (multiply(q, full_r, 'laurent'), multiply(g, full_r, 'laurent'))
    cross = inner(q, qr) + inner(g, gr)
    denom = inner(qr, qr) + inner(gr, gr)
    first = sp.Rational(inner(q, q) + inner(g, g)) - sp.Rational(cross * cross, denom)
    require(energy <= first, 'energy <= first')
    return {'seed': xs[0], 'N': len(xs), 'a': a, 'c': c, 'rounds': rounds, 'initial_energy': inner(q, q) + inner(g, g), 'first_Krylov_energy': str(first), 'first_Krylov_float': float(first), 'separated_energy': str(energy), 'separated_float': float(energy), 'available_directions': len(basis) - 1, 'independent_directions': len(pivots) - 1, 'basis_and_coefficients': [[names[i], str(v)] for i, v in zip(pivots, coefs)], 'support_h': len(h), 'support_hF': len(hf), 'max_time_hF': max((t for t, _ in hf))}
