"""Exact denominator comparisons and complete finite-cell leastness reconciliation."""
from checks import require
import json
import sys
from fractions import Fraction as F
from math import comb, gcd
from pathlib import Path
from sympy import divisors, mobius
from common import HERE

def readlines(name):
    return [json.loads(line) for line in (HERE / name).read_text().splitlines()]

def values(e):
    D = 2 ** sum(e) - 3 ** len(e)
    x = 0
    power = 1
    for a in e:
        x = 3 * x + power
        power *= 2 ** a
    xs = []
    cur = x
    for a in e:
        xs.append(cur)
        require((3 * cur + D) % 2 ** a == 0, '(3 * cur + D) % 2 ** a == 0')
        cur = (3 * cur + D) // 2 ** a
    require(cur == x, 'cur == x')
    return (xs, D)

def prepare(cells):
    allr = []
    for cell in cells:
        k, a = (cell['K'], cell['A'])
        want = sum((int(mobius(d)) * comb(a // d - 1, k // d - 1) for d in divisors(gcd(k, a)))) // k
        require(want == cell['primitive_necklaces'], "want == cell['primitive_necklaces']")
        for r in cell['records']:
            xs, D = values(r['minmax_word'])
            require(max(xs) == r['minmax_numerator'] and D == cell['D'], "max(xs) == r['minmax_numerator'] and D == cell['D']")
            require(D // gcd(D, xs[0]) == r['d'], "D // gcd(D, xs[0]) == r['d']")
            ys, _ = values(r['maxmin_word'])
            require(min(ys) == r['maxmin_numerator'], "min(ys) == r['maxmin_numerator']")
            allr.append(dict(r, K=k, A=a, D=D, rank=(k, F(max(xs), D))))
    possible = []
    for r in allr:
        if any((s['rank'] < r['rank'] and r['d'] % s['d'] == 0 for s in allr)):
            continue
        possible.append({k: v for k, v in r.items() if k != 'rank'})
    (HERE / 'least_candidates.json').write_text(json.dumps(possible, indent=2) + '\n')
    (HERE / 'outside_input.txt').write_text(''.join((f"{r['K']} {r['d']} {r['minmax_numerator'] // (r['D'] // r['d'])}\n" for r in possible)))
    return possible

def summarize(cells):
    candidates = json.loads((HERE / 'least_candidates.json').read_text())
    outs = readlines('outside.jsonl')
    require(len(candidates) == len(outs) == 73, 'len(candidates) == len(outs) == 73')
    least = []
    for c, o in zip(candidates, outs):
        require((c['K'], c['d']) == (o['K'], o['d']), "(c['K'], c['d']) == (o['K'], o['d'])")
        if o['lower']:
            ns, D = values(o['target_word'])
            zs = [F(c['d'] * x, D) for x in ns]
            require(all((x.denominator == 1 for x in zs)), 'all((x.denominator == 1 for x in zs))')
            require((o['target_period'], max(zs)) < (c['K'], o['maximum']), "(o['target_period'], max(zs)) < (c['K'], o['maximum'])")
            continue
        xs, D = values(c['minmax_word'])
        c.update(min_numerator=min(xs), normalized_minimum=str(F(min(xs), D)), normalized_maximum=str(F(max(xs), D)))
        least.append(c)
    rows = []
    for cell in cells:
        top = max(cell['records'], key=lambda r: r['maxmin_numerator'])
        local = [r for r in least if (r['K'], r['A']) == (cell['K'], cell['A'])]
        best = max(local, key=lambda r: r['min_numerator']) if local else None
        rows.append(dict(K=cell['K'], A=cell['A'], D=cell['D'], top_all=str(F(top['maxmin_numerator'], cell['D'])), top_word=top['maxmin_word'], top_d=top['d'], least_top=best, top_attained=best is not None and best['min_numerator'] == top['maxmin_numerator']))
    out = dict(enumerated_cells=len(cells), primitive_necklaces=sum((c['primitive_necklaces'] for c in cells)), candidate_count=len(candidates), outside_removals=sum((o['lower'] for o in outs)), least_count=len(least), cells_with_least=sum((bool(r['least_top']) for r in rows)), top_attained=sum((r['top_attained'] for r in rows)), rows=rows)
    require((out['enumerated_cells'], out['primitive_necklaces'], out['outside_removals'], out['least_count'], out['cells_with_least'], out['top_attained']) == (36, 1955670, 29, 44, 33, 12), "(out['enumerated_cells'], out['primitive_necklaces'], out['outside_removals'], out['least_count'], out['cells_with_least'], out['top_attained']) == (36, 1955670, 29, 44, 33, 12)")
    (HERE / 'least_summary.json').write_text(json.dumps(out, indent=2) + '\n')
    print({k: v for k, v in out.items() if k != 'rows'})
if __name__ == '__main__':
    cells = readlines('cells.jsonl')
    if sys.argv[1] == 'prepare':
        rows = prepare(cells)
        print(dict(candidates=len(rows), sum_denominators=sum((r['d'] for r in rows))))
    elif sys.argv[1] == 'summarize':
        summarize(cells)
    else:
        raise ValueError(sys.argv[1])
