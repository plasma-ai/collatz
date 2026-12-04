"""Exact original-atom prices of the flat part of the terminal rule.

These are prices of a specified singleton boundary reference. They are
not lower bounds for arbitrary signed or stopped terminal certificates.
"""
from fractions import Fraction as F
from pathlib import Path
import json
from exact_terminal import wt,T,check,bound_text,g1,g2
from paid_certificate import kind,BETA

def probe(E,h):
    K=E.bit_length()-1;y=E;o=0;plo=F(0);phi=F(0)
    for t in range(h):
        lo,hi=wt(o,t);plo+=lo;phi+=hi;o+=y&1;y=T(y)
    fl,fu=wt(o,h)
    if y==1:vl,vu=g1
    elif y==2:vl,vu=g2
    elif y<=1024:vl=vu=F(256)
    else:
        J=y.bit_length()-1;vl=vu=F(BETA[kind(y)]*(2**J+1))
    lo=(plo+fl*vl)/2**K;hi=(phi+fu*vu)/2**K
    if E==63728127 and h==275:
        check(y==8885169058 and o==178,'retained actual source boundary')
        check(lo>129,'specified flat singleton price exceeds residual budget')
    return {'E':E,'K':K,'source_class':kind(E),'cut':h,'state':y,'odd_count':o,
            'tail_price_interval':[str(vl),str(vu)],
            'original_normalized_full_price':bound_text(lo)+bound_text(hi),
            'flat_price_exceeds_own_class_budget':lo>BETA[kind(E)]}

if __name__=='__main__':
    data={'retained':[probe(E,h) for E,h in ((13,20),(20,20),(27,80),(31,80),
                       (63728127,275),(319804831,275))],
          'moving_all_odd':[probe(2**(K+1)-1,K+1) for K in (4,10,20,40)]}
    (Path(__file__).resolve().parent.parent/'output'/'retained_atom_prices.json').write_text(json.dumps(data,indent=2)+'\n')
    print(json.dumps(data,indent=2))
