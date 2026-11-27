"""Exact evidence for odd classes, polynomial membership and finite repairs.

The uniform height supplier remains open. No discovery search or saved success
banner is used. Exact witnesses and maximal-minor certificates are replayed.
"""

from __future__ import annotations

import gzip
import json
import math
from functools import cache
from pathlib import Path

from flint import fmpq, fmpq_poly, fmpz_mat, fmpz_poly, nmod_mat

from util import polynomial_parameter as P, scalar_common as Q
from util.asymmetric_transfer import scale
from util.asymmetric_windows import expected
from util.odd_adjugate import adjugate_point
from util.odd_descent import parity_block, parity_system, reduce_rows, require
from util.scalar_fibers_checks import paid_equal

ASSETS = Path(__file__).resolve().parent.parent / 'assets/odd_descent'
PHASE = ASSETS.parent / 'phase_polynomial'
PRIME = 1000000007
req = require


def read(name):
    p = ASSETS / name
    return json.loads(
        gzip.decompress(p.read_bytes()) if name.endswith('.gz') else p.read_bytes()
    )


def v20(x):
    return min(
        (
            20 * (Q.vp_int(c.p, 2) - Q.vp_int(c.q, 2)) + i
            for i, c in enumerate(Q.coords(x))
            if c
        ),
        default=10**9,
    )


def expansion_checks():
    periods = []
    for h0, m0, d0 in [(12, 43, 3), (18, 64, 4)]:
        h = fmpz_poly([h0, 300])
        m = fmpz_poly([m0, 1080])
        d = fmpz_poly([d0, 50])
        k = m + h + 1
        DD = 52 * h * m + 26 * h * h + 596 * h + 20 * d - 26 * d * d
        e = (-int(DD[0])) % 20
        req(
            all(int(c) % 20 == 0 for c in (DD + e)),
            'all-order constant denominator residue',
        )
        raw = 13 * k * (k - 1) - 52 * h * k + 275 * (k - 2 * h) - 200
        V = raw + DD + e
        v = int(V[0]) % 20
        req(
            all(int(V[i]) % 20 == 0 for i in range(1, V.degree() + 1)),
            'all-order constant remainder residue',
        )
        w = (V - v) / 20 + 1
        periods.append(
            dict(
                h0=h0,
                e=e,
                v=v,
                denominator_coefficients=[int(x) for x in DD],
                remainder_coefficients=[int(x) for x in V],
                exact_value_coefficients=[int(x) for x in w],
            )
        )

    checks = []
    for h, a in [(12, 3), (18, 3), (12, 5), (18, 5)]:
        m = 18 * h // 5
        delta = h // 6 + 1
        k = m + h + 1
        A, C, _, _ = Q.forms(h, m, delta, a)
        sc = scale(h, m, delta, a)
        A *= sc
        C *= sc
        ex = expected(h, m, delta)
        e = 20 * ((ex[4] + 19) // 20) - ex[4]
        unit = Q.mul(A, Q.inv(Q.monomial(e))) / a ** ex[5]
        av = v20(unit - Q.ONE)
        req(av >= 20, 'A is monomial times an odd unit congruent1')
        q = Q.monomial(26, a)
        z0 = Q.monomial(295, a**11)
        z1 = Q.monomial(275, a**10)
        b = fmpq(a, 2) ** 10
        raw = 26 * (k * (k - 1) // 2 - 2 * h * k) + 275 * (k - 2 * h) - 200
        V = raw + 20 * ((ex[4] + 19) // 20)
        w = V // 20 + 1
        n = 0
        while 26 * n * (n - 1) // 2 + 275 * n - 200 <= V + 400:
            n += 1
        X = (
            Q.theta_part(q, z0, 0, n) - b * Q.theta_part(q, z1, 0, n) + b * Q.ONE
        ) / a**10
        R = Q.mul(A, X) - C
        base = Q.mul(
            Q.power(q, k * (k - 1) // 2 - 2 * h * k), Q.power(z1, k - 2 * h)
        ) * (-b * sc / a**10)
        req(v20(base) == V, 'exact leading monomial')
        remainder_unit = Q.mul(R, Q.inv(base))
        rv = v20(remainder_unit - (Q.ONE - Q.monomial(6)))
        req(rv >= 26, 'universal first source factor')
        parity = []
        for j in range(20):
            mu = Q.project(Q.mul(Q.monomial(j), R)) / fmpq(2) ** w
            req(int(mu.q) % 2 == 1, 'all coordinate valuations at least w')
            parity.append(int(mu.p) % 2)
        block = [j for j, v in enumerate(parity) if v]
        req(
            block == ([0, 1, 4, 7] if h == 12 else [0, 1, 2, 5, 8]),
            'exact leading parity block',
        )
        checks.append(
            dict(
                h=h,
                a=a,
                A_error_v20=av,
                R_error_v20=rv,
                V=V,
                w=w,
                block=block,
                theta_terms=n,
            )
        )
    out = dict(period_polynomials=periods, local_checks=checks)
    require(
        [p['exact_value_coefficients'] for p in periods]
        == [[2563, 108752, 1117610], [5112, 152380, 1117610]],
        'cofinal exact-value polynomials',
    )
    require([p['e'] for p in periods] == [6, 0], 'cofinal outer phases')
    return out


@cache
def sources(h, a):
    m, D = 18 * h // 5, h // 6
    src = []
    for delta in range(-D, D + 2):
        A, C, _, _ = Q.forms(h, m, delta, a)
        sc = scale(h, m, delta, a)
        src.append((A * sc, C * sc))
    return dict(h=h, a=a, source=src)


def original_cosets():
    for h, a, want in [(12, 3, -1), (18, 3, -70378), (18, 5, -105667)]:
        data = sources(h, a)
        den = expected(h, 18 * h // 5, h // 6 + 1)[4]
        e = (-den) % 20
        v = Q.mul(Q.inv(data['source'][-1][0]), Q.monomial(e))
        den = math.lcm(*(int(c.q) for c in Q.coords(v)))
        iv = [0] * (20 * (len(data['source']) - 1)) + [
            int(c * den) for c in Q.coords(v)
        ]
        gg = math.gcd(*iv)
        iv = [v // gg for v in iv]
        block, w = parity_block(h)
        require(
            den % 2 == gg % 2 == 1 and sum(iv[-20 + j] for j in block) % 2 == 1,
            'canonical odd representative',
        )
        out = P.measure_inputs(data, iv)
        require(
            out and out['value'] + out['output_content_v2'] == w,
            'canonical exact value',
        )
        require(out['margin'] == want, 'canonical full primitive cost')
        if h == 12:
            require(
                int(out['c1_hex'], 16) == 0 and abs(int(out['c0_hex'], 16)) == 1,
                'canonical constant output',
            )
        else:
            require(out['height'] == (75490 if a == 3 else 110779), 'canonical height')
    data = sources(12, 3)
    held = json.loads((PHASE / 'paid_pair_h12_a3.json').read_text())['pair'][1]
    iv = [int(x, 16) for x in held['input_hex']]
    block, w = parity_block(12)
    require(sum(iv[-20 + j] for j in block) % 2 == 1, 'held pair lies in odd class')
    out = P.measure_inputs(data, iv)
    paid_equal(out, held)
    require(
        (out['value'], out['height'], out['output_content_v2'], out['triangle_height'])
        == (2561, 2555, 2, 2561),
        'held pair complete cost',
    )


def binary_obstructions():
    cases = read('u_obstructions.json')
    require(
        [(r['a'], r['d']) for r in cases] == [(3, 39), (3, 40), (5, 39), (5, 40)],
        'complete binary case domain',
    )
    for rec in cases:
        z = parity_system(rec['h'], rec['a'], rec['d'])
        require(
            z['columns'] == rec['columns'] and len(z['rows']) == rec['nonzero_rows'],
            'full rational equation support',
        )
        require(
            z['rank'] == rec['rank_mod2'] and z['odd'] == rec['mod2_odd_feasible'],
            'binary rank and odd feasibility',
        )
        if rec['d'] == 39:
            require(
                z['columns'] == 4800 and len(z['rows']) == 4640 and not z['odd'],
                'actual large-kernel odd obstruction',
            )
            labels = {tuple(label): row for label, row in zip(z['labels'], z['rows'])}
            cert = rec['obstruction_rows']
            require(
                len(cert) == len({tuple(r) for r in cert}) == 119,
                '119 distinct rational equation rows',
            )
            total = 0
            for label in cert:
                total ^= labels[tuple(label)]
            require(total == z['ell'], 'exact retained XOR equals the odd character')
        else:
            require(z['odd'], 'necessary binary feasibility only at degree40')


@cache
def actual():
    return P.build(12, 3, 4)


def phases(h):
    return [
        (-expected(h, 18 * h // 5, z)[4]) % 20 for z in range(-(h // 6), h // 6 + 2)
    ]


def rephased_matrix(data):
    raw = data['mat'].transpose()
    d = data['d']
    es = phases(data['h'])
    perm = []
    scales = []
    for win, e in enumerate(es):
        for j in range(20):
            carry, jj = divmod(j + e, 20)
            for s in range(d + 1):
                perm.append((20 * win + jj) * (d + 1) + s)
                scales.append(2**carry)
    rows = []
    for i in range(raw.nrows()):
        row = [int(raw[i, j]) * c for j, c in zip(perm, scales)]
        g = math.gcd(*row)
        if g:
            rows.append([v // g for v in row])
    return fmpz_mat(rows)


@cache
def full_x_kernel():
    rec = read('x_kernel_h12.json.gz')
    require((rec['h'], rec['a'], rec['d']) == (12, 3, 4), 'full-kernel input domain')
    B = fmpz_mat([[int(v, 16) for v in row] for row in rec['basis_hex']])
    M = rephased_matrix(actual())
    require(
        (M.nrows(), M.ncols(), B.nrows(), B.ncols()) == (465, 600, 135, 600),
        'coefficient and kernel dimensions',
    )
    require(
        nmod_mat(
            M.nrows(), M.ncols(), [int(x) % PRIME for x in M.entries()], PRIME
        ).rank()
        == 465,
        'rank465 minor over a prime field',
    )
    require(not any(M * B.transpose()), 'all retained kernel equations exactly')
    g = 0
    minors = read('primitive_minors.json')
    require(len(minors) == 4, 'four complete maximal-minor certificates')
    for cols in minors:
        require(
            len(cols) == len(set(cols)) == 135 and all(0 <= j < 600 for j in cols),
            'maximal-minor columns',
        )
        det = int(fmpz_mat([[B[i, j] for j in cols] for i in range(135)]).det())
        g = math.gcd(g, det)
    require(g == 1, 'primitive row lattice by coprime maximal minors')
    block, _ = parity_block(12)
    odd = [i for i in range(135) if sum(int(B[i, (100 + j) * 5]) for j in block) % 2]
    require(len(odd) == 65, 'full-basis odd character census')
    protected = [
        k
        for k in range(600)
        if k % 5 == 0 or (k // 5) % 20 < 20 - rec['phases'][(k // 5) // 20]
    ]
    rows = [sum((int(B[i, k]) & 1) << i for i in range(135)) for k in protected]
    rank, _, _ = reduce_rows(rows, 0)
    require(
        rank == 101,
        'evaluation-integrality parity constraints give index2^34 relaxation',
    )
    return B


def saturation():
    B = full_x_kernel()
    r, n = B.nrows(), B.ncols()
    a, d = 3, 4
    factors = [2 ** (13 * (k % 5)) * a ** (10 * (d - k % 5)) for k in range(n)]
    B = fmpz_mat([[B[i, k] * factors[k] for k in range(n)] for i in range(r)])
    indices = []
    for prime, limit in ((2, 13 * d), (3, 10 * d)):
        total = 0
        for turn in range(limit + 1):
            R, rank = nmod_mat(
                n, r, [int(B[j, i]) % prime for i in range(n) for j in range(r)], prime
            ).rref()
            if rank == r:
                break
            require(turn < limit, 'finite saturation bound')
            piv = [next(j for j in range(r) if R[i, j]) for i in range(rank)]
            free = [j for j in range(r) if j not in piv]
            rows = [[int(B[p, j]) for j in range(n)] for p in piv]
            for f in free:
                coeff = [(-int(R[i, f])) % prime for i in range(rank)]
                row = [
                    int(B[f, j]) + sum(c * int(B[p, j]) for c, p in zip(coeff, piv))
                    for j in range(n)
                ]
                require(
                    all(v % prime == 0 for v in row),
                    'exact integral saturation division',
                )
                rows.append([v // prime for v in row])
            B = fmpz_mat(rows)
            total += len(free)
            if turn % 8 == 7:
                before = B
                B, T = B.lll(delta=0.75, transform=True)
                require(
                    T * before == B and abs(T.det()) == 1,
                    'unimodular saturation reduction',
                )
        indices.append((prime, turn, total))
    require(
        indices == [(2, 13, 297), (3, 10, 261)], 'complete unit-kernel saturation index'
    )
    factors = [2 ** (13 * (d - k % 5)) * a ** (10 * (k % 5)) for k in range(n)]
    old = fmpz_mat([[B[i, k] * factors[k] for k in range(n)] for i in range(r)])
    require(
        not any(rephased_matrix(actual()) * old.transpose()),
        'transport preserves every formal equation',
    )


def sign_check(data, out):
    prec = max(4096, out['height'] + 512)
    bank = Q.bank(data['a'], -1, 10, prec)
    value = (int(out['c1_hex'], 16) * bank + int(out['c0_hex'], 16)) % (1 << prec)
    require(value and Q.vp_int(value, 2) == out['value'], 'signed-offset original bank')


def selected_polynomials(checker):
    recs = read('selected_polynomials.json')
    require(
        [r['model'] for r in recs] == ['rephased_x', 'unit_y', 'evaluation_integral_x'],
        'three polynomial repairs',
    )
    data = actual()
    h, a = 12, 3
    n = 600
    es = phases(h)
    E = [expected(h, 18 * h // 5, z)[5] for z in range(-2, 4)]
    Emax = max(E)
    block, rawvalue = parity_block(h)
    for case, want in zip(
        recs,
        [
            (176, 343, 2560, 2746, -186),
            (231, 335, 2562, 2746, -184),
            (176, 343, 2560, 2751, -191),
        ],
    ):
        rec = case['witness']
        model = case['model']
        row = [
            int(v, 16)
            for v in rec['W_hex' if model == 'rephased_x' else 'polynomial_hex']
        ]
        require(len(row) == n, 'full polynomial witness domain')
        if model in ('rephased_x', 'unit_y'):
            U = [fmpq(0)] * n
            for k, v in enumerate(row):
                field, s = divmod(k, 5)
                win, j = divmod(field, 20)
                carry, jj = divmod(j + es[win], 20)
                U[(20 * win + jj) * 5 + s] = (
                    fmpq(v) * 2**carry / (data['x'] ** s if model == 'unit_y' else 1)
                )
            P.check_formal(data, U)
            if model == 'unit_y':
                iv = [
                    a ** (Emax - E[j // 20]) * sum(row[5 * j : 5 * j + 5])
                    for j in range(120)
                ]
            else:
                iv = [
                    sum(
                        row[5 * j + s]
                        * a ** (Emax - E[j // 20] + 10 * (4 - s))
                        * 2 ** (13 * s)
                        for s in range(5)
                    )
                    for j in range(120)
                ]
        else:
            P.check_formal(data, row)
            iv = [0] * 120
            for k, v in enumerate(row):
                field, s = divmod(k, 5)
                win, j = divmod(field, 20)
                carry, jj = divmod(j - es[win], 20)
                factor = v * a ** (Emax - E[win] + 10 * (4 - s))
                e2 = 13 * s + carry
                if e2 < 0:
                    require(factor % 2 == 0, 'integral original evaluation')
                    factor //= 2
                else:
                    factor *= 2**e2
                iv[20 * win + jj] += factor
        require(
            sum(iv[-20 + j] for j in block) % 2 == 1, 'odd original-source character'
        )
        out = P.measure_inputs(data, iv)
        paid_equal(out, rec)
        require(
            out['value'] + out['output_content_v2'] == rawvalue,
            'exact odd-class valuation',
        )
        bits = max(abs(v).bit_length() for v in row)
        require(
            (
                bits,
                out['weighted_input_bits'],
                out['value'],
                out['height'],
                out['margin'],
            )
            == want,
            'complete original cost of selected witness',
        )
        require(
            sum(abs(v) * 2 ** (k % 5) for k, v in enumerate(row)).bit_length()
            == rec['weighted_coefficient_bits'],
            'weighted coefficient norm',
        )
        sign_check(data, out)
        checker.check(
            f'{model}: all formal equations, odd class and complete cost', True
        )


def u_witness():
    from util import scalar_deformation as U

    rec = read('u_h6_witness.json')
    h, a = 6, 3
    n = 80
    cs, _ = U.columns(h, a)
    row = [int(v, 16) for v in rec['U_hex']]
    ws = [int(v, 16) for v in rec['W_hex']]
    pol = [fmpq_poly(row[j * 15 : j * 15 + 15]) for j in range(n)]
    require(
        all(
            not sum((p * c[e] for p, c in zip(pol, cs)), fmpq_poly([]))
            for e in range(5)
        ),
        'h6 u formal identities',
    )
    es = phases(h)
    converted = [0] * len(row)
    for k, v in enumerate(ws):
        field, s = divmod(k, 15)
        win, j = divmod(field, 20)
        carry, jj = divmod(j + es[win], 20)
        converted[(20 * win + jj) * 15 + s] = v * 2**carry
    require(converted == row, 'coefficientwise integral rephasing')
    E = [expected(h, 21, z)[5] for z in range(-1, 3)]
    Emax = max(E)
    iv = [a ** (Emax - E[j // 20]) * sum(ws[15 * j : 15 * j + 15]) for j in range(80)]
    out = P.measure_inputs(sources(h, a), iv)
    paid_equal(out, rec['paid'])
    block, raw = parity_block(h)
    require(
        sum(iv[-20 + j] for j in block) % 2 == 1 and raw == 815, 'finite h6 odd class'
    )
    require(
        (
            max(abs(v).bit_length() for v in ws),
            out['weighted_input_bits'],
            out['value'],
            out['height'],
        )
        == (251, 286, 812, 1041),
        'h6 full polynomial price',
    )


def controls_and_bounds():
    # The proven elementary upper bound on log2(3) supplies a rational margin.
    require(3**41 < 2**65, 'elementary strict logarithm bound')
    from fractions import Fraction

    gamma = Fraction(111761, 9000) - Fraction(4673, 600) * Fraction(65, 41)
    require(
        gamma == Fraction(13013, 184500), 'strict positive margin with all spread costs'
    )
    for h in (12, 18, 312, 318):
        N = h // 3 + 2
        R = 5 * (31 * h * h // 50 + h + 1)
        n = 20 * N * (h + 1)
        require(
            Fraction(n - 2 * R) >= Fraction(7, 15) * h * h + Fraction(110, 3) * h + 30,
            'homogeneous dimension inequality',
        )
    for a, eta, depth, gap in [(3, -1, 2, 1), (5, 1, 2, 3)]:
        require((2**depth - eta) % (a - 2) == 0, 'control integer chart')
        require(
            2 ** (gap + depth) == a**depth + eta * (2**gap - 1), 'cyclic reset root'
        )


def run(checker, quick=False):
    if quick:
        print(
            'UNCHANGED ODD-DESCENT COVERAGE: every retained proof certificate '
            'and finite control remains included.'
        )
    for title, fn in [
        ('cofinal phase polynomials and local source expansions', expansion_checks),
        ('canonical original cosets and held positive pair', original_cosets),
        (
            'actual degree39 parity obstruction and degree40 modular test',
            binary_obstructions,
        ),
        ('full degree4 integer kernel by equations and coprime minors', full_x_kernel),
        ('complete unit-coordinate integral saturation', saturation),
        ('finite h6 parity-preserving polynomial repair', u_witness),
        ('dimension, numerical allowance and cyclic controls', controls_and_bounds),
    ]:
        fn()
        checker.check(title, True)
    selected_polynomials(checker)
    for h, a, margin in [(12, 3, -8850), (18, 3, -18504), (12, 5, -14119)]:
        result = adjugate_point(h, a)
        require(
            result['raw']['margin'] == margin,
            'cofactor construction fully paid finite margin',
        )
        checker.check(
            f'h{h},a{a}: source stability, adjugate point and original signed bank',
            True,
        )
