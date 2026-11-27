"""Finite phase exclusion, full-source witnesses, and polynomial price checks.

Required inputs are exact integer witnesses in assets/phase_polynomial.
No LLL, floating acceptance test, external input, or file write is used.
"""

from __future__ import annotations

import contextlib
import io
import json
import math
from itertools import permutations
from pathlib import Path

from flint import fmpq, fmpz, fmpz_mat, nmod_mat

from util import polynomial_modular as MOD, polynomial_parameter as E
from util.asymmetric_transfer import scale
from util.asymmetric_windows import expected
from util.core import bank_series
from util.polynomial_parameter import Q, require
from util.scalar_cyclic import cycle
from util.scalar_vertical import examine
from util.slab_probe import real_bank

ASSETS = Path(__file__).resolve().parent.parent / 'assets/phase_polynomial'


def emit(**values):
    print(json.dumps(values), flush=True)


def exact_normalization():
    cases = []
    for a, h in ((3, 6), (3, 12), (3, 18), (5, 6)):
        m, D = (18 * h // 5, h // 6)
        Es = []
        for delta in range(-D, D + 2):
            _, _, _, beta, DD, exponent = expected(h, m, delta)
            S = 2 * h * m + h * h + h - delta * delta
            require(
                S + 21 * h + delta - beta == exponent,
                'exact obligation: S + 21 * h + delta - beta == exponent',
            )
            require(
                26 * S + 570 * h + 20 * delta == DD,
                'exact obligation: DD == 26 * S + 570 * h + 20 * delta',
            )
            rr = 20 * ((DD + 19) // 20) - DD
            F = Q.monomial(DD, a ** (S + 21 * h + delta))
            require(
                F / scale(h, m, delta, a) == Q.monomial(-rr, a**exponent),
                'exact obligation: F / scale(h, m, delta, a) == Q.monomial(-rr, a ** exponent)',
            )
            require(0 <= rr < 20, 'exact obligation: 0 <= rr < 20')
            Es.append(exponent)
        cases.append(
            dict(
                a=a,
                h=h,
                windows=len(Es),
                Emin=min(Es),
                Emax=max(Es),
                spread=max(Es) - min(Es),
            )
        )
    require(3**41 < 2**65, 'exact obligation: 3 ** 41 < 2 ** 65')
    allowance = fmpq(111761, 9000) - fmpq(4673, 600) * fmpq(65, 41)
    require(
        allowance == fmpq(13013, 184500) > 0,
        'exact obligation: allowance == fmpq(13013, 184500) > 0',
    )
    require(5**2 > 2**4, 'exact obligation: 5 ** 2 > 2 ** 4')
    require(
        fmpq(111761, 9000) - fmpq(4673, 600) * 2 < 0,
        'exact obligation: fmpq(111761, 9000) - fmpq(4673, 600) * 2 < 0',
    )
    for h in range(6, 100):
        n = 20 * (2 * (h // 6) + 2)
        L = (2 * h * (18 * h // 5) - h * h) // 10
        require(
            n * (h + 1) > 2 * 5 * (L + h + 1),
            'exact obligation: n * (h + 1) > 2 * 5 * (L + h + 1)',
        )
    emit(
        stage='exact_normalization',
        cases=cases,
        positive_allowance_lower=str(allowance),
        a5_allowance_negative=True,
    )


def precision(h):
    m, D = (18 * h // 5, h // 6)
    k = m + h + 1
    raw = 26 * (k * (k - 1) // 2 - 2 * h * k) + 275 * (k - 2 * h) - 200
    vals = [raw + 20 * ((expected(h, m, d)[4] + 19) // 20) for d in range(-D, D + 2)]
    return (min(vals) - 16 + 19) // 20


def replay(degree):
    data = E.build(6, 3, degree)
    path = ASSETS / f'polynomial_pair_h6_a3_d{degree}.json'
    saved = json.loads(path.read_text())
    sets = [('coefficient', saved['pair'])]
    if 'evaluated_pair' in saved:
        sets.append(('evaluated', saved['evaluated_pair']))
    for kind, pair in sets:
        for rec in pair:
            iv = [int(z, 16) for z in rec['input_hex']]
            checked = E.measure_inputs(data, iv)
            for k in (
                'c1_hex',
                'c0_hex',
                'value',
                'height',
                'margin',
                'weighted_input_bits',
                'triangle_height',
                'input_bits',
                'output_content_bits',
                'output_content_v2',
            ):
                require(checked[k] == rec[k], (degree, kind, k))
            if kind == 'coefficient':
                y = [int(z, 16) for z in rec['polynomial_hex']]
                require(
                    fmpz_mat([y]) * data['mat'] == fmpz_mat(1, data['mat'].ncols()),
                    "exact obligation: fmpz_mat([y]) * data['mat'] == fmpz_mat(1, data['mat'].ncols())",
                )
                check = E.measure(data, y)
                require(
                    check['coefficient_bits'] == rec['coefficient_bits'],
                    'coefficient height',
                )
                require(
                    check['raw_denominator_bits'] == rec['raw_denominator_bits'],
                    'full evaluation denominator',
                )
                require(
                    check['input_gcd_bits'] == rec['input_gcd_bits'],
                    'complete input content',
                )
                require(
                    check['input_hex'] == rec['input_hex'],
                    "exact obligation: check['input_hex'] == rec['input_hex']",
                )
            rho = bank_series(3, 1, 10, max(4096, rec['height'] + 512))
            require(
                Q.vp_int(
                    (int(rec['c1_hex'], 16) * rho - int(rec['c0_hex'], 16))
                    % (1 << 4096),
                    2,
                )
                == rec['value'],
                "exact obligation: Q.vp_int((int(rec['c1_hex'], 16) * rho - int(rec['c0_hex'], 16)) % (1 << 4096), 2) == rec['value']",
            )
            rhomin = bank_series(3, -1, 10, 4096)
            require(
                (rhomin + rho) % (1 << 4096) == 0,
                'exact obligation: (rhomin + rho) % (1 << 4096) == 0',
            )
            require(
                Q.vp_int(
                    (int(rec['c1_hex'], 16) * rhomin + int(rec['c0_hex'], 16))
                    % (1 << 4096),
                    2,
                )
                == rec['value'],
                "exact obligation: Q.vp_int((int(rec['c1_hex'], 16) * rhomin + int(rec['c0_hex'], 16)) % (1 << 4096), 2) == rec['value']",
            )
        require(
            int(pair[0]['c1_hex'], 16) * int(pair[1]['c0_hex'], 16)
            != int(pair[1]['c1_hex'], 16) * int(pair[0]['c0_hex'], 16),
            "exact obligation: int(pair[0]['c1_hex'], 16) * int(pair[1]['c0_hex'], 16) != int(pair[1]['c1_hex'], 16) * int(pair[0]['c0_hex'], 16)",
        )
        emit(
            stage='witness_replay',
            h=6,
            a=3,
            degree=degree,
            kind=kind,
            primitive_margins=[r['margin'] for r in pair],
            uniform_triangle_margins=[
                precision(6) - r['output_content_v2'] - r['triangle_height']
                for r in pair
            ],
            eta_reflection=True,
        )
    if degree == 2:
        rows = [
            [int(x, 16) for x in row]
            for row in json.loads((ASSETS / 'kernel_h6_a3_d2.json').read_text())
        ]
        Y = fmpz_mat(rows)
        require(
            Y * data['mat'] == fmpz_mat(len(rows), data['mat'].ncols()),
            "exact obligation: Y * data['mat'] == fmpz_mat(len(rows), data['mat'].ncols())",
        )
        evrows = []
        for row in rows:
            ans = E.measure(data, row)
            if ans:
                evrows.append([int(z, 16) for z in ans['input_hex']])
        rank = nmod_mat(evrows, 1000003).rank()
        require(rank == 75, 'exact obligation: rank == 75')
        emit(stage='evaluated_source_span', h=6, a=3, degree=2, rank=rank)
    return data


def point_zero(data):
    saved = json.loads((ASSETS / 'polynomial_pair_h6_a3_d1.json').read_text())
    y = [int(z, 16) for z in saved['pair'][0]['polynomial_hex']]
    lifted = []
    for j in range(80):
        b0, b1 = y[2 * j : 2 * j + 2]
        lifted.extend([-(2**13) * b0, 3**10 * b0 - 2**13 * b1, 3**10 * b1])
    require(any(lifted), 'exact obligation: any(lifted)')
    for j in range(80):
        require(
            sum((fmpq(lifted[3 * j + k]) * data['x'] ** k for k in range(3)), fmpq(0))
            == 0,
            'each actual input coordinate vanishes at the specialization',
        )
    require(
        fmpz_mat([lifted]) * data['mat'] == fmpz_mat(1, data['mat'].ncols()),
        "exact obligation: fmpz_mat([lifted]) * data['mat'] == fmpz_mat(1, data['mat'].ncols())",
    )
    require(
        E.measure(data, lifted) is None,
        'exact obligation: E.measure(data, lifted) is None',
    )
    require(
        sum(c * c for c in lifted) >= (3**10 - 2**13) ** 2 * sum(c * c for c in y),
        'exact obligation: sum((c * c for c in lifted)) >= (3 ** 10 - 2 ** 13) ** 2 * sum((c * c for c in y))',
    )
    emit(
        stage='point_zero_counterexample',
        h=6,
        a=3,
        degree=2,
        nonzero_polynomial=True,
        all_evaluated_input_coordinates_zero=True,
    )


def coefficient_bound():
    for a, h in ((3, 6), (3, 12), (5, 6)):
        m, D = (18 * h // 5, h // 6)
        clear = a ** (22 * h + 9)
        bound = (1 << (63 * h + 1) // 2 + 20) * clear
        largest = 0
        for delta in range(-D, D + 2):
            A, _ = E.polys(h, m, delta, a)
            for j in range(20):
                AA = E.tshift(A, j)
                pA = E.project(AA)
                for e, w in list(E.WEIGHTS.items())[1:]:
                    poly = clear * (E.project(E.tshift(AA, e)) - w * pA)
                    require(
                        all(c.q == 1 for c in poly),
                        'exact obligation: all((c.q == 1 for c in poly))',
                    )
                    largest = max(largest, max((abs(int(c)) for c in poly), default=0))
        require(largest <= bound, 'exact obligation: largest <= bound')
        emit(
            stage='global_coefficient_bound',
            a=a,
            h=h,
            entry_bits=largest.bit_length(),
            bound_bits=bound.bit_length(),
        )
    require(2**3 == 3**2 - 1, 'exact obligation: 2 ** 3 == 3 ** 2 - 1')
    require(
        2**5 == 5**2 + (2**3 - 1), 'exact obligation: 2 ** 5 == 5 ** 2 + (2 ** 3 - 1)'
    )
    require((2**2 - 1) % 3 == 0, 'exact obligation: (2 ** 2 - 1) % 3 == 0')


def replay_adjugates():
    for a in (3, 5):
        data = E.build(6, a, 0)
        saved = json.loads((ASSETS / f'adjugate_h6_a{a}.json').read_text())
        clear = a ** (22 * 6 + 9)
        pivots = saved['pivot_columns']
        require(
            len(pivots) == len(set(pivots)) == 5, 'five distinct adjugate pivot columns'
        )
        B = [[clear * data['constraints'][j][e] for j in pivots] for e in range(5)]
        det = E.fmpq_poly([])
        for perm in permutations(range(5)):
            sign = (-1) ** sum(
                perm[i] > perm[j] for i in range(5) for j in range(i + 1, 5)
            )
            term = E.fmpq_poly([sign])
            for i, j in enumerate(perm):
                term *= B[i][j]
            det += term
        require(
            det.degree() == saved['determinant_degree'] == 103 and det(data['x']) != 0,
            'exact selected pivot determinant degree and nonzero specialization',
        )
        for rec in saved['pair']:
            data['d'] = rec['degree']
            d = rec['degree']
            y = [int(z, 16) for z in rec['polynomial_hex']]
            require(
                d == 104 and any(y[j * (d + 1) + d] for j in range(data['n'])),
                'exact degree of the retained polynomial tuple',
            )
            k = rec['column']
            require(
                k not in pivots
                and E.fmpq_poly(y[k * (d + 1) : (k + 1) * (d + 1)]) == det,
                'outside adjugate coordinate is the exact determinant',
            )
            E.check_formal(data, [int(z, 16) for z in rec['polynomial_hex']])
            ans = E.measure(data, [int(z, 16) for z in rec['polynomial_hex']])
            for k in (
                'input_hex',
                'c1_hex',
                'c0_hex',
                'margin',
                'height',
                'value',
                'triangle_height',
                'coefficient_bits',
                'weighted_input_bits',
                'raw_denominator_bits',
                'input_gcd_bits',
                'output_content_bits',
                'output_content_v2',
            ):
                require(ans[k] == rec[k], 'exact obligation: ans[k] == rec[k]')
        f, g = saved['pair']
        require(
            int(f['c1_hex'], 16) * int(g['c0_hex'], 16)
            != int(g['c1_hex'], 16) * int(f['c0_hex'], 16),
            "exact obligation: int(f['c1_hex'], 16) * int(g['c0_hex'], 16) != int(g['c1_hex'], 16) * int(f['c0_hex'], 16)",
        )
        emit(
            stage='adjugate_replay',
            a=a,
            h=6,
            margins=[r['margin'] for r in saved['pair']],
        )


def convergents(x, bound):
    p0, p1, q0, q1 = (0, 1, 1, 0)
    num, den = (int(x.p), int(x.q))
    while den:
        z, rem = divmod(num, den)
        p, q = (z * p1 + p0, z * q1 + q0)
        if q > bound:
            break
        yield (p, q)
        p0, p1, q0, q1 = (p1, p, q1, q)
        num, den = (den, rem)


def reciprocal(h, a):
    """Explicit integral A-inverse multipliers, with their entire price."""
    m, D = (18 * h // 5, h // 6)
    ds = list(range(-D, D + 2))
    outputs = []
    fullmap = []
    K = precision(h)
    rho = Q.bank(a, 1, 10, K + 128)
    for delta in ds:
        A, C, _, _ = Q.forms(h, m, delta, a)
        sc = scale(h, m, delta, a)
        A, C = (A * sc, C * sc)
        for j in range(20):
            AA, CC = (Q.mul(Q.monomial(j), A), Q.mul(Q.monomial(j), C))
            fullmap.append(
                [
                    int(Q.project(Q.mul(AA, Q.monomial(e))) - w * Q.project(AA))
                    for e, w in zip((3, 8, 11, 15, 16), (1, 2, 2, 2, 2))
                ]
                + [int(Q.project(AA)), int(Q.project(CC))]
            )
        U = Q.inv(A)
        den = math.lcm(*(int(c.q) for c in Q.coords(U)))
        U *= den
        require(
            all(c.q == 1 for c in Q.coords(U)),
            'exact obligation: all((c.q == 1 for c in Q.coords(U)))',
        )
        require(
            Q.mul(U, A) == den * Q.ONE, 'exact obligation: Q.mul(U, A) == den * Q.ONE'
        )
        c1, c0 = (den, int(Q.project(Q.mul(U, C))))
        require(
            (c1 * rho - c0) % (1 << K) == 0,
            'exact obligation: (c1 * rho - c0) % (1 << K) == 0',
        )
        gg = math.gcd(c1, c0)
        c1, c0 = (c1 // gg, c0 // gg)
        v = Q.vp_int((c1 * rho - c0) % (1 << K + 128), 2)
        H = (abs(c1) + abs(c0)).bit_length()
        outputs.append((c1, c0))
        emit(
            stage='reciprocal',
            h=h,
            a=a,
            delta=delta,
            denominator_bits=den.bit_length(),
            input_height_bits=max(abs(int(c)) for c in Q.coords(U)).bit_length(),
            primitive_height_bits=H,
            primitive_value=v,
            margin=v - H,
        )
    F = fmpz_mat(fullmap)
    rank = F.rank()
    require(rank == 7, 'exact obligation: rank == 7')
    nz = sum(
        outputs[i][0] * outputs[j][1] != outputs[j][0] * outputs[i][1]
        for i in range(len(outputs))
        for j in range(i + 1, len(outputs))
    )
    require(nz, 'exact obligation: nz')
    emit(
        stage='reciprocal_pair',
        h=h,
        a=a,
        independent_pairs=nz,
        constraint_rank=5,
        augmented_rank=rank,
        raw_inputs=len(fullmap),
        zero_output_kernel_rank=len(fullmap) - rank,
    )


def check_phase(h):
    """Rebuild the complete HNF and certify absence in the finite rectangle."""
    saved = json.loads((ASSETS / f'phase_h{h}.json').read_text())
    with contextlib.redirect_stdout(io.StringIO()):
        H = examine(h, 3)
    g, b, s = (int(H[0, 0]), int(H[0, 1]), int(H[1, 1]))
    require(
        (g, b, s) == tuple(int(saved[k], 16) for k in ('g', 'b', 's')),
        'saved HNF equals the full actual source HNF',
    )
    K = precision(h)
    rho = Q.bank(3, 1, 10, K + 64)
    require(
        s % (1 << K) == 0 and (g * rho - b) % (1 << K) == 0,
        'actual bank precision and vertical divisibility',
    )
    require(3**200 < 2**317, 'rigorous logarithm upper bound')
    alpha = fmpq(317, 200)
    eps = (alpha - fmpq(13, 10)) * fmpq(8597, 900)
    jexp = (eps + 5 * alpha / 36 + fmpq(1, 5)) * h * h
    eexp = (fmpq(111761, 9000) - fmpq(32, 25) * alpha - fmpq(1, 5)) * h * h
    jb = (int(jexp.p) + int(jexp.q) - 1) // int(jexp.q)
    eb = int(eexp.p) // int(eexp.q)
    J, error = 1 << jb, fmpq(1, 1 << eb)
    center, radius = real_bank(3, 8 * h + 100)
    require(
        (center, radius)
        == (
            fmpq(int(saved['center_num'], 16), int(saved['center_den'], 16)),
            fmpq(int(saved['error_num'], 16), int(saved['error_den'], 16)),
        ),
        'saved real interval equals the independently reconstructed bound',
    )
    theta, rad = (b - g * center) / s, g * radius / s
    require(2 * J * (error + J * rad) < 1, 'Legendre covers every possible violator')
    candidates = list(convergents(theta, J))
    for u, j in candidates:
        require(
            abs(j * theta - u) - j * rad > error,
            'every possible convergent is excluded',
        )
    expected = {18: (5111, 1019, 3301, 602), 30: (13150, 2829, 9170, 1698)}[h]
    require((K, jb, eb, len(candidates)) == expected, 'finite rectangle domain')
    u, j = min(candidates, key=lambda pair: abs(pair[1] * theta - pair[0]))
    N, den = j * b - u * s, j * g
    content = math.gcd(N, den)
    require(
        (u, j, N // content, den // content)
        == tuple(int(saved[k], 16) for k in ('u', 'j', 'N', 'Q')),
        'saved nearest fraction is the recomputed nonviolator',
    )
    jet, root_expected = {18: (1, 15790), 30: (2, 1980997654)}[h]
    X, _, f = cycle(3, 1, jet)
    modulus = f**jet
    root = Q.project(X)
    require(math.gcd(int(root.q), modulus) == 1, 'cyclic root denominator is a unit')
    residue = int(root.p) * pow(int(root.q), -1, modulus) % modulus
    require(
        residue == root_expected
        and s % modulus == 0
        and (b - g * residue) % modulus == 0,
        'independent cyclic root joins the actual HNF phase',
    )
    emit(
        stage='phase_rectangle',
        h=h,
        K=K,
        Jbits=jb,
        Ebits=eb,
        convergents=len(candidates),
        excluded=True,
        cyclic_root=residue,
    )
    return N // content, den // content


def original_pair():
    saved = json.loads((ASSETS / 'paid_pair_h12_a3.json').read_text())
    require(
        (saved['h'], saved['a'], saved['K']) == (12, 3, precision(12)),
        'original-pair domain',
    )
    sources = []
    for delta in range(-2, 4):
        A, C, _, _ = Q.forms(12, 43, delta, 3)
        sc = scale(12, 43, delta, 3)
        sources.append((A * sc, C * sc))
    data = dict(h=12, a=3, source=sources)
    rho = Q.bank(3, 1, 10, 4096)
    require(rho == bank_series(3, 1, 10, 4096), 'independent bank calculations')
    pair = []
    for rec in saved['pair']:
        y = [int(v, 16) for v in rec['input_hex']]
        require(len(y) == 120, 'complete original input')
        measured = E.measure_inputs(data, y)
        require(
            measured['content_hex'] == rec['content_hex'], 'retained full output gcd'
        )
        for key in ('c1_hex', 'c0_hex', 'value', 'height', 'margin', 'triangle_height'):
            require(measured[key] == rec[key], ('paid original pair', key))
        require(measured['margin'] == 6, 'positive finite primitive margin')
        require(
            measured['weighted_input_bits'] == rec['input_weighted_bits']
            and measured['input_bits'] == rec['input_unweighted_bits'],
            'original input price',
        )
        c1, c0 = int(rec['c1_hex'], 16), int(rec['c0_hex'], 16)
        require(
            Q.vp_int((c1 * rho - c0) % (1 << 4096), 2) == rec['value'],
            'original primitive bank value',
        )
        pair.append((c1, c0))
    require(
        pair[0][0] * pair[1][1] != pair[1][0] * pair[0][1],
        'independent finite original pair',
    )


def count_and_controls():
    n, L = 80, 100
    model = [[0] * 5 for _ in range(n)]
    for i in range(3):
        model[i][i] = 1
    model[3][3], model[4][3] = 1 << L, -1
    model[5][4], model[6][4] = 1 << L, -1
    require(fmpz_mat(model).rank() == 5, 'countermodel constraint rank')
    augmented = [row + [int(i == 3), int(i == 5)] for i, row in enumerate(model)]
    require(fmpz_mat(augmented).rank() == 7, 'countermodel scalar rank two')
    for a in (3, 5):
        plus, minus = Q.forms(6, 21, 0, a, 1), Q.forms(6, 21, 0, a, -1)
        require(plus[0] == minus[0] and plus[1] == -minus[1], 'source sign covariance')
        require(
            (Q.bank(a, 1, 10, 1024) + Q.bank(a, -1, 10, 1024)) % (1 << 1024) == 0,
            'bank sign covariance',
        )
    require(2**3 == 3**2 - 1, '3x-1 bounded cycle reset')
    require(
        2**5 == 5**2 + (2**3 - 1) and 2**2 % 3 == 1,
        '5x+1 bounded cycle and correct chart',
    )
    lo, hi = fmpq(19, 12), fmpq(8, 5)
    require(3**12 > 2**19 and 3**5 < 2**8, 'rigidity logarithm enclosure')
    nu, kappa, tau = fmpq(111761, 9000), fmpq(32, 25), fmpq(8597, 900)
    AA = kappa * hi + (hi - fmpq(13, 10)) * tau + 5 * hi / 36 + fmpq(1, 5)
    require(
        nu - 2 * AA == fmpq(3143, 1800), 'strict rigidity surplus at upper endpoint'
    )
    excess = nu - fmpq(3, 20) - (fmpq(187, 25) - fmpq(2947, 1440)) * lo
    require(excess == fmpq(1583233, 432000) < fmpq(37, 10), 'shape allowance')


def determinant_failures(h, a):
    m, D = 18 * h // 5, h // 6
    sources = []
    for delta in range(-D, D + 2):
        A, C, _, _ = Q.forms(h, m, delta, a)
        sc = scale(h, m, delta, a)
        sources.append((A * sc, C * sc))
    for (A, C), (A1, C1) in zip(sources, sources[1:]):
        det = Q.mul(A, C1) - Q.mul(A1, C)
        require(det != Q.ZERO, 'nonzero adjacent field determinant')
        require(all(c.q == 1 for c in Q.coords(det)), 'integral adjacent determinant')
        values = [int(Q.project(Q.mul(Q.monomial(j), det))) for j in range(20)]
        nonzero = [v for v in values if v]
        require(
            nonzero
            and all(Q.vp_int(v, 2) - abs(v).bit_length() <= -1 for v in nonzero),
            'vertical outputs cannot have positive value-height margin',
        )
        require(
            -Q.mul(A1, A) + Q.mul(A, A1) == Q.ZERO, 'determinant construction kills A'
        )


def modular_ranks(quick):
    p = 1000003
    require(fmpz(p).is_prime(), 'rank certificate modulus is prime')
    cases = [(3, 6, 1, 115, 160), (5, 6, 1, 115, 160)]
    if not quick:
        cases += [(3, 12, 3, 460, 480), (3, 18, 6, 1025, 1120)]
    for a, h, d, nr, nc in cases:
        records = MOD.scout(h, a, [d - 1, d], p)
        before, after = records
        require(before[3] == before[2], 'preceding degree has full column rank')
        require(after == (d, nr, nc, nr, nr + 2), 'full row and augmented scalar ranks')
        emit(
            stage='polynomial_rank_certificate',
            a=a,
            h=h,
            degree=d,
            rows=nr,
            columns=nc,
            rank=nr,
            augmented_rank=nr + 2,
        )


def run(checker, quick=False):
    if quick:
        print(
            'REDUCED COVERAGE: omit h30 phase, h12/h18 modular ranks and h12 inverse/determinant probes; all retained input witnesses remain.'
        )
    exact_normalization()
    count_and_controls()
    checker.check(
        'normalization, price constants, count countermodel and controls', True
    )
    fractions = [check_phase(h) for h in ((18,) if quick else (18, 30))]
    if len(fractions) == 2:
        require(
            fractions[0][0] * fractions[1][1] != fractions[1][0] * fractions[0][1],
            'two nearest finite nonviolating fractions differ',
        )
    checker.check('full HNF, cyclic roots and finite empty phase rectangles', True)
    original_pair()
    checker.check(
        'h12 original-input pair, full price and independent bank values', True
    )
    replay(1)
    data = replay(2)
    point_zero(data)
    checker.check(
        'all polynomial pairs, rank75 evaluated span and point-zero counterexample',
        True,
    )
    coefficient_bound()
    modular_ranks(quick)
    checker.check(
        'integer coefficient bound and exact finite modular rank certificates', True
    )
    replay_adjugates()
    checker.check(
        'both adjugate pairs satisfy formal identities and full source prices', True
    )
    cases = [(6, 3), (6, 5)] + ([] if quick else [(12, 3)])
    for h, a in cases:
        determinant_failures(h, a)
        reciprocal(h, a)
    checker.check('adjacent determinants and fully paid individual inverses', True)
