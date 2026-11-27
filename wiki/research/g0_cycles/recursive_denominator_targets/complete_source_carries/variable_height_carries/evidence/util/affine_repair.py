"""Charge the real size input for the four-value witness."""
from pathlib import Path
from fractions import Fraction as F
import json
HERE=Path(__file__).resolve().parents[1]
from replay import orbit,require


def run():
    row=json.loads((HERE/'assets'/'binary_pair_word.json').read_text())
    w=tuple(map(int,row['word']));xs=orbit(w);k=len(w)
    coeff={40:1,51:1,49:-1,266:-1}
    anchor=266
    end=max((j-anchor)%k for j in coeff)
    a,b=F(1),F(0)
    alpha=beta=F(0)
    for step in range(end+1):
        i=(anchor+step)%k
        alpha+=coeff.get(i,0)*a
        beta+=coeff.get(i,0)*b
        e=w[i]
        a=3*a/2**e
        b=(3*b+1)/2**e
    require(end==91 and alpha<0,'literal 91-row window and negative real slope')
    val=alpha*xs[anchor]+beta
    require(val==F(row['four_value']['value']),'full affine cancellation identity')
    lo,hi=sorted((-beta/alpha,(1-beta)/alpha))
    require(lo<xs[anchor]<hi,'strict actual real interval')
    require(113448<lo<hi<114700,'reported exact interval enclosure')
    require(hi<2**71,'fixed witness interval is below the qualified ordinary size floor')
    out=dict(anchor=anchor,length=end,alpha=str(alpha),beta=str(beta),source_anchor=str(xs[anchor]),
             value=str(val),positive_subunit_interval=[str(lo),str(hi)],
             interval_below_2_to_71=True)
    return out
