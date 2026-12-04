"""Integer replay of selected-bank certificates, without search or LP imports."""
from replay import D, raw, S, literal_rows
from functools import lru_cache
from fractions import Fraction
from collections import Counter
import json
import flint

def main():
    rows = json.loads((D / 'joint_rows.json').read_text())
    literal_rows(rows)
    results = []
    for height in (30, 36, 42, 80):
        data = json.loads((D / f'selected_{height}.json').read_text())
        pool = [tuple(x) for x in data['pool']]
        names = data['features']

        def feature(n, nm):
            return raw(n, pool[nm[0]]) * (1 if len(nm) == 1 else raw(S(n), pool[nm[1]]))
        for record in data['certificates']:
            dual = record.get('exact_selected_dual')
            if not dual:
                continue
            endpoint = Counter()
            mass = 0
            for local, weight in zip(dual['support'], map(int, dual['weights'])):
                if not weight >= 0:
                    raise ValueError('Exact obligation failed: weight >= 0')
                row = rows[data['active_indices'][local]]
                endpoint[row['source']] += weight
                endpoint[row['target']] -= weight
                mass += weight * row['margin']
            if not mass > 0:
                raise ValueError('Exact obligation failed: mass > 0')
            endpoint = {n: w for n, w in endpoint.items() if w}
            prices = [sum((w * feature(n, nm) for n, w in endpoint.items())) for nm in names[:record['columns']]]
            if not (max(prices) <= 0 and str(max(prices)) == dual['maximum_price']):
                raise ValueError("Exact obligation failed: max(prices) <= 0 and str(max(prices)) == dual['maximum_price']")
            if not sum((v == 0 for v in prices)) == dual['zero_prices']:
                raise ValueError("Exact obligation failed: sum((v == 0 for v in prices)) == dual['zero_prices']")
            ends = list(endpoint)
            size = len(pool)
            left = flint.fmpz_mat(size, len(ends), [raw(n, pool[a]) * endpoint[n] for a in range(size) for n in ends])
            right = flint.fmpz_mat(len(ends), size, [raw(S(n), pool[b]) for n in ends for b in range(size)])
            allprices = left * right
            escapes = [(a, b) for a in range(size) for b in range(size) if allprices[a, b] > 0]
            if not len(escapes) == record['exact_full_escapes']:
                raise ValueError("Exact obligation failed: len(escapes) == record['exact_full_escapes']")
            a, b = escapes[0]
            result = {'kind': 'selected_dual', 'height': height, 'support': len(dual['support']), 'columns': record['columns'], 'full_product_escapes': len(escapes), 'first_escape': [a, b], 'first_escape_price': str(allprices[a, b])}
            results.append(result)
            print({k: v for k, v in result.items() if k != 'first_escape_price'}, flush=True)
        pp = data.get('active_primal')
        if pp:
            pairs = list(zip(pp['features'], map(int, pp['weights'])))
            if not all((w >= 0 for _, w in pairs)):
                raise ValueError('Exact obligation failed: all((w >= 0 for _, w in pairs))')

            @lru_cache(None)
            def value(n):
                return sum((w * feature(n, nm) for nm, w in pairs))
            drops = [value(row['source']) - value(row['target']) for row in rows]
            active = pp['active_indices']
            if not min((drops[i] for i in active)) > 0:
                raise ValueError('Exact obligation failed: min((drops[i] for i in active)) > 0')
            ratio = min((Fraction(drops[i], rows[i]['margin']) for i in active))
            if not str(ratio) == pp['minimum_margin_ratio']:
                raise ValueError("Exact obligation failed: str(ratio) == pp['minimum_margin_ratio']")
            failed = [i for i, v in enumerate(drops) if v <= 0]
            if not failed == pp['full_failed']:
                raise ValueError("Exact obligation failed: failed == pp['full_failed']")
            result = {'kind': 'partial_primal', 'height': height, 'active_rows': len(active), 'terms': len(pairs), 'full_failed_rows': len(failed), 'first_failure': {**rows[failed[0]], 'drop': str(drops[failed[0]])}}
            results.append(result)
            print({k: v for k, v in result.items() if k != 'first_failure'}, flush=True)
if __name__ == '__main__':
    main()
