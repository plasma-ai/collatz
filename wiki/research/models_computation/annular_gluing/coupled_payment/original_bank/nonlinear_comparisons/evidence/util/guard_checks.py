"""Replay all retained normalized lifts, joint guards and resultants exactly."""

from pathlib import Path
from fractions import Fraction as F
from math import gcd
import json
from .modular import need, solve_columns
from .guards import planes, triple
from .polynomials import check_row, resultant, eval_at

ROOT = Path(__file__).resolve().parents[1] / 'assets'


def load(name):
    return json.loads((ROOT / name).read_text())


def run():
    raw = json.loads((ROOT / 'nonlinear_comparisons.json').read_text())
    cases = {case['name']: case for case in raw}
    normalized = {}
    for name, case in cases.items():
        rows = []
        for row in case['rows']:
            check_row(case, row, case['y'])
            cs = row['coefficients']
            content = gcd(*map(abs, cs))
            odd = content // (content & -content)
            need(odd > 0 and odd % 2 == 1, 'only odd content removed for free')
            v = [c // odd for c in cs]
            T = F(row['cost'], odd)
            D = sum(c * case['y'] ** j for j, c in enumerate(v))
            need(
                D % case['Q'] ** case['N'] == 0,
                'full binary precision after odd division',
            )
            need(abs(D) < (case['y'] + 1) ** 2 * T, 'normalized full price')
            rows.append((v, T, odd))
        normalized[name] = rows
    counts = {}
    for filename in ('modular_lift.json', 'pencil_lift.json'):
        count = proper = proper_planes = control = 0
        for result in load(filename):
            case = cases[result['name']]
            rows = normalized[result['name']]
            for lift in result['lifts']:
                p = lift['prime']
                indices = lift['indices']
                combo = lift['combination']
                need(len(indices) == len(combo) <= 3, 'at most three lifted directions')
                need(lift['rank'] == len(indices), 'claimed image rank')
                basis = []
                for i in indices:
                    need(
                        solve_columns(basis, rows[i][0], p) is None,
                        'independent image directions',
                    )
                    basis.append(rows[i][0])
                need(all(abs(a) <= p // 2 for a in combo), 'centered coefficients')
                D = [
                    sum(a * rows[i][0][j] for a, i in zip(combo, indices))
                    for j in range(3)
                ]
                T = sum((abs(a) * rows[i][1] for a, i in zip(combo, indices)), F(0))
                need(
                    D == lift['D'] and T == F(lift['T']),
                    'complete combined dividend and cost',
                )
                need(
                    all(
                        sum(c * pow(x, j, p) for j, c in enumerate(D)) % p
                        for x in range(p)
                    ),
                    'root-free lifted polynomial',
                )
                actual = sum(c * case['y'] ** j for j, c in enumerate(D))
                need(
                    actual != 0 and actual % case['Q'] ** case['N'] == 0,
                    'one actual integer source',
                )
                need(abs(actual) < (case['y'] + 1) ** 2 * T, 'lifted inequality')
                need(
                    F(case['Q'] ** case['N'], T) == F(lift['price_squared']),
                    'reported price',
                )
                if filename == 'modular_lift.json':
                    need(
                        D[0] % p == 1 and D[1] % p == D[2] % p == 0,
                        'constant modular image',
                    )
                else:
                    no_constant = (
                        solve_columns([rows[i][0] for i in indices], [1, 0, 0], p)
                        is None
                    )
                    need(
                        no_constant == lift['constant_not_in_span'],
                        'proper-image classification',
                    )
                    proper += no_constant
                    proper_planes += no_constant and len(indices) == 2
                if case['P'] == 3:
                    need(
                        4 * T > case['Q'] ** case['N'],
                        'control lift cannot exclude its actual source',
                    )
                    control += 1
                count += 1
            if case['P'] == 3:
                for D, T, _ in rows:
                    if 4 * T < case['Q'] ** case['N']:
                        need(
                            sum(D) == 0, 'all affordable control rows share source one'
                        )
        counts[filename] = dict(
            lifts=count,
            proper_images=proper,
            proper_planes=proper_planes,
            control_lifts=control,
        )
        expected = (
            (185, 0, 0, 30) if filename == 'modular_lift.json' else (185, 93, 49, 30)
        )
        need(
            (count, proper, proper_planes, control) == expected,
            'complete modular lift coverage',
        )
    tuples = load('guard_tuples.json')
    need(
        [row['prime'] for row in tuples['planes']] == [3, 5, 7, 11, 13, 17, 19],
        'complete finite-field plane domain',
    )
    for row in tuples['planes']:
        need(
            row == json.loads(json.dumps(planes(row['prime']))),
            'exhaustive plane classification',
        )
    need(tuples['triple'] == triple(), 'same-original triple reproduced exactly')
    for result in tuples['tuples']:
        case = cases[result['name']]
        selected = [case['rows'][i] for i in result['chosen']]
        common = set.intersection(
            *(set(row['positive_integer_roots']) for row in selected)
        )
        need(
            len(selected) <= 3 and sorted(common) == result['common_roots'],
            'joint root set',
        )
        need(bool(not common) == result['guarded'], 'joint guard')
        T = max(row['cost'] for row in selected)
        need(T == result['T'], 'tuple pays maximum cost, not an added price')
        if not common:
            need(
                (case['y'] + 1) ** 2 * T > case['Q'] ** case['N'],
                'joint price on same source',
            )
    persistence = load('persistence.json')
    need(
        [(w['left_N'], w['right_N']) for w in persistence['target_witnesses']]
        == [(24, 32), (32, 40)],
        'successive-prefix pair domain',
    )
    need(
        [w['left_N'] for w in persistence['positive_control_witnesses']]
        == [48, 84, 128],
        'aligned control pair domain',
    )
    Y = persistence['target_original']
    lookup = {case['N']: case for case in persistence['target_cases']}
    for which, items in (
        ('target', persistence['target_witnesses']),
        ('control', persistence['positive_control_witnesses']),
    ):
        for w in items:
            cs = [
                lookup[N]
                if which == 'target'
                else cases['positive_integer_control_' + str(N)]
                for N in (w['left_N'], w['right_N'])
            ]
            dividends = [
                check_row(case, row, Y if which == 'target' else 1)
                for case, row in zip(cs, w['rows'])
            ]
            need(dividends == w['actual_dividends'], 'retained actual dividends')
            r = resultant(*(row['polynomial_in_XZ'] for row in w['rows']))
            need(
                r == w['resultant'] and r,
                'nonzero resultant rules out a common component',
            )
            order = next(i for i, c in enumerate(r) if c)
            need(
                order == w['order'] >= min(w['left_N'], w['right_N']),
                'exact zero order',
            )
            need(
                len(r) - 1 == w['degree'] <= 2 * (cs[0]['d'] + cs[1]['d']),
                'degree bound',
            )
            value = eval_at(r, F(cs[0]['Q'], cs[0]['P']))
            need(
                str(value) == w['rational_evaluation'], 'exact rational resultant value'
            )
            if which == 'control':
                need(
                    dividends == [0, 0] and value == 0,
                    'stable source root without common component',
                )
                need(
                    all(
                        4 * row['cost'] < case['Q'] ** case['N']
                        for case, row in zip(cs, w['rows'])
                    ),
                    'both aligned control rows are affordable',
                )
    print('exact lift replay', counts)
    print(
        'quadratic planes',
        sum(row['planes'] for row in tuples['planes']),
        'compatible triple price',
        tuples['triple']['price_squared'],
    )
    print(
        'coprime successive-prefix pairs',
        len(persistence['target_witnesses']),
        'affordable aligned control pairs',
        len(persistence['positive_control_witnesses']),
    )
