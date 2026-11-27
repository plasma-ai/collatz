"""Exact retained finite checks; output is diagnostic, never a premise."""
from common import ASSETS, OUTPUT, require, load_basis
from pathlib import Path
import sys, json
from math import gcd, log2
from pencil import coords, polypair
from common import M
from flint import fmpz_poly, fmpq_poly, fmpq
HERE = ASSETS
sys.set_int_max_str_digits(0)
reports = []
for k in (3, 4, 5):
    T = 4 ** k - 1
    c = (T - 1) // 2
    b = 2 * k + 21
    h = c + b
    dat = json.loads((HERE / f'pencil_{k}.json').read_text())
    delta = int(dat['delta'])
    d = abs(delta) // 2
    m0, m1, n0, n1 = map(int, dat['pencil'])
    res = (m0 * n1 - m1 * n0) % d
    ri = pow(res, -1, d)

    def centre(x):
        return (x + d // 2) % d - d // 2
    C = [[centre(ri * (m1 * n1 - m0 * n0)), centre(ri * (m0 * m0 - m1 * m1))], [centre(ri * (n1 * n1 - n0 * n0)), centre(ri * (m0 * n0 - m1 * n1))]]
    require(all(((sum((C[i][l] * C[l][j] for l in range(2))) - int(i == j)) % d == 0 for i in range(2) for j in range(2))), 'all(((sum((C[i][l] * C[l][j] for l in range(2))) - int(i == j)) % d == 0 for i in range(2) for j in range(2)))')
    U1, U2 = [tuple((fmpz_poly(comp) for comp in pair)) for pair in dat['minimal_pair']]
    src = load_basis(k)
    seed = src['P'][0]
    U = polypair(seed, h)
    co = coords(U, U1, U2, T, b)
    require(all((x % 2 == 0 for x in co)), 'all((x % 2 == 0 for x in co))')
    f = list(reversed([x // 2 for x in co[:b]]))
    g = list(reversed([x // 2 for x in co[b:]]))
    v1 = fmpz_poly([centre(C[0][0] * x + C[0][1] * y) for x, y in zip(f, g)])
    v2 = fmpz_poly([centre(C[1][0] * x + C[1][1] * y) for x, y in zip(f, g)])
    W = []
    for j in range(2):
        num = 2 * (v1 * U1[j] + v2 * U2[j])
        require(all((int(x) % delta == 0 for x in num.coeffs())), 'all((int(x) % delta == 0 for x in num.coeffs()))')
        W.append(num // delta)
    allcoeff = [int(x) for p in W for x in p.coeffs()]
    content = gcd(*allcoeff)
    W = tuple((p // content for p in W))
    pp = [tuple((fmpq_poly(p) for p in pair)) for pair in (U, W)]
    GG = fmpq_poly(list(M.signs(2 * k, True)))
    for pair in pp:
        M.contact(pair, GG, T, h)
    cross = M.determinant(*pp)
    margins = {}
    separates = {}
    for a, eta in ((3, 1), (3, -1), (5, 1), (5, -1)):
        w = fmpq(2 ** (2 * k + 25), a ** (2 * k + 18))
        sep = bool(cross(w))
        separates[str(a)] = sep
        require(sep, 'sep')
        forms = [M.stage_form(pair, k, M.grade(pair), True, a, eta) for pair in pp]
        require(forms[0][1][0] * forms[1][1][1] != forms[1][1][0] * forms[0][1][1], 'forms[0][1][0] * forms[1][1][1] != forms[1][1][0] * forms[0][1][1]')
        margins[f'{a},{eta}'] = [val[0] for val in forms]
    logs = [0.5 * log2(sum((int(x) ** 2 for p in pair for x in p.coeffs()))) for pair in (U, W)]
    rec = {'k': k, 'T': T, 'd_log': log2(d), 'matrix_max_log': log2(max((abs(x) for row in C for x in row))), 'pair_norm_logs': logs, 'raw_output_content': str(content), 'separates': separates, 'margins': margins, 'C': [[str(x) for x in row] for row in C], 'output': [[str(x) for x in p.coeffs()] for p in W]}
    vv = sum((int(x) ** 2 for P in (v1, v2) for x in P.coeffs()))
    ss = (c + 2) * sum((int(x) ** 2 for VV in (U1, U2) for P in VV for x in P.coeffs()))
    rec.update({'coordinate_centre_norm2': str(vv), 'sigma2_bound': str(ss), 'same_class_lower_log': 1 + 0.5 * log2(vv) - 0.5 * log2(ss)})
    reports.append(rec)
    print({key: val for key, val in rec.items() if key not in ('C', 'output', 'coordinate_centre_norm2', 'sigma2_bound')}, flush=True)
OUTPUT.joinpath((HERE / 'reciprocal_partner.json').name).write_text(json.dumps(reports, indent=2) + '\n')
