"""Actual stretch code versus arbitrary tolls, with the pd suffix constraint.

This is a complete finite code census. It tests necessary local pd
conditions, not an infinite pd classification or pointwise exclusion.
"""
from checks import require, OUT, BASE, ROOT
from itertools import product
from pathlib import Path
import json
from phase_tests import toll, val2

HERE = Path(__file__).resolve().parent


def words(g):
    ws = [(0,)] if g == 1 else ((0,)+w+(0,) for w in product((0,1),repeat=g-2))
    for w in ws:
        d = 0
        top = 0
        for t in range(g-1,-1,-1):
            d = d+1 if w[t] else 0
            top = max(top, 3*d-2*t)
        a,o = toll(w)
        yield w,a,o,top


def main():
    cache = {g:list(words(g)) for g in range(1,17)}
    rows = []
    for k in (8,10,12,16,20,24,28):
        mod = 1 << (k+1)
        for d0 in sorted({2,5,11,k-1}):
            codes = {}
            considered = 0
            for g in range(1,(3*k-1)//5+1):
                dn = k-g
                q = 3*dn-2*g
                if q > 5*d0:
                    continue
                for w,a,o,top in cache[g]:
                    considered += 1
                    if top >= q:
                        continue
                    # Exact odd terminal bank, not divisibility alone.
                    m = (((1 << k)-a)*pow(3,-d0-o,mod)) % mod
                    require(m & 1, 'm & 1')
                    require(m not in codes, 'm not in codes')
                    mn,rem = divmod(3**(d0+o)*m+a,1<<k)
                    require(rem == 0 and mn & 1, 'rem == 0 and mn & 1')
                    # Direct shortcut iteration verifies the specified word.
                    x = 3**d0*m-1
                    for bit in w:
                        require(x & 1 == bit, 'x & 1 == bit')
                        x = (3*x+1)//2 if bit else x//2
                    require(val2(x+1) == dn, 'val2(x + 1) == dn')
                    require((x+1)>>dn == mn, 'x + 1 >> dn == mn')
                    codes[m] = dict(G=g,Q=q,dn=dn,A=a,o=o,word=''.join(map(str,w)))
            if codes:
                m = min(codes)
                row = dict(K=k,d0=d0,codes=len(codes),considered=considered,
                    density_numerator=len(codes),density_denominator=mod,
                    M_min=m,witness=codes[m])
                rows.append(row)
                print(json.dumps(row),flush=True)
    (OUT / 'residue_tests.json').write_text(json.dumps(rows,indent=2)+'\n')


if __name__ == '__main__':
    main()
