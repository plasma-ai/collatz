"""Check exact bank-free witnesses; no minimum or exhaustive scan is asserted."""
from fractions import Fraction
from itertools import combinations
from pathlib import Path
from math import gcd, prod
import json
from checks import require, OUT
from skeleton_checks import calculate, out, v2

HERE = Path(__file__).resolve().parent


def main():
    rows = json.loads((HERE.parent / 'assets/skeleton_witnesses.json').read_text())
    require(len(rows) == 8, 'eight retained bounded-search witnesses')
    results = []
    for row in rows:
        n1,s1,n2,s2 = row['cuts']
        n,s = n1+n2,s1+s2
        ns,ss = ([0,n],[0,s]) if row['B'] == 1 else ([0,n1,n],[0,s1,s])
        aa = row['A']
        q = [(aa[i+1] << (ns[i+1]-ns[i]))-3**(ss[i+1]-ss[i])*aa[i]
             for i in range(len(aa)-1)]
        require(q == row['Q'], 'exact retained residuals')
        result = calculate(ns,ss,aa)
        require(result['primitive'] == row['primitive'], 'exact primitive witness')
        ys = result['primitive']
        require(all(sum(ys[i] for i in ids) != 0 for size in range(1,len(ys))
                    for ids in combinations(range(len(ys)),size)), 'no proper zero subsum')
        require(result['H'] <= (1 << n)*3**(2*n), 'exact former logarithmic height bound')
        results.append(dict(case=row['case'], B=row['B'], V=result['V'], H=result['H']))
    require([r['V'] for r in results if r['B'] == 2] == ['2','4','10','46','10'],
            'the five displayed bank-free witness prices')
    (OUT / 'skeleton_witnesses.json').write_text(json.dumps(results, indent=2)+'\n')
    print(json.dumps(results, indent=2))


if __name__ == '__main__':
    main()
