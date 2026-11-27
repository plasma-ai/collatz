"""Full unit image at the declared 65/41 defect, with each generator charged."""
import json
import math
import sympy as sp
from sympy.matrices.normalforms import hermite_normal_form
from flint import fmpz_poly
from local_lifts import source, core
from finite_rotation import gamma, word_of_profile
from algebra import poly_of_defect
from paths import OUTPUT

def unit_image():
    a, k = (65, 41)
    d = 2 ** a - 3 ** k
    factors = sp.factorint(d)
    if not all((e == 1 and sp.isprime(p) for p, e in factors.items())):
        raise AssertionError('Failed exact obligation: all((e == 1 and sp.isprime(p) for p, e in factors.items()))')
    primes = sorted(map(int, factors))
    g = gamma(a, k, d)
    polynomials = {'theta': [0, 1], 'theta-1': [-1, 1], 'theta+1': [1, 1], 'theta^2-theta-1': [-1, -1, 1], 'theta^2-theta+1': [1, -1, 1]}
    mod = fmpz_poly([-2] + [0] * (k - 1) + [1])
    generators = {'2': 2, '3': 3}
    charges = {}
    for name, coeff in polynomials.items():
        n = abs(int(mod.resultant(fmpz_poly(coeff))))
        cc = core(n)[0]
        value = sum((c * pow(g, i, d) for i, c in enumerate(coeff))) % d
        charges[name] = {'norm': str(n), 'prime_to_6_norm': str(cc), 'residue': str(value), 'invertible_mod_D': math.gcd(value, d) == 1}
        if cc == 1:
            generators[name] = value
    roots = [int(sp.primitive_root(p)) for p in primes]
    diag = sp.diag(*[p - 1 for p in primes])
    cols = []
    for name, value in generators.items():
        col = [int(sp.discrete_log(p, value % p, r)) for p, r in zip(primes, roots)]
        if not all((pow(r, e, p) == value % p for p, r, e in zip(primes, roots, col))):
            raise AssertionError('Failed exact obligation: all((pow(r, e, p) == value % p for p, r, e in zip(primes, roots, col)))')
        cols.append(col)
    H = hermite_normal_form(diag.row_join(sp.Matrix.hstack(*[sp.Matrix(c) for c in cols])))
    index = int(abs(H.det()))
    defect = {1} | set(range(3, a - k))
    word = word_of_profile(a, k, defect)
    n, bits, dd = source(word)
    if not (dd == d and math.gcd(n[0], d) == 1):
        raise AssertionError('Failed exact obligation: dd == d and math.gcd(n[0], d) == 1')
    P = poly_of_defect(k, defect)
    val = sum((c * pow(g, j, d) for j, c in enumerate(P))) % d
    Fval = n[0] * pow(pow(3, k - 1, d), -1, d) % d
    locations = {}
    for name, value in [('F', Fval), ('P', val)]:
        col = sp.Matrix([int(sp.discrete_log(p, value % p, r)) for p, r in zip(primes, roots)])
        aug = hermite_normal_form(H.row_join(col))
        locations[name] = {'value': str(value), 'log_vector': list(map(int, col)), 'augmented_index': int(abs(aug.det())), 'in_generated_image': all((v.q == 1 for v in H.inv() * col))}
    return {'A': a, 'K': k, 'D': str(d), 'factors': primes, 'primitive_roots': roots, 'charged_polynomials': charges, 'generators': list(generators), 'log_columns': cols, 'image_index': index, 'locations': locations}

def main():
    row = unit_image()
    if not row['image_index'] == 1:
        raise AssertionError("Failed exact obligation: row['image_index'] == 1")
    if not all((r['in_generated_image'] for r in row['locations'].values())):
        raise AssertionError("Failed exact obligation: all((r['in_generated_image'] for r in row['locations'].values()))")
    if not not row['charged_polynomials']['theta^2-theta-1']['invertible_mod_D']:
        raise AssertionError("Failed exact obligation: not row['charged_polynomials']['theta^2-theta-1']['invertible_mod_D']")
    (OUTPUT / 'unit_image.json').write_text(json.dumps(row, indent=2))
