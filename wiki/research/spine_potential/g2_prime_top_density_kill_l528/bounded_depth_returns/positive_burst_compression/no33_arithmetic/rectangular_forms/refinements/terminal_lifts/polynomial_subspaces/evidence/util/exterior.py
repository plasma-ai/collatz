"""Verify retained inputs without calling discovery or reduction routines."""

import itertools
import json
import math
from pathlib import Path
import flint

flint.ctx.threads = 1
HERE = Path(__file__).resolve().parents[1] / 'assets' / 'exterior'
P = flint.fmpz_poly


def determinant(A):
    if len(A) == 1:
        return A[0][0]
    return sum(
        (
            (-1) ** j * A[0][j] * determinant([r[:j] + r[j + 1 :] for r in A[1:]])
            for j in range(len(A))
        ),
        P([]),
    )


def ev(p, L):
    return sum((int(p[j]) * 8**j * 9 ** (L - j) for j in range(p.degree() + 1)))


def context(data):
    n = data['record']['n']
    M = 18 * n
    C = [0]
    if not all(bit in (0, 1) for bit in data['word']):
        raise ValueError('The local word must be binary')
    if data['cols'] != sorted(set(data['cols'])) or not all(
        0 <= k <= 2 * n for k in data['cols']
    ):
        raise ValueError('Invalid original column support')
    for bit in data['word']:
        C.append(C[-1] + bit)
    u = lambda h: h * (h - 1) // 2 + C[M + h] - C[M]
    return (n, M, C, u)


def poly_id(data, polys):
    n, M, C, u = context(data)
    for row in polys:
        for i in range(1, n + 1):
            coeff = {}
            for k, p in zip(data['cols'], row):
                for e, x in enumerate(p):
                    coeff[e + u(i - k)] = coeff.get(e + u(i - k), 0) + x
            if not not any(coeff.values()):
                raise ValueError('Failed obligation: not any(coeff.values())')


def v2(x):
    x = abs(x)
    if not x:
        raise ValueError('Failed obligation: x')
    return (x & -x).bit_length() - 1


def vector_data(data, rows):
    n, M, C, u = context(data)
    cols = data['cols']

    def moment(row, i):
        es = [u(i - k) for k in cols]
        D = max(es)
        return sum((r * 8**e * 9 ** (D - e) for r, e in zip(row, es)))

    if not all((moment(row, i) == 0 for row in rows for i in range(1, n + 1))):
        raise ValueError(
            'Failed obligation: all((moment(row, i) == 0 for row in rows for i in range(1, n + 1)))'
        )
    q = flint.fmpq(8, 9)
    z = flint.fmpq(128, 243)
    t = q**M * z
    b = M - 2 * n
    S = [flint.fmpq(0)]
    for j in range(1, 2 * n + 1):
        S.append(S[-1] + q ** (b * j + j * (j - 1) // 2 + C[b + j] - C[b]) * z**j)
    pairs = []
    later = []
    for row in rows:
        pairs.append(
            (
                sum(
                    (r * t**k * S[2 * n - k] for r, k in zip(row, cols)), flint.fmpq(0)
                ),
                sum((r * t**k for r, k in zip(row, cols)), flint.fmpq(0)),
            )
        )
        for i in range(n + 1, n + len(cols) + 2):
            val = moment(row, i)
            if val:
                a = min((v2(r) + 3 * u(i - k) for r, k in zip(row, cols) if r))
                delta = v2(val) - a
                later.append(
                    dict(
                        row=i,
                        excess=delta,
                        threshold=54 * n + 7 + 3 * (i - 2 * n),
                        certified=delta < 54 * n + 7 + 3 * (i - 2 * n),
                    )
                )
                break
        else:
            raise AssertionError('missing first nonzero row')
    rank = (
        2
        if any((a * d - b * c for (a, b), (c, d) in itertools.combinations(pairs, 2)))
        else int(any((a or b for a, b in pairs)))
    )
    alpha = min(
        (v2(r) + 3 * u(n + 1 - k) for row in rows for r, k in zip(row, cols) if r)
    )
    beta = min((v2(val) for row in rows if (val := moment(row, n + 1))), default=None)
    return (rank, alpha, beta, later)


def saturated(data, rows, expected):
    k = len(rows)
    N = len(rows[0])
    A = flint.fmpz_mat(rows)
    if not A.rank() == k:
        raise ValueError('Failed obligation: A.rank() == k')
    gcd = 0
    for I in itertools.combinations(range(N), k):
        gcd = math.gcd(
            gcd, int(flint.fmpz_mat([[r[i] for i in I] for r in rows]).det())
        )
    if not gcd == 1:
        raise ValueError('Failed obligation: gcd == 1')
    rank, alpha, beta, later = vector_data(data, rows)
    if not (rank, alpha, beta) == (
        expected['source_pair_rank'],
        expected['alpha'],
        expected['beta'],
    ):
        raise ValueError(
            "Failed obligation: (rank, alpha, beta) == (expected['source_pair_rank'], expected['alpha'], expected['beta'])"
        )
    if not later == [r['later_first_nonzero'] for r in expected['tests']]:
        raise ValueError(
            "Failed obligation: later == [r['later_first_nonzero'] for r in expected['tests']]"
        )
    n = data['record']['n']
    paid = all(
        (
            max((abs(x) for x in row)) <= 9 ** (n * n + 1) * 2 ** (16 * n * n)
            for row in rows
        )
    )
    heights = [max(abs(x) for x in row).bit_length() for row in rows]
    if heights != [test['raw_height_bits'] for test in expected['tests']]:
        raise ValueError('Incorrect retained basis height')
    if not paid == expected['all_paid']:
        raise ValueError("Failed obligation: paid == expected['all_paid']")


def plane_file(path):
    data = json.loads(path.read_text())
    rec = data['record']
    n = rec['n']
    exterior = rec if 'gcd' in rec else data['plane']
    polys = data['input_polynomials']
    k = len(polys)
    N = len(polys[0])
    poly_id(data, polys)
    rows = [[P(p) for p in row] for row in polys]
    L = max((p.degree() for row in rows for p in row))
    B = max((abs(int(x)) for row in rows for p in row for x in p))
    g = P(exterior['gcd'])
    ws = {}
    for I in itertools.combinations(range(N), k):
        m = determinant([[row[j] for j in I] for row in rows])
        if 'primitive_minors' in exterior:
            w = P(exterior['primitive_minors'][','.join(map(str, I))])
        else:
            w, remainder = divmod(m, g)
            if not not remainder:
                raise ValueError('Failed obligation: not remainder')
        if not w * g == m:
            raise ValueError('Failed obligation: w * g == m')
        ws[I] = w
    gcd = P([])
    for w in ws.values():
        gcd = gcd.gcd(w)
    if not gcd.degree() == 0:
        raise ValueError('Failed obligation: gcd.degree() == 0')
    D = max((p.degree() for p in ws.values()))
    if not D == exterior['degree']:
        raise ValueError("Failed obligation: D == exterior['degree']")
    values = {I: ev(w, D) for I, w in ws.items()}
    if not any(values.values()):
        raise ValueError('Failed obligation: any(values.values())')
    # Kernel membership alone would not identify this exterior plane.
    pivot = next(I for I, value in values.items() if value)
    chart_pivot = int(
        flint.fmpz_mat([[r[j] for j in pivot] for r in data['vectors']]).det()
    )
    if not chart_pivot:
        raise ValueError('The chart has lost its exterior pivot')
    for I, value in values.items():
        chart_minor = int(
            flint.fmpz_mat([[r[j] for j in I] for r in data['vectors']]).det()
        )
        if chart_minor * values[pivot] != value * chart_pivot:
            raise ValueError('The retained chart has a different exterior plane')
    H = math.factorial(k) * (L + 1) ** (k - 1) * B**k
    upper_squared = 17 ** (2 * k * L) * (k * L + 1) * H * H
    if not max((abs(x) for x in values.values())) ** 2 <= upper_squared:
        raise ValueError(
            'Failed obligation: max((abs(x) for x in values.values())) ** 2 <= upper_squared'
        )
    if not flint.fmpz_mat(data['vectors']).rank() == k:
        raise ValueError(
            "Failed obligation: flint.fmpz_mat(data['vectors']).rank() == k"
        )
    if not max((abs(x) for r in data['vectors'] for x in r)) <= max(
        (abs(x) for x in values.values())
    ):
        raise ValueError(
            "Failed obligation: max((abs(x) for r in data['vectors'] for x in r)) <= max((abs(x) for x in values.values()))"
        )
    rank, _, _, _ = vector_data(data, data['vectors'])
    expected = rec.get(
        'source_pair_rank', rec.get('saturated', {}).get('source_pair_rank')
    )
    if not rank == expected:
        raise ValueError('Failed obligation: rank == expected')
    if 'saturated_vectors' in data:
        target = rec['saturated'] if 'saturated' in rec else rec
        saturated(data, data['saturated_vectors'], target)
        if not flint.fmpz_mat(data['vectors'] + data['saturated_vectors']).rank() == k:
            raise ValueError(
                "Failed obligation: flint.fmpz_mat(data['vectors'] + data['saturated_vectors']).rank() == k"
            )
    if 'raw_rank' in rec:
        direct = [[ev(p, L) for p in row] for row in rows]
        if not flint.fmpz_mat(direct).rank() == rec['raw_rank'] == 1:
            raise ValueError(
                "Failed obligation: flint.fmpz_mat(direct).rank() == rec['raw_rank'] == 1"
            )
    if path.name.startswith('phase_'):
        bits = rec['bits']
        period = min(
            t
            for t in range(1, len(bits) + 1)
            if all(bits[j] == bits[(j + t) % len(bits)] for j in range(len(bits)))
        )
        if period != rec['least_period'] or not 0 <= rec['phase'] < period:
            raise ValueError('Incorrect period or phase')
        if data['word'] != [
            int(bits[(j + rec['phase']) % len(bits)]) for j in range(len(data['word']))
        ]:
            raise ValueError('The phase does not match the retained word')
        if not (rank == 2 and rec['all_paid'] and rec['beta'] - rec['alpha'] <= 1):
            raise ValueError('Failed paid phase selector')


def root_file():
    data = json.loads((HERE / 'root_plane_p10_6_2.json').read_text())
    n, M, _, _ = context(data)
    r = data['record']
    saturated(data, data['bad_vectors'], r['bad'])
    saturated(data, data['saturated_repaired_vectors'], r['repaired'])
    f = P([-(2 ** (3 * M + 7)), 3 ** (2 * M + 5)])
    for bad, good in zip(data['bad_vectors'], data['repaired_vectors']):
        if not P(bad) == f * P(good):
            raise ValueError('Failed obligation: P(bad) == f * P(good)')
        if not max((abs(x) for x in good)) * (
            3 ** (2 * M + 5) - 2 ** (3 * M + 7)
        ) <= max((abs(x) for x in bad)):
            raise ValueError(
                'Failed obligation: max((abs(x) for x in good)) * (3 ** (2 * M + 5) - 2 ** (3 * M + 7)) <= max((abs(x) for x in bad))'
            )
    if not vector_data(data, data['repaired_vectors'])[0] == 1:
        raise ValueError(
            "Failed obligation: vector_data(data, data['repaired_vectors'])[0] == 1"
        )


def near_root_file():
    data = json.loads((HERE / 'near_root_tm6.json').read_text())
    n, M, C, u = context(data)
    rec = data['record']
    polys = [data['mixed_polynomials'], data['companion_polynomials']]
    poly_id(data, polys)
    mixed = [P(p) for p in polys[0]]
    L = max((p.degree() for p in mixed))
    raw = [ev(p, L) for p in mixed]
    g = math.gcd(*raw)
    if not [x // g for x in raw] == data['mixed_vector']:
        raise ValueError(
            "Failed obligation: [x // g for x in raw] == data['mixed_vector']"
        )
    if not max((abs(x) for x in data['mixed_vector'])) <= 9 ** (n * n + 1) * 2 ** (
        16 * n * n
    ):
        raise ValueError(
            "Failed obligation: max((abs(x) for x in data['mixed_vector'])) <= 9 ** (n * n + 1) * 2 ** (16 * n * n)"
        )
    D = rec['D']
    companion = [P([0] * D + p) for p in data['companion_polynomials']]
    root = [a - ev(p, L) for a, p in zip(raw, companion)]
    if not vector_data(data, [root])[0] == 0:
        raise ValueError('Failed obligation: vector_data(data, [root])[0] == 0')
    rank, _, _, later = vector_data(data, [data['mixed_vector']])
    if not (rank == 1 and (not later[0]['certified'])):
        raise ValueError("Failed obligation: rank == 1 and (not later[0]['certified'])")
    if later != [rec['mixed_tests'][0]['later_first_nonzero']]:
        raise ValueError('Incorrect exact near-root excess')
    if (
        max(abs(x) for x in data['mixed_vector']).bit_length()
        != rec['mixed_height_bits']
    ):
        raise ValueError('Incorrect exact near-root height')
    for p, degree in rec['modular_pade_gcd_degrees'].items():
        p = int(p)
        q = 8 * pow(9, -1, p) % p
        coeff = data['mixed_vector']
        r = [x % p for x in coeff]
        f = [pow(q, j * (j - 1) // 2 + C[j] - M * j, p) for j in range(M + 1)]
        a = [
            sum((r[k] * f[j - k] for k in range(min(j, len(r) - 1) + 1))) % p
            for j in range(M + 1)
        ]
        if not (r[-1] and a[-1]):
            raise ValueError('Failed obligation: r[-1] and a[-1]')
        if not flint.nmod_poly(r, p).gcd(flint.nmod_poly(a, p)).degree() == degree == 0:
            raise ValueError(
                'Failed obligation: flint.nmod_poly(r, p).gcd(flint.nmod_poly(a, p)).degree() == degree == 0'
            )
    saturated(data, data['saturated_vectors'], rec['saturated'])
    if (
        not flint.fmpz_mat(data['chart_vectors'] + data['saturated_vectors']).rank()
        == 2
    ):
        raise ValueError(
            "Failed obligation: flint.fmpz_mat(data['chart_vectors'] + data['saturated_vectors']).rank() == 2"
        )


def constants():
    if not 18**40 < 2**167:
        raise ValueError('Failed obligation: 18 ** 40 < 2 ** 167')
    if not (400 < 2**10 and 401**40 < 2 * 400**40):
        raise ValueError(
            'Failed obligation: 400 < 2 ** 10 and 401 ** 40 < 2 * 400 ** 40'
        )
    X = P([400, 1])
    for p in (
        13 * X**3 - 4875 * X**2 - 400 * X - 6000,
        X**3 - 51 * X**2 - 64 * X,
        17 * X**2 - 3622 * X - 880,
    ):
        if not all((x > 0 for x in p)):
            raise ValueError('Failed obligation: all((x > 0 for x in p))')
    if not 6 * 720 * 3 < 2**14:
        raise ValueError('Failed obligation: 6 * 720 * 3 < 2 ** 14')
    for multiplier, offset, cycle in ((3, -1, (5, 7, 10)), (5, 1, (1, 3, 8, 4, 2))):
        for j, value in enumerate(cycle):
            successor = (multiplier * value + offset) // 2 if value % 2 else value // 2
            if successor != cycle[(j + 1) % len(cycle)]:
                raise ValueError('Native shortcut cycle failed')
    if not 5**330 > 2**524:
        raise ValueError('The quinary leading budget was not negative')


def main():
    constants()
    files = sorted(
        [
            *HERE.glob('plane_*.json'),
            *HERE.glob('collapsed_*.json'),
            *HERE.glob('degenerate_*.json'),
            *HERE.glob('phase_*.json'),
        ]
    )
    for path in files:
        plane_file(path)
    root_file()
    near_root_file()
    print(
        f'primitive exterior, paid height, polynomial identities and saturated planes: {len(files)} verified'
    )
    print(
        'rank-one and rank-zero source pairs, exact root repair and coprime near-root challenge verified'
    )
    print(
        'uniform rank-six price constants verified by exact positive-coefficient identities'
    )


if __name__ == '__main__':
    main()
