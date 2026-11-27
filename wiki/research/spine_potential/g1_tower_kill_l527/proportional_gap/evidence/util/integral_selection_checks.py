"""Exact denominator, coordinate-chart and finite integral-kernel checks.

The full run reconstructs the degree-15 kernel without a cached large basis.
All inputs resolve inside the evidence tree; no output files are written.
The cofinal coefficient-height supplier is not checked or asserted.
"""

from __future__ import annotations

import gzip
import json
import random
from functools import lru_cache
from math import gcd, isqrt, lcm
from pathlib import Path

from flint import fmpq, fmpq_mat, fmpq_poly, fmpz, fmpz_mat, nmod_mat

from . import scalar_deformation as S
from .asymmetric_windows import expected
from .polynomial_parameter import tshift
from .real_selection_checks import polynomials
from .scalar_common import bank, vp_int

ASSETS = Path(__file__).resolve().parents[1] / 'assets'
LOCAL = ASSETS / 'integral_selection'
PRIME = 1000000007
DELTA = 2**17 * 224047
CHART = {0: 2, 4: 2, 5: 2, 9: 2, 12: 2, 17: 1}


def need(ok, message):
    if not ok:
        raise ValueError(message)


def load(name):
    return json.loads((LOCAL / name).read_text())


def row_lists(matrix):
    return [
        [int(matrix[i, j]) for j in range(matrix.ncols())]
        for i in range(matrix.nrows())
    ]


def modular(matrix, prime):
    return nmod_mat(
        matrix.nrows(),
        matrix.ncols(),
        [int(x) % prime for x in matrix.entries()],
        prime,
    )


def scalar_outputs(matrix, degree, coordinate=False):
    cs, outs = S.columns(6, 3)
    if coordinate:
        cs, outs = [], []
        for de in range(-1, 3):
            source, _ = S.source(6, 3, de)
            for e in range(20):
                aa = tshift(source, e)
                cs.append([aa[17] - aa[0] / 2] + [aa[j] - aa[0] for j in (12, 9, 5, 4)])
                outs.append([aa[0] / 2, fmpq_poly([])])
    return [polynomials(row, degree, cs, outs)[1][0] for row in row_lists(matrix)]


@lru_cache(maxsize=1)
def original_basis():
    with gzip.open(
        ASSETS / 'real_selection/full_kernel_h6_d14.json.gz', 'rt'
    ) as stream:
        data = json.load(stream)
    need((data['h'], data['a'], data['d']) == (6, 3, 14), 'original basis domain')
    base = fmpz_mat([[int(x, 16) for x in row] for row in data['rows']])
    need((base.nrows(), base.ncols()) == (65, 1200), 'original basis dimensions')
    scalar_outputs(base, 14)
    generators = []
    for begin in range(0, 1200, 65):
        block = generators + [
            [int(base[i, j]) for i in range(65)]
            for j in range(begin, min(begin + 65, 1200))
        ]
        hh = fmpz_mat(block).hnf()
        generators = [row for row in row_lists(hh) if any(row)]
        if generators == [[int(i == j) for j in range(65)] for i in range(65)]:
            break
    else:
        raise ValueError('original degree-14 column lattice is not certified primitive')
    cs, _ = S.columns(6, 3)
    mat, _ = S.blocks(cs, 14, PRIME)
    upper = coefficient_row_count(cs, 14)
    need(upper == mat.rank() == 1135, 'full rational degree-14 kernel')
    return base


def coefficient_row_count(cs, degree):
    return sum(
        len(
            {
                k + s
                for col in cs
                for k, c in enumerate(col[e])
                if c
                for s in range(degree + 1)
            }
        )
        for e in range(5)
    )


def saturate(base, prime):
    """Exact p-saturation, recording the enlargement exponent and stages."""
    count = 0
    for stage in range(1000):
        rr, rank = modular(base.transpose(), prime).rref()
        n, m = base.nrows(), base.ncols()
        if rank == n:
            return base, count, stage
        piv = [next(j for j in range(n) if rr[i, j]) for i in range(rank)]
        free = [j for j in range(n) if j not in piv]
        pp = fmpz_mat([[base[i, j] for j in range(m)] for i in piv])
        vv = fmpz_mat([[base[i, j] for j in range(m)] for i in free])
        cc = fmpz_mat([[int(rr[i, j]) for i in range(rank)] for j in free])
        vv -= cc * pp
        need(
            all(int(x) % prime == 0 for x in vv.entries()),
            'integral saturation division',
        )
        base = fmpz_mat(
            row_lists(pp)
            + [[int(vv[i, j]) // prime for j in range(m)] for i in range(len(free))]
        )
        count += len(free)
    raise ValueError('saturation stage bound exhausted')


def shifts(base, top):
    return fmpz_mat(
        [
            [
                int(base[i, j * 15 + k - s]) if s <= k < s + 15 else 0
                for j in range(80)
                for k in range(15 + top)
            ]
            for s in range(top + 1)
            for i in range(65)
        ]
    )


def constant_image(fs, gap):
    den = [lcm(*(int(f[k].q) for f in fs)) for k in range(gap)]
    need(den[0] == 1, 'unscaled integral constant functional')
    hh = fmpz_mat(
        [[int(f[k] * den[k]) for k in range(1, gap)] + [int(f[0])] for f in fs]
    ).hnf()
    axis = [
        i
        for i in range(hh.nrows())
        if hh[i, gap - 1] and all(not hh[i, j] for j in range(gap - 1))
    ]
    need(len(axis) <= 1, 'unique Hermite constant-axis generator')
    return abs(int(hh[axis[0], gap - 1])) if axis else 0


def combination_image(base, record):
    groups = record.get('groups') or [[(j, 1)] for j in record['columns']]
    return fmpz_mat(
        [
            [sum(sign * int(base[i, j]) for j, sign in group) for group in groups]
            for i in range(base.nrows())
        ]
    )


def check_minors(base, records):
    divisor = 0
    for rec in records:
        det = int(combination_image(base, rec).det())
        need(
            det == int(rec['determinant'], 16),
            'recomputed full determinant certificate',
        )
        divisor = gcd(divisor, det)
    need(divisor == 1, 'all-prime row primitivity from determinant gcd one')


def analytic(checker):
    for h in (6, 12, 18, 30, 60, 120):
        m, dd = 18 * h // 5, h // 6
        kap = (m + h + 1) * (m + h) // 2 - h * (h + 1) - (dd + 1) ** 2
        ee = max(expected(h, m, de)[5] for de in range(-dd, dd + 2))
        n = (1 + isqrt(1 + 8 * (kap - 1))) // 2
        k = n * (n - 1) // 2
        need(k < kap <= n * (n + 1) // 2, 'largest triangular index below contact')
        for a in (3, 5):
            q = S.rho_coeffs(a, k)[k]
            power, e = divmod(26 * k + 295 * n, 20)
            weight = {0: 1, 3: 1, 8: 2, 11: 2, 15: 2, 16: 2}[e]
            formula = (
                weight
                * fmpq(2) ** power
                * (1 - fmpq(a, 2) ** (n + 10))
                / a ** (k + 11 * n + 10)
            )
            need(q == formula, 'actual theta coefficient formula')
            need(
                vp_int(int(q.q), a) - vp_int(int(q.p), a) == k + 11 * n + 10,
                'uncancelled odd denominator',
            )
            if h == 6:
                for de in range(-1, 3):
                    aa, bb = S.source(h, a, de)
                    need(
                        all((x * 2 * a**ee).q == 1 for p in aa + bb for x in p),
                        'complete source coefficient normalization',
                    )
        if h in (6, 12, 18):
            need(
                k + 11 * n + 10 - ee == {6: 113, 12: 313, 18: 688}[h],
                'stated finite denominator lower bound',
            )
    modulus = fmpq_poly([-2] + [0] * 19 + [1])
    cp = fmpq_poly([CHART.get(i, 0) for i in range(20)])
    need(int(modulus.resultant(cp)) == DELTA == 29366288384, 'exact projection norm')
    gg, ss, _ = cp.xgcd(modulus)
    adj = ss * DELTA % modulus
    need(
        gg == 1 and all(q.q == 1 for q in adj) and cp * adj % modulus == DELTA,
        'integral inverse chart',
    )
    need(fmpz(224047).is_prime(), 'projection prime')
    for a in (3, 5):
        cs, outs = S.columns(6, a)
        idx = 0
        for de in range(-1, 3):
            pp, _ = S.source(6, a, de)
            for e0 in range(20):
                aa = tshift(pp, e0)
                ca = [
                    sum((tshift(aa, j)[k] * w for j, w in CHART.items()), fmpq_poly([]))
                    for k in range(20)
                ]
                need(
                    ca[0] / 2 == outs[idx][0],
                    'same projected scalar in the coordinate chart',
                )
                for e, w, old in zip((3, 8, 11, 15, 16), (1, 2, 2, 2, 2), cs[idx]):
                    need(
                        ca[20 - e] - w * ca[0] / 2 == old,
                        'each original formal chart equation',
                    )
                idx += 1
    for a, eta, d, gap, mm, cycle in (
        (3, -1, 2, 1, 1, [5, 7, 10, 5]),
        (5, 1, 2, 3, 1, [1, 3, 8, 4, 2, 1]),
    ):
        need((2**d * mm - eta) % (a - 2) == 0, 'integral cyclic bank chart')
        need(
            2 ** (gap + d) * mm == a**d * mm + eta * (2**gap - 1), 'exact cyclic reset'
        )
        need(cycle[0] == (2**d * mm - eta) // (a - 2), 'correct cyclic chart root')
        need(
            all(
                y == ((a * x + eta) // 2 if x % 2 else x // 2)
                for x, y in zip(cycle, cycle[1:])
            ),
            'control shortcut cycle',
        )
    checker.check(
        'exact source denominator, fixed chart and both cyclic controls', True
    )


def coordinate(checker):
    old = original_basis()
    rows = []
    for row in row_lists(old):
        out = [0] * 1200
        for de in range(4):
            for e in range(20):
                for k in range(15):
                    for j, w in CHART.items():
                        out[(de * 20 + (e + j) % 20) * 15 + k] += (
                            w * row[(de * 20 + e) * 15 + k] * (2 if e + j >= 20 else 1)
                        )
        rows.append(out)
    base = fmpz_mat(rows)
    for p, exponent in ((2, 56), (224047, 60)):
        base, index, stages = saturate(base, p)
        need(
            (index, stages) == (exponent, 1), 'exact full coordinate-kernel enlargement'
        )
    scalar_outputs(base, 14, coordinate=True)
    for p, rank in ((2, 60), (3, 54), (224047, 65), (PRIME, 65)):
        evaluation = nmod_mat(
            [
                [
                    sum(int(base[i, j * 15 + k]) * pow(2, k, p) for k in range(15)) % p
                    for j in range(80)
                ]
                for i in range(65)
            ],
            p,
        )
        need(evaluation.rank() == rank, 'coordinate polynomial rank at two')
    checker.check(
        'full coordinate degree-14 kernel and projection-prime independence', True
    )


def paid_witness(checker):
    data = load('flat_h6_d15.json')
    need(
        (data['h'], data['a'], data['d'], data['gap']) == (6, 3, 15, 36),
        'paid witness domain',
    )
    row = [int(x, 16) for x in data['input']]
    cs, outs = S.columns(6, 3)
    _, (ff, gg) = polynomials(row, 15, cs, outs)
    need(
        ff[0] and ff[0].q == 1 and all(not ff[k] for k in range(1, 36)),
        'nonzero integral constant and exact gap',
    )
    need(
        sum(abs(ff[k]) for k in range(36, len(ff))) < abs(ff[0]),
        'exact constant-tail dominance',
    )
    pair = [p(1) * 2 * 3**508 for p in (ff, gg)]
    need(all(x.q == 1 for x in pair), 'entire original integer normalization')
    f, g = [int(x) for x in pair]
    need([f, g] == [int(x, 16) for x in data['raw_pair']], 'exact complete scalar pair')
    content = gcd(f, g)
    f, g = f // content, g // content
    valuation = vp_int(f * bank(3, 1, 10, 4096) - g, 2)
    need(valuation < 4096, 'valuation determined by retained precision')
    need(
        (
            sum(map(abs, row)).bit_length(),
            abs(int(ff[0])).bit_length(),
            valuation,
            (abs(f) + abs(g)).bit_length(),
        )
        == (323, 311, 816, 1089),
        'full input, constant and primitive value prices',
    )
    need(f * g < 0, 'nonzero value at every positive integer')
    checker.check(
        'one complete degree-15 gap-36 input, primitive margin minus273', True
    )


def degree_profile(checker):
    cs, _ = S.columns(6, 3)
    generic = nmod_mat([[S.modq(c[e](2), PRIME) for c in cs] for e in range(5)], PRIME)
    need(generic.rank() == 5, 'generic polynomial equation rank')
    dimensions = (0, 0, 65, 135, 205, 275, 345, 420, 495, 570)
    for d, dim in zip(range(12, 22), dimensions):
        aa, _ = S.blocks(cs, d, PRIME)
        need(
            aa.rank()
            == min(coefficient_row_count(cs, d), aa.ncols())
            == aa.ncols() - dim,
            'matching exact rational coefficient-rank bounds',
        )
    base = original_basis()
    ev = nmod_mat(
        [
            [
                sum(int(base[i, j * 15 + k]) * pow(2, k, PRIME) for k in range(15))
                % PRIME
                for j in range(80)
            ]
            for i in range(65)
        ],
        PRIME,
    )
    need(ev.rank() == 65, 'retained basis independent over the rational function field')
    checker.check('exact degree profile, minimal indices 14x65,15x5,19x5', True)


def complement():
    cs, _ = S.columns(6, 3)
    eq = []
    for e in range(5):
        for k in range(max(c[e].degree() for c in cs) + 16):
            row = S.primitive_coeff_row(
                [
                    c[e][k - s] if 0 <= k - s <= c[e].degree() else fmpq(0)
                    for c in cs
                    for s in range(16)
                ]
            )
            if any(row):
                eq.append(row)
    aa = fmpz_mat(eq)
    rr, rank = modular(aa, PRIME).rref()
    need(
        (rank, aa.nrows(), aa.ncols()) == (1145, 1145, 1280),
        'complete degree-15 equation rank',
    )
    piv = [next(j for j in range(1280) if rr[i, j]) for i in range(rank)]
    free = [j for j in range(1280) if j not in piv]
    old = shifts(original_basis(), 1)
    rr, rank = nmod_mat(
        [[int(old[i, j]) % PRIME for j in free] for i in range(130)], PRIME
    ).rref()
    need(rank == 130, 'shifted rational subspace dimension')
    bp = [next(j for j in range(len(free)) if rr[i, j]) for i in range(rank)]
    newcols = [free[j] for j in range(len(free)) if j not in bp]
    need(len(newcols) == 5, 'five omitted rational directions')
    pp = fmpq_mat([[aa[i, j] for j in piv] for i in range(1145)])
    rhs = fmpq_mat([[aa[i, j] for j in newcols] for i in range(1145)])
    xx = pp.solve(rhs, algorithm='dixon')
    extra = []
    for k, j in enumerate(newcols):
        den = lcm(*(int(xx[i, k].q) for i in range(1145)))
        row = [0] * 1280
        row[j] = den
        for i, jj in enumerate(piv):
            row[jj] = -int(xx[i, k] * den)
        div = gcd(*row)
        extra.append([x // div for x in row])
    ee = fmpz_mat(extra)
    need(aa * ee.transpose() == fmpz_mat(1145, 5), 'all exact complement equations')
    need(
        nmod_mat(
            [[row[j] % PRIME for j in free] for row in row_lists(old) + extra], PRIME
        ).rank()
        == 135,
        'complete rational source span',
    )
    return ee


def bezout(values):
    div, coefficients = 0, []
    for value in values:
        oldr, rr = abs(div), abs(value)
        olds, ss, oldt, tt = 1, 0, 0, 1
        while rr:
            qq = oldr // rr
            oldr, rr = rr, oldr - qq * rr
            olds, ss = ss, olds - qq * ss
            oldt, tt = tt, oldt - qq * tt
        gg, ss, tt = oldr, olds, oldt * (1 if value >= 0 else -1)
        div = int(gg)
        coefficients = [int(ss) * x for x in coefficients] + [int(tt)]
    need(
        div == 1 and sum(c * v for c, v in zip(coefficients, values)) == 1,
        'integer right-inverse Bezout identity',
    )
    return coefficients


def complete_kernel(base, extra, records):
    n, m = base.nrows(), base.ncols()
    determinants = [int(rec['determinant'], 16) for rec in records]
    coefficients = bezout(determinants)
    er = fmpz_mat(5, n)
    for rec, cc, det in zip(records, coefficients, determinants):
        if not cc:
            continue
        bb, ee = combination_image(base, rec), combination_image(extra, rec)
        need(int(bb.det()) == det, 'right-inverse determinant')
        xx = (
            fmpq_mat(bb.transpose())
            .solve(fmpq_mat(ee.transpose()), algorithm='dixon')
            .transpose()
            * det
        )
        need(all(q.q == 1 for q in xx.entries()), 'integral adjugate action')
        xi = fmpz_mat([[int(xx[i, j]) for j in range(n)] for i in range(5)])
        need(xi * bb == det * ee, 'exact adjugate action')
        er += cc * xi
    ll = extra - er * base
    divisor = 0
    for seed in range(4):
        rng = random.Random(900 + seed)
        groups = [
            [(rng.randrange(m), rng.choice((-1, 1))) for _ in range(8)]
            for _ in range(5)
        ]
        divisor = gcd(divisor, int(combination_image(ll, {'groups': groups}).det()))
    need(divisor > 0, 'nonzero quotient determinant multiple')
    hh = fmpz_mat([[divisor * int(i == j) for j in range(5)] for i in range(5)])
    for j in range(m):
        extended = row_lists(hh) + [[int(ll[i, j]) % divisor for i in range(5)]]
        hh = fmpz_mat([row for row in row_lists(fmpz_mat(extended).hnf()) if any(row)])
        need(hh.nrows() == 5, 'full bounded quotient column lattice')
    cc = hh.transpose()
    ci = fmpq_mat(cc).inv()
    zz = ci * fmpq_mat(er)
    rounded = fmpz_mat(
        [
            [
                (2 * int(zz[i, j].p) + int(zz[i, j].q)) // (2 * int(zz[i, j].q))
                for j in range(n)
            ]
            for i in range(5)
        ]
    )
    qq = ci * fmpq_mat(extra) - (zz - fmpq_mat(rounded)) * fmpq_mat(base)
    need(all(q.q == 1 for q in qq.entries()), 'full integral quotient lift')
    ff = fmpz_mat([[int(qq[i, j]) for j in range(m)] for i in range(5)])
    need(
        cc * (ff - rounded * base) == ll,
        'exact primitive quotient and rounding identity',
    )
    return fmpz_mat(row_lists(base) + row_lists(ff))


def kernel(checker):
    degree_profile(checker)
    old = original_basis()
    for top, ranks in ((1, (125, 119, 74)), (7, (485, 443, 128))):
        shifted = shifts(old, top)
        for p, rank in zip((2, 3, 224047), ranks):
            need(
                modular(shifted, p).rank() == rank,
                'actual polynomial-shift saturation defect',
            )
    base = shifts(old, 1)
    for p, exponent, stages in ((2, 17, 7), (3, 12, 2)):
        base, index, count = saturate(base, p)
        need((index, count) == (exponent, stages), 'exact shift saturation index')
    need(
        constant_image(scalar_outputs(base, 15), 36) == 10 * 3**18 * 224047,
        'gap-36 image before projection-prime saturation',
    )
    base, index, stages = saturate(base, 224047)
    need((index, stages) == (56, 1), 'projection-prime shift index')
    records = load('primitive_shift_minors.json')['records']
    check_minors(base, records)
    fs = scalar_outputs(base, 15)
    for gap, value in (
        (1, 10 * 3**16),
        (36, 10 * 3**18),
        (72, 2**8 * 5 * 3**25 * 224047),
    ):
        need(constant_image(fs, gap) == value, 'primitive shifted-span constant image')
    checker.check('primitive rank-130 shifted span with complete constant images', True)
    full = complete_kernel(base, complement(), records)
    need((full.nrows(), full.ncols()) == (135, 1280), 'full integral source dimensions')
    fs = scalar_outputs(full, 15)
    check_minors(full, load('primitive_full_minors.json')['records'])
    for gap, value in ((1, 5 * 3**16), (36, 10 * 3**18), (72, 2**8 * 5 * 3**25)):
        need(constant_image(fs, gap) == value, 'full integer source constant image')
    checker.check(
        'full primitive degree-15 source kernel and intrinsic constant divisors', True
    )


def run(checker, quick=False, part='all'):
    if quick:
        print(
            'REDUCED COVERAGE: affine-class lower bound, full degree-15 completion and degree profile omitted.'
        )
    if part in ('all', 'algebra'):
        analytic(checker)
        paid_witness(checker)
    if part in ('all', 'coordinate'):
        coordinate(checker)
    if part in ('all', 'affine') and not quick:
        from . import affine_class_checks

        affine_class_checks.run(checker)
    if part in ('all', 'kernel') and not quick:
        kernel(checker)
    if quick and part in ('kernel', 'affine'):
        raise ValueError('kernel part requires the full run')
