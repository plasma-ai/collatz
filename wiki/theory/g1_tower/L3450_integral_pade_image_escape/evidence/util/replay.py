import json
import math
import sys
from fractions import Fraction as F
from pathlib import Path
from flint import fmpq_mat, fmpz_mat

sys.set_int_max_str_digits(0)
from .image import coefficients, dot, burst_series
from .obstruction import image

ASSETS = Path(__file__).resolve().parents[1] / 'assets'

CHECKER = None


def check(condition, label):
    if CHECKER is not None:
        CHECKER.check(label, bool(condition))
    if not condition:
        raise ArithmeticError(label)


def valuation(n):
    n = abs(n)
    return math.inf if not n else (n & -n).bit_length() - 1


def lattice_content(matrix):
    hh = matrix.hnf()
    rows = [[int(v) for v in row] for row in hh.tolist() if any(row)]
    if len(rows) != matrix.ncols():
        return (None, len(rows))
    return (abs(int(fmpz_mat(rows).det())), len(rows))


def replay(path):
    z = json.loads(path.read_text())
    D, L, J = (z['D'], z['L'], z['J'])
    kind = z['kind']
    c = z.get('bank_multiplier', 243)
    cs = coefficients(kind, 4 * L + 100)
    cols = z['allowed_columns']
    weights = [2**j * 3 ** (D - j) for j in range(D + 1)]
    b = [[int(v) for v in row] for row in z['image_basis']]
    for row, ev in zip(z['image_basis_Q'], b):
        Q = [0] * (D + 1)
        for j, a in zip(cols, row):
            Q[j] = a
        check(
            all(
                (
                    sum((Q[j] * cs[n - j] for j in range(D + 1))) == 0
                    for n in range(D + 1, L)
                )
            ),
            'basis contact',
        )
        P = [sum((Q[j] * cs[n - j] for j in range(n + 1))) for n in range(D + 1)]
        check(
            [sum((a * w for a, w in zip(pol, weights))) for pol in (P, Q)] == ev,
            'basis evaluation',
        )
    det = abs(b[0][0] * b[1][1] - b[0][1] * b[1][0])
    check(det > 0, 'rank two')
    n0, n1 = (dot(b[0], b[0], c), dot(b[1], b[1], c))
    ip = dot(b[0], b[1], c)
    check(n0 <= n1 and 2 * abs(ip) <= n0, 'Gauss conditions')
    check(F(n1) - F(ip * ip, n0) >= F(3, 4) * n0, 'Gauss perpendicular lower bound')
    constraints = [[cs[n - j] for n in range(D + 1, L)] for j in cols]
    pe = [sum((cs[n - j] * weights[n] for n in range(j, D + 1))) for j in cols]
    C = fmpz_mat(constraints)
    check(C.rank() == L - D - 1, 'full independent constraint rank')
    retained = ASSETS / f'weighted_coset_{kind}_{D}_{L}_{J}.json'
    if retained.exists():
        prev = json.loads(retained.read_text())
        KR = fmpz_mat(
            [[row[j] for j in cols] for row in [prev['Q']] + prev['cover_basis_Q']]
        )
        check(prev['Q'][0] > 0, 'retained constant direction')
    else:
        ch, ct = C.hnf(transform=True)
        ids = [
            i
            for i in range(ch.nrows())
            if not any((ch[i, j] for j in range(ch.ncols())))
        ]
        KR = fmpz_mat([[ct[i, j] for j in range(len(cols))] for i in ids]).lll()
    rank = KR.nrows()
    check(rank == len(cols) - (L - D - 1), 'expected full kernel dimension')
    check(
        not any((v for row in (KR * C).tolist() for v in row)),
        'independent kernel contact',
    )
    check(
        lattice_content(KR.transpose()) == (1, rank),
        'primitive integer kernel certificate',
    )
    evaluation = fmpz_mat([[pe[j], weights[cols[j]]] for j in range(len(cols))])
    ek = KR * evaluation
    check(lattice_content(ek) == (det, 2), 'complete image index from saturated kernel')
    esc = z['escape_witness']
    i = esc['escape_index']
    check(i in (0, 1) and b[i][0] % 3 != 0, 'escaping row')
    check(i == 0 or b[0][0] % 3 == 0, 'first row does not escape')
    if i:
        perp = F(n1) - F(ip * ip, n0)
        check(4 * perp > n1, 'exclude |l|>=2 in the escape minimum')
    EP, EQ = (esc['escape_P'], esc['escape_Q'])
    ev = [int(v) for v in esc['escape_value']]
    check(ev[0] % 3 == 1, 'specified residue class')
    check(
        [sum((a * w for a, w in zip(pol, weights))) for pol in (EP, EQ)] == ev,
        'escape evaluation',
    )
    check(
        all(
            (
                sum((EQ[j] * cs[n - j] for j in range(D + 1))) == 0
                for n in range(D + 1, L)
            )
        ),
        'escape contact',
    )
    check(dot(ev, ev, c) == (n0, n1)[i], 'escape has the certified minimum')
    PV = [int(v) for v in z['positive_evaluation']]
    check(all((a > 0 for a in PV)), 'positive evaluations')
    check(
        [sum((a * w for a, w in zip(pol, weights))) for pol in (z['P'], z['Q'])] == PV,
        'positive preimage',
    )
    check(
        all(
            (
                sum((z['Q'][j] * cs[n - j] for j in range(D + 1))) == 0
                for n in range(D + 1, L)
            )
        ),
        'positive contact',
    )
    check(
        math.gcd(*z['P'], *z['Q']) == int(z['coefficient_content']),
        'complete coefficient content',
    )
    check(math.gcd(*PV) == int(z['evaluation_content']), 'complete evaluated content')
    precision = z['image_precision'] + 80
    mod = 2**precision
    check(precision < len(cs), 'all omitted series terms vanish modulo precision')
    residue = (
        sum(
            (
                cc * pow(2, n, mod) * pow(3, -n, mod)
                for n, cc in enumerate(cs[:precision])
                if cc
            )
        )
        % mod
    )
    pe = min((valuation((a - bb * residue) % mod) for a, bb in b))
    check(pe == z['image_precision'], 'exact common image precision')
    check(
        valuation((PV[0] - PV[1] * residue) % mod) == z['exact_e'],
        'positive exact precision',
    )
    if kind == 'sparse_ctl':
        check((residue + c) % mod == 0, 'one fixed control bank')
        check(abs(ev[0]) + c * abs(ev[1]) >= 2**pe, 'control escape norm obstruction')
    else:
        check(abs(ev[0]) + c * abs(ev[1]) < 2**L, 'paid escape norm')
        check(PV[0] + c * PV[1] < 2**L, 'paid positive norm')
    return dict(
        kind=kind,
        D=D,
        L=L,
        J=J,
        complete_image=True,
        exact_mod3_minimum=True,
        precision=pe,
        determinant_odd_part=str(det // 2 ** valuation(det)),
    )


def burst_checks():
    n = 1400
    for irregular in (False, True):
        direct = [0] * (n + 1)
        i = 0
        epssum = 0
        while True:
            a = 29 * i * (i - 1) // 2 + 18 * i + 2 * epssum
            G = 7 * i * (i - 1) // 2 + i + epssum
            if a > n:
                break
            eps = i.bit_count() % 2 if irregular else 0
            count = 7 * i + eps
            for j in range(count + 1):
                if a + 2 * j <= n:
                    direct[a + 2 * j] = 2 ** (G + j)
            clearance = 3 * i + 52 - 6 * eps
            check(clearance >= 3 * i + 46, 'irregular pd clearance')
            if i >= 1:
                check(clearance - 5 * (15 * i + 3) < 0, 'deep anchor ordering')
            epssum += eps
            i += 1
        check(
            direct == burst_series(n, irregular),
            'independent closed support and coefficient formulas',
        )
    return dict(burst_supports=True, irregular_pd_clearance='3i+52-6epsilon_i >= 3i+46')


def index_obstructions():
    gaps = [2, 4, 2, 2, 4]
    positions = [0]
    for d in gaps:
        positions.append(positions[-1] + d)
    cs = [0] * 16
    for j, e in enumerate(positions):
        cs[e] = 2**j
    z = image(cs, 8, 15)
    check(z['basis'] == [[1, 1611641], [0, 7340032]], 'seven obstruction image')
    p = [1, 0, 3, 0, 3]
    q = [1, 0, 1, 0, 1, 0, 1]
    check(
        all(
            (
                (
                    sum((q[j] * cs[n - j] for j in range(min(n, 6) + 1)))
                    - (p[n] if n < len(p) else 0)
                )
                % 7
                == 0
                for n in range(15)
            )
        ),
        'short rational recurrence modulo seven',
    )
    xv = 2 * pow(3, -1, 7) % 7
    pv = sum((a * pow(xv, j, 7) for j, a in enumerate(p))) % 7
    qv = sum((a * pow(xv, j, 7) for j, a in enumerate(q))) % 7
    check((pv - 5 * qv) % 7 == 0 and qv != 0, 'forced evaluated line modulo seven')
    realised_gaps = gaps + [2]
    depths = [3] + realised_gaps
    S = T = E = 0
    for j in range(len(realised_gaps)):
        E = 3 ** depths[j] * E + 2**T
        S += depths[j]
        T += 1 + depths[j + 1]
    M = (2**T - E) * pow(3**S, -1, 2 ** (T + 1)) % 2 ** (T + 1)
    banks = [M]
    for j in range(len(realised_gaps)):
        numerator = 3 ** depths[j] * banks[-1] + 1
        check(numerator % 2 ** (1 + depths[j + 1]) == 0, 'integer reset')
        banks.append(numerator // 2 ** (1 + depths[j + 1]))
    check(all((v > 0 and v % 2 for v in banks)), 'one positive integer prefix realizer')
    family = []
    for r, p in ((3, 7), (5, 31), (7, 127)):
        E = r + 1
        L = 2 * E
        coeff = [0] * (L + 1)
        j = 0
        while j + j // r <= L:
            coeff[j + j // r] = 2**j
            j += 1
        zz = image(coeff, E, L)
        check(
            zz['rank'] == 2 and int(zz['odd']) % p == 0,
            'arbitrarily large prime pattern first tests',
        )
        family.append(dict(period=r, D=E, L=L, odd=zz['odd']))
    return dict(
        seven_index=z['basis'], positive_prefix_bank=M, banks=banks, prime_family=family
    )


def cyclic_controls():
    for beta, P, Q, D, bank_sign, bank_factor in (
        (3, [1], [1, -2], 1, 1, 3),
        (3, [1], [1, 0, -2], 2, -1, 9),
        (5, [7], [1, 0, -8], 2, 1, 25),
    ):
        values = [
            sum((a * 2**j * beta ** (D - j) for j, a in enumerate(pol)))
            for pol in (P, Q)
        ]
        check(
            values[0] + bank_sign * bank_factor * values[1] == 0,
            'actual cyclic bank root',
        )
        check(values[0] % beta == 0, 'cyclic residue guard cannot escape')
    return dict(
        cyclic_evaluations=[[3, -1], [9, 1], [175, -7]],
        bank_roots_preserved=True,
        seed_seven='9(s-7)/4096',
    )
