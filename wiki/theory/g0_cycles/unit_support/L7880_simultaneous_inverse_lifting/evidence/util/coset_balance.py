"""First tests for the cyclic incidence kernel and balanced-coset slope law."""

from .guards import need
from fractions import Fraction
from math import prod
from pathlib import Path
import json
from .cone import factor

ROOT = Path(__file__).resolve().parents[1] / 'output'
SOURCES = [
    ('T1', 3, 1, [1], [2]),
    ('M5', 3, -1, [5, 7], [1, 2]),
    ('M17', 3, -1, [17, 25, 37, 55, 41, 61, 91], [1, 1, 1, 2, 1, 1, 4]),
    ('F13', 5, 1, [13, 33, 83], [1, 1, 5]),
    ('F17', 5, 1, [17, 43, 27], [1, 3, 3]),
    ('R47', 3, 47, [65, 121, 205, 331], [1, 1, 1, 4]),
]


def rref(matrix, n):
    a = [[Fraction(x) for x in row] for row in matrix]
    r = 0
    pivots = []
    for j in range(n):
        p = next((i for i in range(r, len(a)) if a[i][j]), None)
        if p is None:
            continue
        a[r], a[p] = (a[p], a[r])
        scale = a[r][j]
        a[r] = [x / scale for x in a[r]]
        for i in range(len(a)):
            if i != r:
                scale = a[i][j]
                a[i] = [x - scale * y for x, y in zip(a[i], a[r])]
        pivots.append(j)
        r += 1
    return (a, pivots)


def run():
    out = {}
    for name, m, c, ns, aa in SOURCES:
        k, A = (len(ns), sum(aa))
        need(
            all((m * ns[i] + c == 2 ** aa[i] * ns[(i + 1) % k] for i in range(k))),
            'exact obligation at source line 45',
        )
        fs = [factor(n) for n in ns]
        ps = sorted(set().union(*fs))
        need(2 not in ps and m not in ps, 'exact obligation at source line 48')
        B = [
            [fs[(i + 1) % k].get(p, 0) - fs[i].get(p, 0) for i in range(k)] for p in ps
        ]
        need(all((sum(row) == 0 for row in B)), 'exact obligation at source line 50')
        reduced, pivots = rref(B, k)
        need(len(pivots) == k - 1, 'exact obligation at source line 52')
        out[name] = dict(
            m=m,
            c=c,
            states=ns,
            exponents=aa,
            primes=ps,
            incidence=B,
            reduced=[[str(x) for x in row] for row in reduced],
            rank=len(pivots),
            slope=str(Fraction(A, k)),
        )
    ns, aa = SOURCES[2][3:]
    base = [Fraction(3 * n - 1, 3 * n) for n in ns]
    examples = [
        (125, -1, 1, 187, [-1, 1, 1, 0, 0, 0, 0]),
        (407, -1, 2, 305, [0, -1, 0, 1, 1, 0, 0]),
        (1517, -1, 1, 2275, [0, -1, 0, 0, 1, 1, 0]),
        (3355, -1, 4, 629, [0, 0, -1, 0, 0, 1, 1]),
        (121, 1, 2, 91, [0, -1, -1, 1, 1, 1, 0]),
        (4961, 1, 2, 3721, [0, -1, -1, 1, 2, 0, 0]),
    ]
    pivots = []
    for u, c, a, v, h in examples:
        need(
            sum(h) == 1 and sum((x * y for x, y in zip(h, aa))) == a,
            'exact obligation at source line 69',
        )
        need(
            prod((r**z for r, z in zip(base, h)), start=Fraction(1))
            == Fraction(3 * u + c, 3 * u),
            'exact obligation at source line 70',
        )
        need(3 * u + c == 2**a * v, 'exact obligation at source line 71')
        M = max(h)
        need(M >= 1, 'exact obligation at source line 73')
        counts = [M - z for z in h]
        rows = [
            (ns[i], -1, aa[i], ns[(i + 1) % 7])
            for i, q in enumerate(counts)
            for _ in range(q)
        ]
        rows.append((u, c, a, v))
        need(
            prod((row[0] for row in rows)) == prod((row[3] for row in rows)),
            'exact obligation at source line 77',
        )
        need(
            len(rows) == 7 * M and sum((row[2] for row in rows)) == 11 * M,
            'exact obligation at source line 78',
        )
        H = [q + z for q, z in zip(counts, h)]
        need(H == [M] * 7, 'exact obligation at source line 80')
        pivots.append(
            dict(
                new_row=[u, c, a, v],
                h=h,
                original_multiplicities=counts,
                rows=rows,
                length=len(rows),
                A=sum((row[2] for row in rows)),
                slope='11/7',
                aggregate_h=H,
            )
        )
    out['M17_pivots'] = pivots
    B = out['M17']['incidence']
    ps = out['M17']['primes']
    need(B[ps.index(7)] == B[ps.index(13)], 'exact obligation at source line 89')
    cycle5 = [(5, 1, 7), (7, 2, 5)]
    need(
        all((3 * u - 1 == 2**a * v for u, a, v in cycle5)),
        'exact obligation at source line 91',
    )
    need(Fraction(3, 2) != Fraction(11, 7), 'exact obligation at source line 92')
    out['outside_coset'] = dict(
        rows=cycle5,
        slope='3/2',
        distinguishing_character='v_7 - v_13',
        source_character_values=[0] * 7,
        row_character_values=[1, -1],
    )
    (ROOT / 'coset_balance.json').write_text(json.dumps(out, indent=2) + '\n')
    print(
        'incidence ranks',
        {name: (out[name]['rank'], out[name]['slope']) for name, *_ in SOURCES},
    )
    print(
        'six M17 balanced pivots',
        [(p['new_row'][0], p['length'], p['A']) for p in pivots],
    )
    print('full-support escape', out['outside_coset'])


if __name__ == '__main__':
    run()
