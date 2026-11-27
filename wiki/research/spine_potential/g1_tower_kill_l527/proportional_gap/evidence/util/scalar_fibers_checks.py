"""Exact finite scalar-deformation and integral-fiber evidence.

Integer/rational and prime-field arithmetic only. Retained polynomial tuples,
complete integral target-line bases, and a Padé pair are checked directly.
The finite bounds do not imply a cofinal escape or content estimate.
"""

from __future__ import annotations

import gzip
import json
import math
from functools import cache
from pathlib import Path

from flint import fmpq, fmpq_poly, fmpz_mat, nmod_mat, nmod_poly

from util import polynomial_parameter as P, scalar_deformation as U
from util.asymmetric_windows import expected
from util.polynomial_parameter import Q, require

ASSETS = Path(__file__).resolve().parent.parent / 'assets/scalar_fibers'
PHASE = ASSETS.parent / 'phase_polynomial'
PRIME = 1000000007
PAID_KEYS = (
    'input_hex',
    'c1_hex',
    'c0_hex',
    'content_hex',
    'input_bits',
    'weighted_input_bits',
    'value',
    'height',
    'margin',
    'triangle_height',
    'output_content_bits',
    'output_content_v2',
)


def read(name):
    path = ASSETS / name
    data = (
        gzip.decompress(path.read_bytes())
        if name.endswith('.gz')
        else path.read_bytes()
    )
    return json.loads(data)


@cache
def actual(h, a, d):
    return P.build(h, a, d)


def stack(A, B):
    require(A.ncols() == B.ncols(), 'equal column domains')
    return nmod_mat(A.nrows() + B.nrows(), A.ncols(), A.entries() + B.entries(), PRIME)


def modmatrix(A):
    return nmod_mat(A.nrows(), A.ncols(), [int(x) % PRIME for x in A.entries()], PRIME)


def independent(pair):
    require(len(pair) == 2, 'two scalar outputs')
    p = [(int(r['c1_hex'], 16), int(r['c0_hex'], 16)) for r in pair]
    require(p[0][0] * p[1][1] != p[1][0] * p[0][1], 'nonzero scalar determinant')


def paid_equal(out, rec):
    require(out is not None, 'nonzero actual scalar output')
    for key in PAID_KEYS:
        if key in rec:
            require(
                out[key] == rec[key], f'complete original-source measurement: {key}'
            )


def u_tuple(row, h, a, d):
    cols, outs = U.columns(h, a)
    require(len(row) == len(cols) * (d + 1), 'complete u coefficient domain')
    pol = [fmpq_poly(row[j * (d + 1) : (j + 1) * (d + 1)]) for j in range(len(cols))]
    for e in range(5):
        require(
            not sum((p * c[e] for p, c in zip(pol, cols)), fmpq_poly([])),
            'u coefficientwise descent identity',
        )
    formal = [
        sum((p * o[e] for p, o in zip(pol, outs)), fmpq_poly([])) for e in range(2)
    ]
    return pol, formal


def precision_and_normalization():
    for h, floor in ((6, 814), (12, 2562), (18, 5111)):
        m, k = 18 * h // 5, 18 * h // 5 + h + 1
        vals = []
        for delta in range(-(h // 6), h // 6 + 2):
            S = 2 * h * m + h * h + h - delta * delta
            kap = k * (k - 1) // 2 - 2 * h * k + S
            D = expected(h, m, delta)[4]
            e = 20 * ((D + 19) // 20) - D
            leading = 26 * kap + 275 * k + 20 * (h + delta) - 200
            raw = 26 * (k * (k - 1) // 2 - 2 * h * k) + 275 * (k - 2 * h) - 200
            require(
                leading + e == raw + 20 * ((D + 19) // 20),
                'safe precision normalization',
            )
            vals.append(leading + e)
        require((min(vals) - 16 + 19) // 20 == floor, 'complete scalar precision floor')
    for a in (3, 5):
        for delta in range(-1, 3):
            us = U.source(6, a, delta)
            xs = P.polys(6, 21, delta, a)
            x0 = fmpq(2) ** 13 / a**10
            require(
                all(p(1) == q(x0) for up, xp in zip(us, xs) for p, q in zip(up, xp)),
                'u evaluation equals held normalized source',
            )
        # The sign-reflected bank uses the same A and the negative of C.
        for bits in (256, 2048):
            require(
                (Q.bank(a, 1, 10, bits) + Q.bank(a, -1, 10, bits)) % (1 << bits) == 0,
                'offset sign reflection',
            )
    for a, eta, depth, gap in ((3, -1, 2, 1), (5, 1, 2, 3)):
        require((2**depth - eta) % (a - 2) == 0, 'cyclic bank integer chart')
        require(
            2 ** (gap + depth) == a**depth + eta * (2**gap - 1), 'cyclic reset root'
        )


def finite_ranks():
    for a in (3, 5):
        cs, outs = U.columns(6, a)
        low, _ = U.blocks(cs, 13, PRIME)
        require(low.rank() == low.ncols() == 1120, 'degree13 rational kernel zero')
        M, degrees = U.blocks(cs, 14, PRIME)
        # Rational row-support upper bound, not just a modular rank observation.
        nonzero_rows = sum(
            len(
                {
                    k + s
                    for col in cs
                    for k, c in enumerate(col[e])
                    if c
                    for s in range(15)
                }
            )
            for e in range(5)
        )
        require(nonzero_rows == M.rank() == 1135, 'exact degree14 rational rank')
        require(degrees == [216] * 5 and M.ncols() == 1200, 'actual coefficient domain')
        E = nmod_mat(
            [
                [U.modq(o[e](1), PRIME) for o in outs for _ in range(15)]
                for e in range(2)
            ],
            PRIME,
        )
        O, _ = U.blocks(outs, 14, PRIME)
        require(stack(M, E).rank() == 1137, 'rank two evaluated scalar image')
        require(stack(M, O).rank() == 1200, 'no formal scalar-null kernel at degree14')
    M, _ = U.blocks(U.columns(6, 3)[0], 20, PRIME)
    require(M.rank() == M.nrows() == 1185, 'degree20 coefficient map onto')


def formal_image_divisor():
    cs, outs = U.columns(6, 3)
    cols = [c + o for c, o in zip(cs, outs)]
    A = [
        [nmod_poly([U.modq(c, PRIME) for c in col[i]], PRIME) for col in cols]
        for i in range(7)
    ]
    degrees = [max(x.degree() for x in row) for row in A]
    require(degrees == [216] * 6 + [273], 'seven-row degree profile')
    leading = nmod_mat(
        [[int(x[degrees[i]]) for x in row] for i, row in enumerate(A)], PRIME
    )
    require(leading.rank() == 7, 'good-reduction leading coefficient minor')
    product = nmod_poly([1], PRIME)
    for k in range(7):
        for _ in range(10000):
            choices = [
                (A[i][j].degree(), i, j)
                for i in range(k, 7)
                for j in range(k, 80)
                if A[i][j]
            ]
            require(choices, 'full polynomial row rank')
            _, r, c = min(choices)
            A[r], A[k] = A[k], A[r]
            for row in A:
                row[c], row[k] = row[k], row[c]
            changed = False
            for j in range(k + 1, 80):
                if not A[k][j]:
                    continue
                q, rem = divmod(A[k][j], A[k][k])
                for i in range(k, 7):
                    A[i][j] -= q * A[i][k]
                if rem:
                    changed = True
                    break
            if changed:
                continue
            for i in range(k + 1, 7):
                if not A[i][k]:
                    continue
                q, rem = divmod(A[i][k], A[k][k])
                for j in range(k, 80):
                    A[i][j] -= q * A[k][j]
                if rem:
                    changed = True
                    break
            if not changed:
                break
        else:
            raise ValueError('polynomial diagonalization did not terminate')
        require(
            all(not A[k][j] for j in range(k + 1, 80))
            and all(not A[i][k] for i in range(k + 1, 7)),
            'exact diagonal elimination',
        )
        product *= A[k][k] * pow(int(A[k][k][A[k][k].degree()]), -1, PRIME)
    require(product == nmod_poly([0] * 332 + [1], PRIME), 'maximal-minor divisor u^332')


def contact_and_normality():
    cs, outs = U.columns(6, 3)
    M, _ = U.blocks(cs, 14, PRIME)
    K, dim = M.nullspace()
    K = nmod_mat(
        K.nrows(), dim, [K[i, j] for i in range(K.nrows()) for j in range(dim)], PRIME
    )
    rho = U.rho_coeffs(3, 600)
    rr = [U.modq(x, PRIME) for x in rho]
    T = nmod_mat(432, M.ncols(), PRIME)
    for j, (aa, cc) in enumerate(outs):
        rem = [
            -sum(U.modq(c, PRIME) * rr[k - i] for i, c in enumerate(aa) if c and i <= k)
            % PRIME
            for k in range(432)
        ]
        for k, c in enumerate(cc):
            if k < 432:
                rem[k] = (rem[k] + U.modq(c, PRIME)) % PRIME
        for s in range(15):
            for k in range(432 - s):
                T[k + s, 15 * j + s] = rem[k]
    require((T * K).rank() == dim == 65, 'contact432 annihilates the degree14 kernel')
    for pa, pc in ((231, 288), (231, 289), (232, 288), (236, 296)):
        A = nmod_mat(
            [[rr[k - j] for j in range(1, pa + 1)] for k in range(pc + 1, pc + pa + 1)],
            PRIME,
        )
        require(A.det(), 'nonzero normality determinant')
        rhs = nmod_mat([[-rr[k] % PRIME] for k in range(pc + 1, pc + pa + 1)], PRIME)
        sol = A.solve(rhs)
        coef = [1] + [int(sol[j, 0]) for j in range(pa)]
        conv = lambda k: sum(coef[j] * rr[k - j] for j in range(min(pa, k) + 1)) % PRIME
        require(
            coef[-1] and conv(pc) and conv(pa + pc + 1),
            'normal endpoint and first error',
        )


def zero_output_counterexample():
    rec = read('zero_counterexample.json')
    row = [int(x, 16) for x in rec['polynomial_hex']]
    pol, formal = u_tuple(row, 6, 3, 14)
    require(
        math.gcd(*row) == 1 and max(abs(x).bit_length() for x in row) == 1103,
        'primitive explicit counterexample',
    )
    require(any(p(1) for p in pol), 'nonzero evaluated input')
    require(
        any(formal) and all(not p(1) for p in formal),
        'nonzero formal output, zero scalar evaluation',
    )


def u_pairs(checker):
    cases = read('selected_witnesses.json')
    require(
        [c['name'] for c in cases]
        == ['full_kernel', 'contact_5', 'contact_20', 'evaluated_norm'],
        'complete retained u pair set',
    )
    expected_margins = [(-232, -228), (-234, -229), (-303, -308), (-230, -234)]
    for case, margins in zip(cases, expected_margins):
        paid = []
        for hexrow, rec in zip(case['rows'], case['outputs']):
            row = [int(x, 16) for x in hexrow]
            pol, formal = u_tuple(row, 6, 3, 14)
            if case['name'].startswith('contact_'):
                order = 332 + int(case['name'].split('_')[1])
                remainder = formal[1] - formal[0] * fmpq_poly(U.rho_coeffs(3, order))
                require(
                    all(not remainder[k] for k in range(order)),
                    'extra formal scalar contact',
                )
            out = P.measure(actual(6, 3, 0), [int(p(1)) for p in pol])
            paid_equal(out, rec)
            require(
                max(abs(x).bit_length() for x in row) == rec['u_coefficient_bits'],
                'u coefficient height',
            )
            require(
                sum(abs(x) * 2 ** (j % 15) for j, x in enumerate(row)).bit_length()
                == rec['weighted_u_bits'],
                'weighted u coefficient height',
            )
            paid.append(out)
        independent(paid)
        require(
            tuple(p['margin'] for p in paid) == margins, 'finite fully paid margins'
        )
        checker.check(
            f'u14 {case["name"]}: two exact polynomial and scalar witnesses', True
        )


def scalar_pade():
    rec = read('pade_a3_p230_q287.json.gz')
    require((rec['a'], rec['p'], rec['q']) == (3, 230, 287), 'exact Padé domain')
    A, C = ([fmpq(x) for x in rec[k]] for k in ('A', 'C'))
    require(len(A) == 231 and len(C) == 288 and A[-1] and C[-1], 'Padé degrees')
    rho = U.rho_coeffs(3, 518)
    for k in range(519):
        error = sum((A[j] * rho[k - j] for j in range(min(k, 230) + 1)), fmpq(0))
        if k < 288:
            error -= C[k]
        require(
            bool(error) == (k == 518), 'exact contact518 and first nonzero remainder'
        )
    require(fmpq_poly(A).gcd(fmpq_poly(C)).degree() == 0, 'primitive polynomial pair')
    primitive = U.primitive_coeff_row([sum(A, fmpq(0)), sum(C, fmpq(0))])
    require(
        primitive == [int(rec[k], 16) for k in ('c1', 'c0')],
        'fully primitive Padé evaluation',
    )
    H = sum(abs(x) for x in primitive).bit_length()
    residue = (primitive[0] * Q.bank(3, 1, 10, H + 512) - primitive[1]) % (
        1 << (H + 512)
    )
    require(
        residue and Q.vp_int(residue, 2) == 1114 and H == 16214,
        'paid Padé value and height',
    )
    require(
        sum(abs(x) for x in U.primitive_coeff_row(A + C)).bit_length() == 16215,
        'primitive Padé polynomial coefficient height',
    )


def x_pairs(checker):
    cases = read('evaluation_witnesses.json')['collections']
    require(
        [c['name'] for c in cases]
        == ['x6_fiber', 'x12_fixed_minimum', 'x12_fixed_short', 'x12_scalar_fiber'],
        'complete retained x pair set',
    )
    coefficients = [(104, 104), (1043, 1042), (998, 998), (555, 554)]
    for case, bits in zip(cases, coefficients):
        data = actual(case['h'], 3, case['d'])
        out = []
        for rec, bound in zip(case['pair'], bits):
            row = [int(x, 16) for x in rec['polynomial_hex']]
            P.check_formal(data, row)
            measured = P.measure(data, row)
            paid_equal(measured, rec)
            require(
                measured['coefficient_bits'] == bound,
                'paid polynomial coefficient height',
            )
            if 'weighted_coefficient_bits' in rec:
                require(
                    sum(
                        abs(x) * 2 ** (j % (case['d'] + 1)) for j, x in enumerate(row)
                    ).bit_length()
                    == rec['weighted_coefficient_bits'],
                    'weighted polynomial coefficient height',
                )
            out.append(measured)
        independent(out)
        if case['name'] == 'x12_scalar_fiber':
            require(
                [
                    (
                        p['value'],
                        p['height'],
                        p['weighted_input_bits'],
                        p['output_content_bits'],
                        p['triangle_height'],
                    )
                    for p in out
                ]
                == [(2564, 2558, 723, 581, 2571), (2561, 2555, 722, 586, 2565)],
                'full scalar repair prices',
            )
        checker.check(
            f'{case["name"]}: formal equations, full original price and scalar independence',
            True,
        )
    return {c['name']: c['pair'] for c in cases}


def u_section():
    recs = read('lift_section.json.gz')['outputs']
    require(len(recs) == 2, 'two degree21 sections')
    paid = []
    for rec, bits in zip(recs, (12213, 12212)):
        row = [int(x, 16) for x in rec['coefficients']]
        pol, _ = u_tuple(row, 6, 3, 21)
        ev = [int(p(1)) for p in pol]
        target = [int(x, 16) for x in rec['target']]
        multiple = fmpq(rec['evaluation_multiple'])
        require(
            len(target) == 80 and math.gcd(*target) == math.gcd(*row) == 1,
            'primitive section domains',
        )
        require(
            all(fmpq(x) == multiple * y for x, y in zip(ev, target)),
            'same evaluated input',
        )
        require(
            multiple.q == 1 and int(multiple.p).bit_length() == 12169,
            'paid section denominator',
        )
        require(
            max(abs(x).bit_length() for x in row) == bits, 'degree21 coefficient height'
        )
        measured = P.measure(actual(6, 3, 0), ev)
        paid_equal(measured, rec['paid'])
        paid.append(measured)
    independent(paid)
    require(
        tuple(p['margin'] for p in paid) == (-15, -17),
        'unchanged held degree21 scalar pair',
    )


def gram_schmidt(B):
    G = B * B.transpose()
    n = B.nrows()
    mu = [[fmpq(0) for _ in range(n)] for _ in range(n)]
    norms = []
    for i in range(n):
        for j in range(i):
            mu[i][j] = (
                fmpq(G[i, j])
                - sum((mu[i][k] * mu[j][k] * norms[k] for k in range(j)), fmpq(0))
            ) / norms[j]
        norms.append(
            fmpq(G[i, i]) - sum((mu[i][k] ** 2 * norms[k] for k in range(i)), fmpq(0))
        )
        require(norms[-1] > 0, 'positive exact Gram--Schmidt length')
    return mu, norms


def target_line(target, pairs):
    rec = read(f'target_lattice_{target}.json.gz')
    Y = fmpz_mat([[int(x, 16) for x in row] for row in rec['rows']])
    require((Y.nrows(), Y.ncols()) == (21, 601), 'complete target lattice domain')
    data = actual(12, 3, 4)
    held = json.loads((PHASE / 'paid_pair_h12_a3.json').read_text())['pair'][target]
    iv = [int(x, 16) for x in held['input_hex']]
    coords = []
    for j, F in enumerate(data['factors']):
        old = sum((Q.monomial(e) * iv[20 * j + e] for e in range(20)), Q.ZERO)
        coords.extend(Q.coords(Q.mul(old, Q.inv(F))))
    v = U.primitive_coeff_row(coords)
    minimum_rec = pairs['x12_fixed_minimum'][target]
    require(
        v == [int(x, 16) for x in minimum_rec['target_hex']] and math.gcd(*v) == 1,
        'same held primitive original input line',
    )
    b, c = int(data['x'].p), int(data['x'].q)
    mult = [b**s * c ** (4 - s) for s in range(5)]
    M = data['mat'].transpose()
    eqs = [[int(M[i, j]) for j in range(600)] + [0] for i in range(M.nrows())]
    for j in range(120):
        row = [0] * 601
        row[5 * j : 5 * j + 5] = mult
        row[-1] = -v[j]
        eqs.append(row)
    system = fmpz_mat(eqs)
    require(modmatrix(system).rank() == 580, 'rank580 defining minor')
    require(
        not any(system * Y.transpose()),
        'every retained lattice row satisfies every equation',
    )
    S = Y.snf()
    require(
        all(S[i, i] == 1 for i in range(21)),
        'primitive rank21 lattice: full integer kernel',
    )
    weights = [1 << (j % 5) for j in range(600)]
    B = fmpz_mat([[Y[i, j] * weights[j] for j in range(600)] for i in range(21)])
    _, norms = gram_schmidt(B)
    require(
        min(norms) / sum(w * w for w in weights) >= fmpq(2) ** 1986,
        'all nonzero degree4 lifts on this input line have H >= 2^993',
    )
    ks = fmpz_mat([[Y[i, 600]] for i in range(21)])
    HH, transform = ks.hnf(transform=True)
    minimum = int(HH[0, 0])
    require(
        minimum == math.gcd(*(int(ks[i, 0]) for i in range(21))) > 0,
        'minimum positive evaluation multiple',
    )
    require(
        hex(minimum) == minimum_rec['minimum_evaluation_multiple_hex'],
        'intrinsic evaluation obstruction',
    )
    out = [int(x, 16) for x in minimum_rec['polynomial_hex']]
    require(
        all(
            sum(out[5 * j + s] * mult[s] for s in range(5)) == minimum * v[j]
            for j in range(120)
        ),
        'retained lift attains minimum positive multiple',
    )
    short = [int(x, 16) for x in pairs['x12_fixed_short'][target]['polynomial_hex']]
    ev = [sum(short[5 * j + s] * mult[s] for s in range(5)) for j in range(120)]
    p = next(j for j, x in enumerate(v) if x)
    require(
        ev[p] and all(ev[j] * v[p] == ev[p] * v[j] for j in range(120)),
        '998-bit nonzero lift on target line',
    )
    YY = transform * Y
    require(
        all(not YY[i, 600] for i in range(1, 21)), 'complete integral evaluation fiber'
    )
    before = fmpz_mat(
        [[YY[i, j] * weights[j] for j in range(600)] for i in range(1, 21)]
    )
    F, change = before.lll(delta=0.99, transform=True)
    require(
        abs(change.det()) == 1 and F == change * before,
        'same integral fiber basis after reduction',
    )
    mu, lengths = gram_schmidt(F)
    wy = [out[j] * weights[j] for j in range(600)]
    dots = []
    for i in range(20):
        dots.append(
            sum((fmpq(wy[j] * int(F[i, j])) for j in range(600)), fmpq(0))
            - sum((mu[i][k] * dots[k] for k in range(i)), fmpq(0))
        )
    perp = sum((fmpq(x * x) for x in wy), fmpq(0)) - sum(
        (dots[i] ** 2 / lengths[i] for i in range(20)), fmpq(0)
    )
    require(
        0 < perp <= fmpq(2) ** (2 * (113 if target == 0 else 115)),
        'small real orthogonal lift',
    )
    require(
        sum(lengths, fmpq(0)) / 4 <= fmpq(2) ** 2094,
        'certified integral fiber covering bound',
    )
    old = [int(x, 16) for x in minimum_rec['input_hex']]
    new = [int(x, 16) for x in pairs['x12_scalar_fiber'][target]['input_hex']]
    pivot = next(i for i, x in enumerate(old) if x)
    require(
        any(old[pivot] * new[j] != new[pivot] * old[j] for j in range(120)),
        'scalar-preserving repair leaves fixed input line',
    )
    for name in ('x12_fixed_minimum', 'x12_fixed_short', 'x12_scalar_fiber'):
        got = pairs[name][target]
        gp = tuple(int(got[k], 16) for k in ('c1_hex', 'c0_hex'))
        hp = tuple(int(held[k], 16) for k in ('c1_hex', 'c0_hex'))
        require(
            gp == hp or gp == tuple(-x for x in hp),
            'same fully primitive held scalar output up to sign',
        )


def scalar_line_ranks():
    data = actual(12, 3, 4)
    M = modmatrix(data['mat'].transpose())
    require(M.rank() == M.nrows() == 465, 'degree4 five-row coefficient map rank')
    E = [
        [U.modq(o[e] * data['x'] ** s, PRIME) for o in data['outs'] for s in range(5)]
        for e in range(2)
    ]
    held = json.loads((PHASE / 'paid_pair_h12_a3.json').read_text())['pair']
    selections = read('scalar_columns.json')
    require(len(selections) == 2, 'two selected scalar fibers')
    for record, selected in zip(held, selections):
        p1, p0 = int(record['c1_hex'], 16), int(record['c0_hex'], 16)
        line = [(p0 * a - p1 * b) % PRIME for a, b in zip(*E)]
        L = stack(M, nmod_mat([line], PRIME))
        require(
            L.rank() == 466 and stack(L, nmod_mat([E[0]], PRIME)).rank() == 467,
            'scalar-line and scalar-null ranks',
        )
        js = selected['columns']
        require(
            len(js) == len(set(js)) == 506 and all(0 <= j < 600 for j in js),
            'selected coefficient domain',
        )
        LS = nmod_mat([[L[i, j] for j in js] for i in range(L.nrows())], PRIME)
        ES = nmod_mat([[E[0][j] for j in js]], PRIME)
        require(
            LS.rank() == 466 and stack(LS, ES).rank() == 467,
            'selected rank40 kernel with one scalar direction',
        )


def run(checker, quick=False):
    if quick:
        print(
            'REDUCED SCALAR-FIBER COVERAGE: omit only normality/contact matrices and direct Padé witness; all input-line lower bounds and paid pairs remain.'
        )
    for title, fn in (
        (
            'exact source normalization, finite precision and controls',
            precision_and_normalization,
        ),
        ('h6 rational ranks and degree20 surjectivity', finite_ranks),
        ('h6 good-reduction minor and formal image divisor', formal_image_divisor),
        (
            'explicit nonzero-input zero-scalar counterexample',
            zero_output_counterexample,
        ),
    ):
        fn()
        checker.check(title, True)
    if not quick:
        contact_and_normality()
        checker.check(
            'finite normality does not supply attainable degree14 contact', True
        )
        scalar_pade()
        checker.check(
            'exact contact518 Padé form and its complete negative price', True
        )
    u_pairs(checker)
    pairs = x_pairs(checker)
    u_section()
    checker.check('degree21 rational section with its integer coefficient price', True)
    for target in range(2):
        target_line(target, pairs)
        checker.check(
            f'h12 target{target}: full integral kernel, H>=2^993, minimum multiple and scalar repair',
            True,
        )
    scalar_line_ranks()
    checker.check('h12 scalar-preserving selected coefficient spaces', True)
