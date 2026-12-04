"""Exact source-word features and replay of the scoped ternary separator."""

from bisect import bisect_left
from functools import lru_cache
from itertools import product
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[6]
EVIDENCE = Path(__file__).resolve().parents[1]
ROW_PATH = 'wiki/theory/models_computation/L10953_correlated_joint_bank_certificates/evidence/assets/joint_rows.json'
PATTERNS = [''.join(ds) for k in range(1, 4) for ds in product('012', repeat=k)]
FEATURES = ([['constant']] + [['count', p] for p in PATTERNS]
            + [['ordered', p, q] for p in PATTERNS for q in PATTERNS])


def require(condition, detail):
    if not condition:
        raise ValueError(detail)


def image(n):
    a = 3 * n + 1
    return a // (a & -a)


def ternary(n):
    out = []
    while n:
        n, digit = divmod(n, 3)
        out.append(str(digit))
    return ''.join(out)


@lru_cache(None)
def features(n):
    if n == 1:
        return (0,) * len(FEATURES)
    require(n > 1, 'positive feature input')
    word = ternary(n)
    locations = [[i for i in range(len(word)) if word.startswith(p, i)]
                 for p in PATTERNS]
    pairs = tuple(sum(bisect_left(left, j) for j in right)
                  for left in locations for right in locations)
    return (1,) + tuple(map(len, locations)) + pairs


def certificate_check():
    data = json.loads((EVIDENCE / 'assets/certificate.json').read_text())
    require(data['rows_path'] == ROW_PATH, 'declared row domain')
    rows = json.loads((ROOT / ROW_PATH).read_text())
    require(data['features'] == FEATURES, 'complete ordered feature list')
    require(len(rows) == 1294 and len(FEATURES) == 1561, 'row and column domains')
    for i, row in enumerate(rows):
        n = row['source']
        require(row['margin'] > 0, f'positive row margin {i}')
        for _ in range(row['margin']):
            require(n > 1 and n % 2 == 1 and n % 3 != 0, f'ordinary source on row {i}')
            n = image(n)
        require(n == row['target'], f'literal endpoint on row {i}')
    dual = data['exact_dual']
    ids, weights = dual['support'], list(map(int, dual['weights']))
    require(ids == [337, 342, 345, 347, 350, 353, 359, 361, 376, 424, 457],
            'exact eleven-row witness')
    require(weights == [1] * 11, 'integer weights')
    prices = [0] * len(FEATURES)
    for i, weight in zip(ids, weights):
        row = rows[i]
        for j, (a, b) in enumerate(zip(features(row['source']), features(row['target']))):
            prices[j] += weight * (a - b)
    mass = sum(weight * rows[i]['margin'] for i, weight in zip(ids, weights))
    require(mass == 14 and str(mass) == dual['margin_mass'], 'positive margin mass')
    require(max(prices) == 0 and str(max(prices)) == dual['maximum_price'],
            'all exact column prices nonpositive')
    require(prices.count(0) == 1510 == dual['zero_prices'], 'exact zero-price count')
    return {'literal_rows': len(rows), 'dual_rows': len(ids), 'columns': len(prices),
            'margin_mass': mass, 'maximum_price': max(prices), 'zero_prices': prices.count(0)}


def steering_check():
    data = json.loads((EVIDENCE / 'assets/certificate.json').read_text())
    expected = []
    for length in (33, 65, 129):
        n = (3**length - 1) // 2
        require(n > 1 and n % 2 == 1 and n % 3 != 0, 'ordinary ternary source')
        require(ternary(n) == '1' * length, 'whole canonical ternary source')
        for t in (4, 8, 16):
            require(ternary(n % 3**t) == '1' * t, 'original low digits')
            require(ternary(3**t - 1) == '2' * t, 'required low target digits')
            width = 2
            changed_positions = sum(x != y for x, y in zip('1' * t, '2' * t))
            require(changed_positions == t, 'every low position must change')
            expected.append({'length': length, 't': t, 'width': width,
                             'minimum_edits_for_minus_one_mod_3t': (changed_positions + width - 1) // width})
    require(data['local_steering_test'] == expected, 'exact finite steering domain')
    return {'steering_cases': len(expected)}


def control_check():
    data = json.loads((EVIDENCE / 'assets/certificate.json').read_text())
    cycles = [(3, -1, [5, 7, 10]),
              (3, -1, [17, 25, 37, 55, 82, 41, 61, 91, 136, 68, 34]),
              (5, 1, [13, 33, 83, 208, 104, 52, 26]),
              (5, 1, [17, 43, 108, 54, 27, 68, 34])]
    records = []
    for a, c, cycle in cycles:
        for x, y in zip(cycle, cycle[1:] + cycle[:1]):
            require((x // 2 if x % 2 == 0 else (a * x + c) // 2) == y,
                    f'literal native edge {x}->{y}')
        records.append({'a': a, 'c': c, 'vertices': cycle,
                        'odd_margin': sum(x % 2 for x in cycle),
                        'telescoping_balance': sum(cycle[i] - cycle[(i + 1) % len(cycle)]
                                                   for i in range(len(cycle)))})
    require(records == data['controls'], 'complete retained native cycles')
    require([r['odd_margin'] for r in records] == [2, 7, 3, 3], 'positive odd margins')
    require(all(r['telescoping_balance'] == 0 for r in records), 'telescoping balances')
    return {'complete_controls': len(records), 'odd_margins': [2, 7, 3, 3]}
