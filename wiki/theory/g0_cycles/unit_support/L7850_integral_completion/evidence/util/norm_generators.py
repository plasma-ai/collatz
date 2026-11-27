"""First norm/3-Kummer tests, using exact ramification and residue congruences.

The rows are necessary tame local norm conditions, not a Selmer computation.
The full norm calculation concerns the displayed generated subgroup only.
"""
from fractions import Fraction
from itertools import product
from sympy import factorint
from . import fixtures as ft

def mod_rank(rows, ell):
    a = [[x % ell for x in row] for row in rows]
    pivot = 0
    for j in range(3):
        hit = next((i for i in range(pivot, len(a)) if a[i][j]), None)
        if hit is None:
            continue
        a[pivot], a[hit] = (a[hit], a[pivot])
        inv = pow(a[pivot][j], -1, ell)
        a[pivot] = [v * inv % ell for v in a[pivot]]
        for i in range(len(a)):
            if i != pivot:
                c = a[i][j]
                a[i] = [(v - c * w) % ell for v, w in zip(a[i], a[pivot])]
        pivot += 1
    return pivot

def run():
    out = {}
    for name, f in ft.FIX.items():
        records = []
        pairs = ft.pairs_of(f['rows'], f['mult'], f['c'], f['denom'])
        for B, A in pairs:
            rho = B / A
            v = dict(factorint(rho.numerator))
            for p, e in factorint(rho.denominator).items():
                v[p] = v.get(p, 0) - e
            conditions = []
            for p, e in sorted(v.items()):
                if p == 3 or e % 3 == 0:
                    continue
                q = p if p % 3 == 1 else p * p
                if (q - 1) % 9 == 0:
                    continue
                conditions.append(dict(prime=int(p), valuation=int(e), residue_size=int(q), row=[1, -1, -1] if e > 0 else [1, 0, 0]))
            records.append(dict(rho=str(rho), conditions=conditions, condition_rank=mod_rank([r['row'] for r in conditions], 3)))
        out[name] = records
    counts = {0: 0, 3: 0, 6: 0}
    prefactor_exponent = 0
    for s, a, b in product(range(3), repeat=3):
        prefactor_exponent += 6 * a
        counts[(3 * b - 6 * a) % 9] += 1
    if not (prefactor_exponent % 9 == 0 and set(counts.values()) == {9}):
        raise ValueError('Failed exact obligation: prefactor_exponent % 9 == 0 and set(counts.values()) == {9}')
    out['T1_full_norm'] = dict(relative_degree=27, conjugate_counts=counts, scalar_exponent_mod9=prefactor_exponent % 9, conclusion='Norm_L9/L3(u9,0) = u3,0^9')
    for name, row in out.items():
        pass
    return out
