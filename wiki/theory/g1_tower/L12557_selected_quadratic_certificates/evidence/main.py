"""Check the finite selected-quadratic certificates for L12557.

Domain: six sources at m=33,43; four boundary certificates; fifteen split-ray
and fifteen three-row approximant certificates at m=33,43,56; rational cycles
at m=8. Full integer kernels are reconstructed by unimodular HNF. All theorem
checks use integers or rational arithmetic (python-flint and Fraction).
No lattice reduction, optimizer, cached success, private input or network is
used. Logarithms only check the displayed rounded diagnostics.

From the repository root:
uv run --no-sync python wiki/theory/g1_tower/L12557_selected_quadratic_certificates/evidence/main.py

Expected runtime: under two minutes, one thread, under 4 GiB. The default is
the full check; --quick is intentionally absent. This finite evidence proves
no cofinal H1 estimate and supplies no independent verification tier.
"""

import json
import math
import sys
from fractions import Fraction as Q
from functools import reduce
from math import gcd
from pathlib import Path

from flint import ctx, fmpq_mat, fmpz_mat
from util import arithmetic as ar

from tools import evidence_parser

HERE = Path(__file__).resolve().parent
ASSETS = HERE / 'assets'
need = ar.need
RHO = ar.RHO


def read(name):
    return json.loads((ASSETS / name).read_text())


def load_group(prefix):
    return {p.stem.removeprefix(prefix + '_').rsplit('_', 1)[0] + ':'
            + p.stem.rsplit('_', 1)[1]: json.loads(p.read_text())
            for p in sorted(ASSETS.glob(prefix + '_*.json'))}


def lg(x):
    x = Q(x)
    return math.log2(x.numerator) - math.log2(x.denominator)


def reported(exact, displayed):
    need(abs(lg(exact) - displayed) < 1e-8, 'rounded logarithmic diagnostic')


def check_dual(forms, values, dual, primal, q, rec):
    m = len(primal[0])
    need(len(dual) == 3 * m, 'complete weighted dual shape')
    for A, h in zip(forms, values):
        pair = sum(Q(x) * RHO**a * dual[j * m + a]
                   for j, p in enumerate(A) for a, x in enumerate(p))
        need((pair - Q(h, q)).denominator == 1,
             'specified dual coset on entire integral lattice')
    lower, upper = 1 / (q * q * ar.norm2(primal)), sum(x * x for x in dual)
    need(lower == Q(rec['exact_lower_squared'])
         and upper == Q(rec['exact_upper_squared']) and 0 < lower <= upper,
         'exact selected primal and dual norm bounds')
    reported(ar.norm(primal), rec['primal_log2_l1'])


def check_ternary(src, cases):
    for key, item in cases.items():
        name, ms = key.split(':')
        m = int(ms)
        c, C = src[name]
        rec, data = item['record'], item['data']
        forms, fs = ar.lattice(c, m)
        head = [-P[0][-1] for P in forms]
        need(reduce(gcd, head, 0) == rec['head_ideal'], 'entire head ideal')
        for A, h in zip(forms, head):
            need((ar.evaluate(A, 0, m) + 2**(m - 1) * h) % 3 == 0,
                 'universal head congruence, constant part')
            need(all(sum(x * 2**a * 3**(m - 1 - a)
                         for a, x in enumerate(A[j])) % 3 == 0
                     for j in (1, 2)), 'universal head congruence, source terms')
        if rec['character'] == 'head':
            values = head
            character = lambda P: -P[0][-1]
        else:
            k = int(rec['character'].split('^')[1].split()[0])
            image = [ar.evaluate(P, -C, m) for P in forms]
            need(ar.v3(reduce(gcd, image, 0)) == k, 'full ternary image layer')
            values = [v // 3**k for v in image]
            character = lambda P: ar.evaluate(P, -C, m) // 3**k
        P = data['primal']
        ar.contact(P, fs, m)
        need(character(P) % 3 != 0, 'selected ternary representative')
        need(ar.content(P) == 1, 'complete ternary coefficient content')
        check_dual(forms, values, list(map(Q, data['dual'])), P, 3, rec)
        if C is not None:
            I = ar.evaluate(P, -C, m)
            need(I != 0 and I % 2**(2 * m - 2) == 0, 'original ternary escape')
            need(2**(2 * m - 2) <= abs(I) <= 3**(m - 1) * C*C * ar.norm(P),
                 'ordinary integer consumer with complete price')


def check_binary(src, cases, shells):
    for key, item in cases.items():
        name, ms = key.split(':')
        m = int(ms)
        N = 2 * m - 2
        c, C = src[name]
        rec, data = item['record'], item['data']
        precision = len(c) + (ar.exponent(c) if rec['literal'] else 0)
        need(precision == rec['precision'], 'entire literal omitted-tail precision')
        value = ar.residue(c, precision)
        need(value == int(data['source_residue']), 'exact source residue')
        if C is not None:
            need((value + C) % 2**precision == 0, 'unchanged fixed source')
        forms, fs = ar.lattice(c, m)
        image = [ar.evaluate(P, value, m) for P in forms]
        k = min(ar.v2(x) for x in image)
        need(k == rec['valuation'] and k < precision, 'entire binary image layer')
        if rec['literal']:
            e = ar.exponent(c[: (m + 1) // 2])
            need(e == rec['uniform_extra'] and k >= N + e,
                 'uniform literal precision improvement')
        P = data['primal']
        ar.contact(P, fs, m)
        need(ar.content(P) == 1, 'complete binary coefficient content')
        need(ar.v2(ar.evaluate(P, value, m)) == k, 'selected first binary layer')
        check_dual(forms, [x // 2**k for x in image],
                   list(map(Q, data['dual'])), P, 2, rec)
        if C is not None:
            actual = [ar.evaluate(A, -C, m) for A in forms]
            need(min(ar.v2(x) for x in actual) == k, 'actual full source valuation')
            need(all((a // 2**k - b // 2**k) % 2 == 0
                     for a, b in zip(actual, image)), 'actual source character')
            I = ar.evaluate(P, -C, m)
            need(I != 0 and ar.v2(I) == k, 'first-layer actual source escape')
            need(2**k <= abs(I) <= 3**(m - 1) * C*C * ar.norm(P),
                 'strengthened integer consumer')
        sh = shells[key]
        D = sh['coefficientwise_precision']
        need(D < len(c), 'coefficientwise minimum has full tail certificate')
        fresh = min(a + kk + ar.v2(fs[j][kk])
                    for j in (1, 2) for a in range(m - 1)
                    for kk in range(N - a, D + 1) if fs[j][kk])
        need(fresh == D and D <= k, 'coefficientwise and saturated precisions')
        need(any(v // 2**D % 2 for v in image) == sh['first_shell_present'],
             'exact first possible shell obstruction')
        for A, value_A in zip(forms, image):
            jet = ar.series(A, fs, k + 1)
            numerator = sum(jet[ell] * 2**ell * 3**(k - ell)
                            for ell in range(N, k + 1))
            need(numerator % 2**k == 0
                 and (numerator // 2**k - value_A // 2**k) % 2 == 0,
                 'complete escaped-jet character')
        rowg = [reduce(gcd, (fs[j][ell - a] for j in (1, 2)
                            for a in range(m - 1)), 0) for ell in range(m, N)]
        need(list(map(str, rowg)) == sh['row_contents'], 'full row contents')


def check_boundary(src, ternary, cases):
    for key, item in cases.items():
        name, ms = key.split(':')
        m = int(ms)
        N = 2 * m - 2
        c = src[name][0][:N]
        fs = [[1] + [0] * (N - 1), c, ar.conv(c, c, N)]
        affine = item['affine']['data']
        t = list(map(Q, affine['t']))
        u, cols = affine['integer_extension'], affine['columns']
        expected_cols = [[0, a] for a in range(m)]
        expected_cols += [[j, a] for j in (1, 2) for a in range(m - 1)]
        need(cols == expected_cols and len(t) == N, 'full affine contact coordinates')
        h = [-int(j == 0 and a == m - 1) for j, a in cols]
        old = [Q(hv, 3) + uu + sum(fs[j][ell - a] * t[ell]
                                   for ell in range(a, N))
               for (j, a), hv, uu in zip(cols, h, u)]
        dual = list(map(Q, ternary[key]['data']['dual']))
        need(all(old[i] / RHO**a == dual[j * m + a]
                 for i, (j, a) in enumerate(cols)), 'exact affine dual reconstruction')
        # The two complete endpoint identities include the truncated terminal zeros.
        staircase = [1 + sum(c[:k + 1]) for k in range(N)]
        staircase_square = ar.conv(staircase, staircase, N)
        tt = t + [Q(0)] * (2 * N + 3)
        for a in range(m):
            T1 = sum(c[k] * tt[a + k] for k in range(N - a))
            T2 = sum(fs[2][k] * tt[a + k] for k in range(N - a))
            first = sum(staircase[k] * (tt[a + k] - tt[a + k + 1])
                        for k in range(N - a))
            second = sum(staircase_square[k]
                         * (tt[a + k] - 2 * tt[a + k + 1] + tt[a + k + 2])
                         for k in range(N - a))
            need(T1 + t[a] == first and T2 + 2*T1 + t[a] == second,
                 'full first and second endpoint convolutions')
            b = 0
            while b < N - a:
                end = b + 1
                while end < N - a and staircase[end] == staircase[b]:
                    end += 1
                need(sum(staircase[k] * (tt[a+k] - tt[a+k+1])
                         for k in range(b, end))
                     == staircase[b] * (tt[a+b] - tt[a+end]),
                     'every complete constant endpoint block')
                b = end
        shift = [Q(0)] * N
        for i, (j, a) in enumerate(cols):
            if j == 0:
                shift[a] = u[i]
        t = [x + y for x, y in zip(t, shift)]
        u = [x - sum(fs[j][ell - a] * shift[ell] for ell in range(a, N))
             for x, (j, a) in zip(u, cols)]
        need(all(x.denominator == 1 for x in u), 'integral low-head correction')
        low = [t[a] - Q(int(a == m - 1), 3) for a in range(m)]
        frozen = [Q(int(a == m - 1), 3) if a < m else t[a] for a in range(N)]
        new = [Q(hv, 3) + uu + sum(fs[j][ell-a] * frozen[ell]
                                   for ell in range(a, N))
               for (j, a), hv, uu in zip(cols, h, u)]
        need(all(new[i] == 0 for i, (j, _) in enumerate(cols) if j == 0),
             'exactly frozen low coordinates')
        masses = [sum(Q(x) * RHO**k for k, x in enumerate(f)) for f in fs[1:]]
        low2 = sum((x / RHO**a)**2 for a, x in enumerate(low))
        old2 = sum((x / RHO**a)**2 for x, (_, a) in zip(old, cols))
        new2 = sum((x / RHO**a)**2 for x, (_, a) in zip(new, cols))
        for j, mass in zip((1, 2), masses):
            difference = sum(((new[i] - old[i]) / RHO**a)**2
                             for i, (jj, a) in enumerate(cols) if jj == j)
            need(difference <= mass**2 * low2, 'weighted convolution norm bound')
        K2 = 1 + sum(x*x for x in masses)
        need(new2 <= K2 * old2, 'complete boundary freezing loss')
        frozen_rec = item['freeze']
        need(old2 == Q(frozen_rec['old_norm2'])
             and new2 == Q(frozen_rec['new_norm2'])
             and K2 == Q(frozen_rec['factor_squared']), 'exact frozen norms')
        freecols = [(j, a) for j in (1, 2) for a in range(m - 1)]
        T = fmpz_mat([[fs[j][ell-a] for ell in range(m, N)] for j, a in freecols])
        period = item['period']
        H = fmpz_mat(period['data']['period_basis'])
        Bq = fmpq_mat(T) * fmpq_mat(H).inv()
        need(all(Bq[i, j].denominator == 1 for i in range(Bq.nrows())
                 for j in range(Bq.ncols())), 'whole period image inclusion')
        B = fmpz_mat([[int(Bq[i, j]) for j in range(Bq.ncols())]
                     for i in range(Bq.nrows())])
        reduced = item['reduced']
        L = fmpz_mat(reduced['data']['left_inverse'])
        eye = fmpz_mat([[int(i == j) for j in range(m - 2)] for i in range(m - 2)])
        need(L*B == eye and L*T == H, 'integer reverse inclusion and full periods')
        determinant = abs(int(H.det()))
        need(ar.v2(determinant) == period['record']['tail_period_index_v2'],
             'full period binary index')
        need(determinant // 2**ar.v2(determinant) == 1, 'full period has no odd index')
        Pmat = fmpz_mat([[int(i == j) for j in range(len(freecols))]
                        for i in range(len(freecols))]) - B*L
        need(Pmat*B == fmpz_mat(len(freecols), m - 2) and Pmat*Pmat == Pmat,
             'exact integral boundary projector')
        selected_row = reduced['data']['selected_row']
        A = ar.complete([int(Pmat[selected_row, j]) for j in range(Pmat.ncols())],
                        freecols, fs, m)
        need(A == reduced['data']['selected_form'], 'full selected projector completion')
        maxrow2 = max(sum((Q(int(Pmat[i, j])) * RHO**a)**2
                         for j, (_, a) in enumerate(freecols))
                      for i in range(Pmat.nrows()))
        need(maxrow2 == Q(reduced['data']['max_row_norm_squared']),
             'priced entire projector inverse bound')
        for obj in (period, reduced):
            A = obj['data']['selected_form']
            ar.contact(A, fs, m)
            need(A[0][-1] % 3 != 0, 'selected completed inverse witness')
            content = ar.content(A)
            need(content == obj['data']['content'] and content % 3 != 0,
                 'entire inverse witness content')
            primitive = [[x // content for x in p] for p in A]
            ar.contact(primitive, fs, m)
            if 'primitive' in obj['data']:
                need(primitive == obj['data']['primitive'], 'primitive inverse witness')
            reported(ar.norm(primitive), obj['record']['primitive_selected_log2'])
        t_old = list(map(Q, affine['t']))[m:N]
        t_new = list(map(Q, period['data']['reduced_tail']))
        change = fmpq_mat(T) * fmpq_mat([[str(x-y)] for x, y in zip(t_old, t_new)])
        need(all(change[i, 0].denominator == 1 for i in range(change.nrows())),
             'full tail period equivalence')


def check_cones(src, cases):
    for key, item in cases.items():
        name, ms = key.split(':')
        m = int(ms)
        c, C = src[name]
        fs = {1: c, 2: ar.conv(c, c, len(c))}
        rec, ray = item['record'], item['ray']
        need(ray is not None, 'constructed positive ray')
        ps = [c[:k+1] for k in rec['anchors']]
        products = []
        for i, p in enumerate(ps):
            for q in ps[i:]:
                plus = [-((p[a] if a < len(p) else 0) + (q[a] if a < len(q) else 0))
                        for a in range(max(len(p), len(q)))]
                products.append([ar.conv(p, q, len(p) + len(q) - 1), plus, [1]])
        A = [[0]*m for _ in range(3)]
        signs = [Q(0)] * len(products)
        columns = []
        for x, (k, a) in zip(ray['lift'], ray['columns']):
            signs[k] += x * RHO**a
            col = [[0]*m for _ in range(3)]
            for j, poly in enumerate(products[k]):
                for b, y in enumerate(poly):
                    need(a+b < m, 'full split polynomial degree')
                    A[j][a+b] += x*y
                    col[j][a+b] = y
            columns.append(col)
        need(A == ray['form'], 'complete integral split-product lift')
        need(signs == [0]*(len(products)-1) + [ray['ray_scalar']]
             and ray['ray_scalar'] > 0, 'positive one-coordinate source ray')
        ar.contact(A, fs, m)
        need(ar.content(A) == ray['content'], 'full split-form content')
        primitive = [[x // ray['content'] for x in p] for p in A]
        need(primitive == ray['primitive'], 'complete primitive split form')
        ar.contact(primitive, fs, m)
        reported(ar.norm(primitive), rec['ray_primitive_log2_norm'])
        if C is not None:
            I = ar.evaluate(primitive, -C, m)
            need(I > 0 and I % 2**(2*m-2) == 0, 'positive original-source escape')
        if item['cone'] is not None:
            ar.contact(item['cone'], fs, m)
            need(ar.evaluate(item['cone'], -C, m) != 0, 'small cone witness escapes')
        if name == 'half_clock':
            M = fmpz_mat([[x for p in col for x in p] for col in columns])
            contact = fmpz_mat([ar.series(col, fs, 2*m-2) for col in columns])
            need(M.nrows() - M.rank() == rec['syzygy_rank']
                 and M.nrows() - contact.rank() == rec['kernel_rank']
                 and M.rank() - contact.rank() == rec['form_rank'],
                 'full representation and zero-polynomial rank separation')


def check_approximants(src, cases):
    for key, item in cases.items():
        name, ms = key.split(':')
        m = int(ms)
        c, C = src[name]
        fs = {1: c, 2: ar.conv(c, c, len(c))}
        data = item['data']
        N = 2*m-2
        det = ar.detpoly(data['unshifted'])
        need(det.degree() == N and det[N] == int(data['determinant']) != 0
             and all(det[i] == 0 for i in range(N)), 'exact monomial determinant')
        need(len(data['rows']) == 3, 'all three rows fit normal caps')
        for A, price in zip(data['rows'], item['record']['prices']):
            ar.contact(A, fs, m)
            need(ar.content(A) == 1, 'primitive full approximant content')
            reported(ar.norm(A), price)
        images = [[sum(x*2**a*3**(m-1-a) for a, x in enumerate(p)) for p in A]
                  for A in data['rows']]
        need(fmpz_mat(images).rank() == 3, 'independent specialized images')
        if C is not None:
            need(any(ar.evaluate(A, -C, m) for A in data['rows']), 'fixed-source escape')


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    sys.set_int_max_str_digits(0)
    ctx.threads = 1
    records = read('sources.json')
    length = 140
    src = dict(half_clock=ar.half_clock(length),
               unit_reset=ar.half_clock(length, unit=True),
               unit327=ar.literal(records['unit'], length),
               primitive5152=ar.literal(records['primitive'], length),
               x27=ar.integer_source(27, length), nonliteral3=ar.digits(length),
               greedy3=ar.digits(length, greedy=True))
    for c, C in src.values():
        if C is not None:
            need((ar.residue(c, length) + C) % 2**length == 0, 'complete source prefix')
    ternary, binary = load_group('ternary'), load_group('binary')
    shells = read('shells.json')
    domain = {f'{name}:{m}' for name in src if name != 'greedy3' for m in (33, 43)}
    need(set(ternary) == set(binary) == set(shells) == domain, 'full selected-class domain')
    check_ternary(src, ternary)
    check_binary(src, binary, shells)
    boundary = load_group('boundary')
    need(set(boundary) == {f'{s}:{m}' for s in ('half_clock', 'nonliteral3')
                           for m in (33, 43)}, 'complete boundary domain')
    check_boundary(src, ternary, boundary)
    cones, approximants = load_group('cones'), load_group('approximants')
    common_domain = {f'{s}:{m}' for s in ('half_clock', 'unit_reset', 'unit327', 'x27')
                     for m in (33, 43, 56)}
    need(set(cones) == common_domain | {f'greedy3:{m}' for m in (33, 43, 56)},
         'complete split-ray domain')
    need(set(approximants) == common_domain | {f'nonliteral3:{m}' for m in (33, 43, 56)},
         'complete approximant domain')
    check_cones(src, cones)
    check_approximants(src, approximants)
    m, length = 8, 40
    controls = [('native', 3, 3, [2**i for i in range(length)]),
                ('signed', 3, -9, [2**(i//2) if i % 2 == 0 else 0 for i in range(length)]),
                ('quinary', 5, 4, [7*8**((i-2)//2) if i >= 2 and i % 2 == 0 else 0
                                    for i in range(length)])]
    for name, multiplier, C, c in controls:
        forms, _ = ar.lattice(c, m)
        need(all(ar.evaluate(A, -C, m, multiplier) == 0 for A in forms),
             name + ' entire captured source image')
    need((1-2*RHO)*(-3)-1 == 0 and (1-2*RHO*RHO)*9-1 == 0, 'native and signed roots')
    r5 = Q(2, 5)
    need((1-8*r5*r5)*(-4)-7*r5*r5 == 0, 'quinary cycle root')
    need(27 < 32 < 125 and 5 > 4, 'native and quinary closing margins')
    need(all(Q(9, 4096)*M - Q(63, 4096) == Q(9*(M-7), 4096)
             for M in (0, 7, 11)), 'unchanged Delta polynomial')
    return ar.CHECK.finish()


if __name__ == '__main__':
    raise SystemExit(main())
