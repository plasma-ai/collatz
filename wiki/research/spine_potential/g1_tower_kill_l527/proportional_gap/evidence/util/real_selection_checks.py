"""Exact finite checks for real first pairs and flat scalar outputs.

Inputs resolve relative to this module. No discovery, output writes, or
asymptotic inference is performed. All obligations remain active under -O.
"""

from __future__ import annotations

import gzip
import json
import subprocess
import sys
from math import gcd, lcm
from pathlib import Path

from flint import fmpq, fmpq_poly, fmpz_mat, nmod_mat

from . import scalar_common as Q, scalar_deformation as S, selection_pade
from .asymmetric_windows import expected
from .odd_descent import a_source
from .polynomial_parameter import WEIGHTS, project, tshift

ASSETS = Path(__file__).resolve().parents[1] / 'assets'
LOCAL = ASSETS / 'real_selection'
PRIME = 1000000007


def require(ok, why):
    if not ok:
        raise ValueError(why)


def load(name):
    return json.loads((LOCAL / name).read_text())


def polynomials(row, d, cs, outs):
    require(len(row) == len(cs) * (d + 1), 'complete input dimensions')
    us = [fmpq_poly(row[j * (d + 1) : (j + 1) * (d + 1)]) for j in range(len(cs))]
    for k in range(5):
        require(
            not sum((u * c[k] for u, c in zip(us, cs)), fmpq_poly([])),
            'exact direct formal descent',
        )
    pair = [sum((u * o[k] for u, o in zip(us, outs)), fmpq_poly([])) for k in range(2)]
    return us, pair


def analytic(checker):
    cs, outs = S.columns(6, 3)
    zero = json.loads((ASSETS / 'scalar_fibers/zero_counterexample.json').read_text())
    selected = json.loads(
        (ASSETS / 'scalar_fibers/selected_witnesses.json').read_text()
    )
    cases = {'zero_counterexample': [int(x, 16) for x in zero['polynomial_hex']]}
    for group in selected:
        if (group['h'], group['a']) == (6, 3):
            cases[group['name'] + '_0'] = [int(x, 16) for x in group['rows'][0]]
    require((3 * fmpq(821, 1000)) ** 10 > 2**13, 'rational upper bound for r')
    require((3**10 * fmpq(234, 1000)) ** 4 > 2**55, 'rational upper bound for z1')
    jets = json.loads((ASSETS / 'taylor_quotient/jets.json').read_text())
    for record in jets:
        h, a, d = record['h'], record['a'], record['d']
        require((h, a) == (6, 3), 'declared analytic finite domain')
        row = cases[record['name']]
        us, (fpoly, gpoly) = polynomials(row, d, cs, outs)
        ft, gt = [p(fmpq_poly([1, 1])) for p in (fpoly, gpoly)]
        j = next(k for k, c in enumerate(ft) if c)
        normal = 2 * a ** record['normalizer_exponent']
        f, g = ft[j] * normal, gt[j] * normal
        require(f.q == g.q == 1, 'first integer pair')
        require(
            [int(f), int(g)] == [int(x, 16) for x in record['jets'][0]['pair_hex']],
            'reconstructed complete first pair',
        )
        require(not any(gt[k] for k in range(j)), 'no earlier numerator jets')
        m, D = 18 * h // 5, h // 6
        k0 = m + h + 1
        kap = k0 * (k0 - 1) // 2 - h * (h + 1) - (D + 1) ** 2
        hh = sum(abs(v) for v in row)
        s = 1 + fmpq(1, h)
        q, z, beta = s * fmpq(821, 1000), fmpq(234, 1000), fmpq(3, 2)
        bound = (
            normal
            * 4
            * hh
            * s**d
            * h**j
            / a**10
            * (1 + beta**10)
            * (1 + beta * q) ** (2 * h)
            * q**kap
            * z**k0
            / (1 - z * q ** (k0 - 2 * h))
        )
        require(q < 1 and z < 1 and bound < abs(f), 'exact real remainder guard')
        require(f * g < 0, 'nonzero positive-integer value by opposite signs')
        radius_den = 12 if j else 6
        tail = sum(
            (
                abs(ft[k]) * fmpq(1, radius_den) ** (k - j)
                for k in range(j + 1, len(ft))
            ),
            fmpq(0),
        )
        require(tail < abs(ft[j]), 'exact source Rouche disc')
        principal = sum(
            (u * WEIGHTS.get(i % 20, 0) for i, u in enumerate(us)), fmpq_poly([])
        )
        require(
            principal(fmpq_poly([1, 1]))[j],
            'nonzero principal-part flag in this sample',
        )
        checker.check(
            record['name'] + ': actual first pair, real guard and Rouche disc', True
        )
    # A single source-node term refutes applying the theta heat operator to P.
    source, _ = S.source(6, 3, 0)
    first = min(k for p in source for k, c in enumerate(p) if k > 0 and c)
    require(
        first == 21 == 22 - 1 and first != (1**2 - 1) // 2,
        'source-node heat counterexample',
    )
    checker.check('source-node Euler term omitted by theta-only heat rule', True)


def radial_counterfamily(checker):
    p, q = 2**13, 3**10
    for n in (1, 2, 6, 21, 88, 200):
        carry, digits = 1, [0] * (n + 1)
        for i in range(n, 0, -1):
            b = carry * pow(pow(p, i, q), -1, q) % q
            if b > q // 2:
                b -= q
            digits[i] = b
            require((carry - b * p**i) % q == 0, 'centered digit division')
            carry = (carry - b * p**i) // q
        digits[0] = carry
        require(
            digits[0] and max(map(abs, digits)) <= q // 2, 'bounded nonzero constant'
        )
        require(
            sum(b * p**i * q ** (n - i) for i, b in enumerate(digits)) == 1,
            'exact tiny rational value',
        )
        require(
            all(Q.vp_int(b * p**i, 2) >= 13 * i for i, b in enumerate(digits) if b),
            'exact dyadic coefficient staircase',
        )
        if n == 1:
            require(digits == [-615, 4433], 'small explicit counterexample')
        checker.check(f'N={n}: bounded-digit radial value counterexample', True)


def grouped_transfer(checker):
    cs, outs = S.columns(12, 3)
    phases = [(-expected(12, 43, de)[4]) % 20 for de in range(-2, 4)]
    data = json.loads((ASSETS / 'taylor_quotient/even_polynomials.json').read_text())
    for record in data['rows']:
        vs = [int(x, 16) for x in record['best']['polynomial_hex']]
        us = [fmpq_poly([]) for _ in cs]
        for i, v in enumerate(vs):
            if v:
                field, s = divmod(i, 5)
                win, e = divmod(field, 20)
                carry, e1 = divmod(e + phases[win], 20)
                us[20 * win + e1] += fmpq_poly([v * 2**carry]).left_shift(10 * s)
        residuals = [
            sum((u * c[k] for u, c in zip(us, cs)), fmpq_poly([])) for k in range(5)
        ]
        require(
            all(p and p.degree() == 928 and p(1) == 0 for p in residuals),
            'actual grouped tuple has evaluated, but not formal, descent',
        )
        require(
            all(next(k for k, c in enumerate(p) if c) == 40 for p in residuals),
            'first failed direct coefficient',
        )
        checker.check(
            f'grouped penalty={record["penalty"]}: direct transfer false', True
        )


def theta_polynomial(a, order, s):
    coeff = [fmpq(0) for _ in range(order)]
    n = 0
    while n * (n - 1) // 2 < order:
        k = n * (n - 1) // 2
        carry, e = divmod(26 * k + (295 - 20 * s) * n, 20)
        require(e in WEIGHTS, 'separate theta support')
        coeff[k] += fmpq(WEIGHTS[e] * 2**carry, a ** (k + (11 - s) * n))
        n += 1
    return fmpq_poly(coeff)


def pade(checker, quick=False):
    for row in load('pade_cases.json'):
        if quick and row['h'] > 30:
            continue
        actual = selection_pade.run(*(row[k] for k in ('h', 'a', 'd', 'ell')))
        require(
            actual['admissible_F_dimension'] == row['admissible_F_dimension'],
            'Pade nullity',
        )
        require(
            actual['shifted_degrees'] == row['shifted_degrees'],
            'predictable shifted degrees',
        )
        checker.check(
            f'two theta h={row["h"]},a={row["a"]},d={row["d"]},ell={row["ell"]}', True
        )
    # Independent integer enumeration of the numerator majorant.
    for h in (6, 12, 18, 24, 30) if quick else (6, 12, 18, 24, 30, 60, 120):
        m, D = 18 * h // 5, h // 6
        z = D + 1
        bound = (m + z) * (m + z - 1) // 2 + (h - z) * (h - z + 1)
        maximum = -1
        for de in range(-D, D + 2):
            for ms in (m - de, m + de):
                for i0 in range(h + de + 1):
                    for i1 in range(h - de + 1):
                        i, j = i0 + i1, ms - i0 - i1
                        k2 = 2 * i * (m + h) - i0 * i0 - i1 * i1 - i * i
                        require(j >= 0 and k2 % 2 == 0, 'integer source degree')
                        deg = k2 // 2 + j * (j - 1) // 2
                        require(deg <= bound, 'separate numerator degree bound')
                        maximum = max(maximum, deg)
        require(maximum == bound, 'sharp combinatorial majorant')
        checker.check(f'h={h}: independently enumerated numerator bound', True)


def flat_witnesses(checker):
    data = load('flat_h6_g36.json')
    h, a, d = data['h'], data['a'], data['d']
    require((h, a, d, data['gap']) == (6, 3, 14, 36), 'fixed witness domain')
    cs, outs = S.columns(h, a)
    m, D = 18 * h // 5, h // 6
    emax = max(expected(h, m, de)[5] for de in range(-D, D + 2))
    require(emax == 508, 'complete original normalizer')
    normal, kap, J = 2 * a**emax, 332, 273
    phi = [theta_polynomial(a, kap, s) for s in range(2)]
    for idx, record in enumerate(data['records']):
        row = [int(c, 16) for c in record['input_hex']]
        _, (fpoly, gpoly) = polynomials(row, d, cs, outs)
        require(
            fpoly.degree() == 230 and fpoly[0].q == 1 and fpoly[0],
            'nonzero integer constant',
        )
        require(
            all(not fpoly[k] for k in range(1, 36)), 'flat initial coefficient block'
        )
        require(int(fpoly[0]) == int(record['constant_hex'], 16), 'constant value')
        tail = sum((abs(fpoly[k]) for k in range(36, len(fpoly))), fmpq(0))
        require(tail < abs(fpoly[0]), 'exact constant dominance at one')
        require(
            str(tail / abs(fpoly[0])) == record['exact_tail_over_constant'],
            'exact tail ratio',
        )
        hh = sum(abs(c) for c in row)
        require(
            hh.bit_length() == record['coefficient_l1_bits'],
            'complete input coefficient price',
        )
        f, g = normal * fpoly(1), normal * gpoly(1)
        require(f.q == g.q == 1 and f * g < 0, 'integer first pair with opposite signs')
        raw = [int(f), int(g)]
        require(raw == [int(x, 16) for x in record['raw_pair_hex']], 'raw pair')
        content = gcd(*raw)
        require(
            content == int(record['full_content_hex'], 16), 'complete scalar content'
        )
        pair = [x // content for x in raw]
        height = sum(abs(x) for x in pair).bit_length()
        bits = max(4096, height + 128)
        value = (pair[0] * Q.bank(a, 1, 10, bits) - pair[1]) % (1 << bits)
        require(value, 'certified nonzero dyadic residue')
        valuation = Q.vp_int(value, 2)
        require(
            (valuation, height, valuation - height)
            == (record['valuation'], record['height'], record['margin']),
            'complete primitive prices',
        )
        nums = [(fpoly * p).truncate(kap) for p in phi]
        require(
            [p.degree() for p in nums] == [275, 287], 'actual separate Pade identities'
        )
        require(all(p.degree() <= J + d for p in nums), 'both numerator degree bounds')
        checker.check(
            f'flat input {idx}: equations, real guard, content, bank price, two theta identities',
            True,
        )


def constant_images(checker):
    with gzip.open(LOCAL / 'full_kernel_h6_d14.json.gz', 'rt') as f:
        data = json.load(f)
    require((data['h'], data['a'], data['d']) == (6, 3, 14), 'full kernel domain')
    rows = [[int(c, 16) for c in row] for row in data['rows']]
    base = fmpz_mat(rows)
    require((base.nrows(), base.ncols()) == (65, 1200), 'basis dimensions')
    cs, outs = S.columns(6, 3)
    fs = [polynomials(row, 14, cs, outs)[1][0] for row in rows]
    # The column image is Z^65 iff the row lattice is primitive in Z^1200.
    generators = []
    primitive = False
    for begin in range(0, base.ncols(), 65):
        block = generators + [
            [int(base[i, j]) for i in range(65)]
            for j in range(begin, min(begin + 65, base.ncols()))
        ]
        hnf = fmpz_mat(block).hnf()
        generators = [
            [int(hnf[i, j]) for j in range(65)]
            for i in range(hnf.nrows())
            if any(hnf[i, j] for j in range(65))
        ]
        if len(generators) == 65 and all(
            generators[i][j] == int(i == j) for i in range(65) for j in range(65)
        ):
            primitive = True
            break
    require(primitive, 'full column image, hence primitive row lattice')
    mat, _ = S.blocks(cs, 14, PRIME)
    nonzero = sum(
        len({k + s for col in cs for k, c in enumerate(col[e]) if c for s in range(15)})
        for e in range(5)
    )
    require(
        nonzero == mat.rank() == 1135 and mat.ncols() == 1200,
        'upper and lower rational rank bounds agree',
    )
    del mat
    require(all(p[0].q == 1 for p in fs), 'integer constants')
    constants = [int(p[0]) for p in fs]
    checker.check('complete primitive rank-65 integral direct kernel', True)
    for record in load('constant_images.json'):
        cols = []
        for k in range(1, record['gap']):
            den = lcm(*(int(p[k].q) for p in fs))
            col = [int(p[k] * den) for p in fs]
            divisor = gcd(*col)
            if divisor:
                cols.append([x // divisor for x in col])
        if cols:
            mat = fmpz_mat(cols).transpose()
            hnf, transform = mat.hnf(transform=True)
            require(
                hnf == transform * mat and abs(transform.det()) == 1,
                'exact unimodular flat kernel',
            )
            ids = [
                i
                for i in range(hnf.nrows())
                if all(not hnf[i, j] for j in range(hnf.ncols()))
            ]
            values = [
                sum(int(transform[i, j]) * constants[j] for j in range(65)) for i in ids
            ]
        else:
            ids, values = list(range(65)), constants
        divisor = gcd(*values)
        require(len(ids) == record['dimension'], 'full integer flat-lattice rank')
        require(
            divisor == int(record['constant_image_gcd_hex'], 16),
            'exact constant image generator',
        )
        checker.check(f'gap={record["gap"]}: full-lattice constant image', True)


def flat_rank(checker):
    h, a, d, gap = 12, 3, 120, 144
    cols = []
    for de in range(-2, 4):
        aa = a_source(h, a, de)
        for e in range(20):
            shifted = tshift(aa, e)
            scalar = project(shifted)
            cols.append(
                [
                    project(tshift(shifted, k)) - w * scalar
                    for k, w in list(WEIGHTS.items())[1:]
                ]
                + [scalar]
            )
    length = 2 * h * (18 * h // 5) - h * h + d + 1
    offset = 5 * length
    mat = nmod_mat(offset + gap, len(cols) * (d + 1), PRIME)
    for j, col in enumerate(cols):
        for e, p in enumerate(col):
            for k, v in enumerate(p):
                if not v or (e == 5 and k >= gap):
                    continue
                vv = S.modq(v, PRIME)
                for s in range(d + 1):
                    if e == 5 and k + s >= gap:
                        break
                    row = e * length + k + s if e < 5 else offset + k + s
                    mat[row, j * (d + 1) + s] = vv
    require(
        (mat.nrows(), mat.ncols(), mat.rank()) == (5189, 14520, 5189),
        'full rational affine feasibility via good reduction',
    )
    checker.check(
        'h12,d120,gap144: rational affine flat feasibility, no integer height bound',
        True,
    )


def run(checker, quick=False, part='all'):
    if quick:
        print(
            'REDUCED REAL-SELECTION COVERAGE: omit h60/h120 Pade, h12 affine flat rank and h12 profiles.'
        )
    worker = Path(__file__).with_name('selection_worker.py')
    mode = 'quick' if quick else 'full'
    for selected in ('analytic', 'pade', 'flat'):
        if part in ('all', selected):
            subprocess.run(
                [sys.executable, '-u', '-O', str(worker), selected, mode], check=True
            )
            checker.check('completed exact isolated subdomain: ' + selected, True)
    if part in ('all', 'profiles'):
        cases = [(6, d) for d in (20, 40, 59, 60, 61, 69, 70)]
        if not quick:
            cases += [(12, d) for d in (119, 120, 180)]
        for h, d in cases:
            subprocess.run(
                [
                    sys.executable,
                    '-u',
                    '-O',
                    str(worker),
                    'profile_case',
                    mode,
                    str(h),
                    str(d),
                ],
                check=True,
            )
            checker.check(f'completed isolated profile h={h},d={d}', True)
        if not quick:
            subprocess.run(
                [sys.executable, '-u', '-O', str(worker), 'profile_image', mode],
                check=True,
            )
            checker.check('completed isolated six-lift image certificate', True)
