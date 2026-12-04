"""Exact multiplicative-circle coverage and dyadic oscillation bounds.

This is an elementary finite-prefix bound; no Diophantine theorem is imported.
"""
from checks import require
from bisect import insort
from fractions import Fraction as F
import json
from pathlib import Path
from signed_tests import rational


def coverage(m,n):
    levels=sorted(F(m**j,2**((m**j).bit_length()-1)) for j in range(n+1))
    require(len(set(levels))==n+1, 'len(set(levels))==n+1')
    gaps=[b/a for a,b in zip(levels,levels[1:])]+[2*levels[0]/levels[-1]]
    return max(gaps)


def main():
    u=F(3076,3075)
    rows=[]
    best=(F(0),None)
    for n in range(1,161):
        gap=coverage(3,n)
        lower=2/(gap*u**n)
        if lower>best[0]:
            best=(lower,n)
            rows.append({'n':n, 'largest_gap_ratio':str(gap),
                         'spread_lower_diagnostic':float(lower)})
    bound,n=best
    # A short rational conclusion, checked by an integer comparison.
    require(bound>F(97,50), 'bound>F(97,50)')
    fixtures=[('terminal',[4],3,1),('rational19_5',[2,2,8],3,1),
              ('rational5_7',[2,8],3,1),('plus5_13',[2,2,32],5,1),
              ('plus5_17',[2,8,8],5,1),('minus3_1',[2],3,-1),
              ('minus3_5',[2,4],3,-1),('minus3_17',[2,2,2,4,2,2,16],3,-1)]
    controls=[]
    for name,q,m,c in fixtures:
        xs=rational(q,m,c)
        ratio=max(xs)/min(xs)
        drift=(1+F(1,m)/min(xs)) if c==1 else 1/(1-F(1,m)/min(xs))
        b=2/(coverage(m,n)*drift**n)
        require(ratio>=b, 'ratio>=b')
        controls.append({'name':name,'spread':str(ratio),'bound_diagnostic':float(b)})
    word=[(i+1)*485//306-i*485//306 for i in range(306)]
    xs=rational([2**a for a in word])
    drift=1+F(1,3)/min(xs)
    require(max(xs)/min(xs)>=2/(coverage(3,n)*drift**n), 'max(xs)/min(xs)>=2/(coverage(3,n)*drift**n)')
    data={'improving_bounds':rows,'best_n':n,
          'bound_numerator':str(bound.numerator),'bound_denominator':str(bound.denominator),
          'certified_greater_than':'97/50', 'controls':controls,
          'balanced306':'passes exactly',
          'threshold10':'not a dyadic word: no application of this bound'}
    (Path(__file__).resolve().parents[1] / 'output' / 'phase_cover.json').write_text(json.dumps(data,indent=2)+'\n')
    print(json.dumps(data,indent=2))


if __name__=='__main__':
    main()
