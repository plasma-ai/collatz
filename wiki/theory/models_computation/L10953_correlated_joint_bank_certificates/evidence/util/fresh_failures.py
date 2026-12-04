"""Recompute all fresh failures of the fixed 264-term integer function."""
from collections import Counter
from fractions import Fraction
from functools import lru_cache
import json
import math
from replay import D, S, raw
from validation import require


def main():
    data = json.loads((D / 'branching_GE_units.json').read_text())
    rows = json.loads((D / 'joint_rows.json').read_text())
    expected = json.loads((D / 'branching_GE_units_failures.json').read_text())
    pool = [tuple(nm) for nm in data['pool']]
    cert = data['primal']
    weights = list(map(int, cert['weights']))
    divisor = math.gcd(*weights)
    pairs = list(zip(cert['features'], (w // divisor for w in weights)))
    @lru_cache(None)
    def value(n):
        return sum(w * raw(n, pool[nm[0]]) * (1 if len(nm) == 1 else raw(S(n), pool[nm[1]])) for nm, w in pairs)
    ratio = min(Fraction(value(r['source']) - value(r['target']), r['margin']) for r in data['rows'])
    require(ratio > 0 and str(ratio) == expected['minimum_margin_ratio'], 'exact calibration margin')
    known = {r['source'] for r in data['rows']}
    tests = rows[405:] + [dict(kind='fresh_unit', source=n, target=S(n), margin=1) for n in range(3, 4096, 2) if n % 3 and n not in known]
    failed = []
    for row in tests:
        drop = value(row['source']) - value(row['target'])
        if drop <= 0:
            failed.append({**row, 'drop': str(drop)})
    counts = Counter(row['kind'] for row in failed)
    require(len(tests) == 2187 and len(failed) == 1049, 'full fresh-test domain and failures')
    require(counts == {'swap': 458, 'fresh_unit': 591}, 'failure partition')
    require(failed[:8] == expected['first_failures'], 'exact retained counterexample drops')
    print('264-term function: 458 swap and 591 fresh-unit failures; first edge 425 -> 319', flush=True)


if __name__ == '__main__':
    main()
