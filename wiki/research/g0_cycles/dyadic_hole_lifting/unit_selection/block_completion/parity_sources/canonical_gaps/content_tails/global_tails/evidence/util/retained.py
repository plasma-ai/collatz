"""Check height-amplitude inequalities on every retained gap and its support cuts."""
import gc
import json
from collections import Counter

from gmpy2 import mpz

from window_probe import ROOT, OUTPUT, need, strip, val
from response import Source
from survival import check_bounds

PATH = ROOT/'wiki/research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/canonical_gaps/content_tails/evidence/assets/recipes.json'


def main():
    results = []
    for case in json.loads(PATH.read_text()):
        src = Source(case['K'], case['input'], keep_labels=range(60))
        counts = Counter()
        coins = Counter()
        for recipe in case['recipes']:
            rows = []
            for name, branch in zip(('first', 'second'), recipe['branches']):
                labs = [t for t, c in recipe[name]]
                if len(labs) == 2:
                    spare = next(t for t in range(60) if t not in labs and src.h[t] != src.h[labs[0]])
                    labs.append(spare)
                row = src.form(labs)
                need((val(row[2], 2), val(row[2], 3)) == tuple(branch), 'retained actual branch')
                original = dict(recipe[name])
                actual = dict(row[1])
                need(actual == original or actual == {t: -c for t, c in original.items()},
                     'retained original canonical membership')
                rows.append(row)
            need(0 < abs(rows[0][0]-rows[1][0]) < 2*src.D, 'retained distinct close norms')
            check_bounds(src, *rows)
            profile = src.profile(*rows)[0]
            counts['gaps'] += 1
            counts['cuts'] += len({t for row in rows for t, c in row[1]})-1
            coins[profile['response_coins']] += 1
        results.append(dict(K=case['K'], input=case['input'], counts=dict(counts),
                            response_coins=dict(sorted(coins.items()))))
        print(json.dumps(results[-1]), flush=True)
        src.P.cache_clear()
        del src
        gc.collect()
    need(sum(r['counts']['gaps'] for r in results) == 1691, 'all 1691 retained gaps')
    need(sum(r['counts']['cuts'] for r in results) == 8076, 'all 8076 inherited support cuts represented')
    (OUTPUT/'retained.json').write_text(json.dumps(results, indent=1))


if __name__ == '__main__':
    main()
