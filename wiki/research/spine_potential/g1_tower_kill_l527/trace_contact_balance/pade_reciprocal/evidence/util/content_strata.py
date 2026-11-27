"""Exact retained finite checks; output is diagnostic, never a premise."""
from common import ASSETS, OUTPUT, require, load_basis
from pathlib import Path
from math import gcd
import sys, json
from flint import fmpz_poly, fmpq_poly, fmpq
HERE = ASSETS
from pencil import coords, polypair, M
sys.set_int_max_str_digits(0)
reports = []
for k in (3, 4, 5):
    T = 4 ** k - 1
    c = (T - 1) // 2
    b = 2 * k + 21
    h = c + b
    dat = json.loads((ASSETS / f'pencil_{k}.json').read_text())
    d = int(dat['d'])
    U1, U2 = [tuple((fmpz_poly(p) for p in U)) for U in dat['minimal_pair']]
    seed = U1
    cv = [x // 2 for x in coords(seed, U1, U2, T, b)]
    require(gcd(d, *cv) == d, 'gcd(d, *cv) == d')
    rows = load_basis(k)['P']
    chosen = None
    for i, row in enumerate(rows):
        W = polypair(row, h)
        co = coords(W, U1, U2, T, b)
        require(all((x % 2 == 0 for x in co)), 'all((x % 2 == 0 for x in co))')
        co = [x // 2 for x in co]
        if gcd(d, *co) != 1:
            continue
        cross = M.determinant(tuple((fmpq_poly(p) for p in seed)), tuple((fmpq_poly(p) for p in W)))
        if all((cross(fmpq(2 ** (2 * k + 25), a ** (2 * k + 18))) for a in (3, 5))):
            chosen = (i, W, co)
            break
    require(chosen is not None, 'chosen is not None')
    i, W, co = chosen
    require(gcd(*(int(x) for p in W for x in p.coeffs())) == 1, 'gcd(*(int(x) for p in W for x in p.coeffs())) == 1')
    raw = tuple((d * p for p in W))
    rawcoords = [x // 2 for x in coords(raw, U1, U2, T, b)]
    require(all((x % d == 0 for x in rawcoords)), 'all((x % d == 0 for x in rawcoords))')
    require(gcd(*(int(x) for p in raw for x in p.coeffs())) == d, 'gcd(*(int(x) for p in raw for x in p.coeffs())) == d')
    for U in (seed, raw, W):
        M.contact(tuple((fmpq_poly(p) for p in U)), fmpq_poly(list(M.signs(2 * k, True))), T, h)
    reports.append({'k': k, 'eta': str(d), 'stratum_a': str(d), 'reduced_modulus': 1, 'target_basis_row': i, 'target_class_primitive': True, 'raw_complete_content': str(d), 'both_clock_crosses_nonzero': True, 'scope': 'zero reciprocal class contains a representative reducing to any prescribed primitive contact; no height selection is supplied'})
OUTPUT.joinpath((HERE / 'content_strata.json').name).write_text(json.dumps(reports, indent=2) + '\n')
print([{key: value for key, value in r.items() if key not in ('eta', 'stratum_a', 'raw_complete_content')} for r in reports])
