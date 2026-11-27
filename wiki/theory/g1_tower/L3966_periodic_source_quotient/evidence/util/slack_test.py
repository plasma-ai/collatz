"""First test of extra coefficient freedom, including primitive image charge.

LLL is a search here, not an optimum or an all-direction bound. The coefficient
kernel is saturated; every reported direction is checked exactly.
"""

import itertools
import json
import math
from fractions import Fraction as Q
from pathlib import Path

from flint import ctx
from repair_tests import coefficient_kernel, evaluate, old

require = old.require
ctx.threads = 1
HERE = Path(__file__).resolve().parents[1] / 'output'


def run():
    records = []
    for name, (ds, gs) in {'tm': old.tm(180), 'irregular': old.irregular(180)}.items():
        for degree in (4, 8, 12):
            for rows in (degree, degree - 1, degree // 2):
                start = 2 * degree
                a, _, K = coefficient_kernel(ds, gs, degree, rows, start)
                reduced, transform = K.lll(transform=True)
                require(transform * K == reduced, 'transform * K == reduced')
                require(
                    abs(int(transform.det())) == 1, 'abs(int(transform.det())) == 1'
                )
                basis = reduced.tolist()
                candidates = list(basis)
                for i, j in itertools.combinations(range(len(basis)), 2):
                    for coefficient in (-2, -1, 1, 2):
                        candidates.append(
                            [x + coefficient * y for x, y in zip(basis[i], basis[j])]
                        )
                forms = []
                for b in candidates:
                    b = list(map(int, b))
                    g = math.gcd(*b)
                    b = [x // g for x in b]
                    result = evaluate(a, b, ds, start, rows)
                    if result:
                        forms.append(result)
                forms.sort(key=lambda x: -x['paid_gain'])
                first = forms[0]
                A, B = map(int, first['pair'])
                second = next(
                    (
                        x
                        for x in forms[1:]
                        if A * int(x['pair'][1]) - B * int(x['pair'][0])
                    ),
                    None,
                )
                record = dict(
                    family=name,
                    degree=degree,
                    contacts=rows,
                    nullity=len(basis),
                    searched=len(candidates),
                    best=first,
                    independent_second=second,
                )
                records.append(record)
                print(
                    name,
                    degree,
                    rows,
                    'dimension',
                    len(basis),
                    'best',
                    round(first['paid_gain'], 3),
                    'second',
                    None if second is None else round(second['paid_gain'], 3),
                    'negative_root',
                    Q(first['root']) < 0,
                    flush=True,
                )
    (HERE / 'slack_test.json').write_text(json.dumps(records, indent=2) + '\n')
