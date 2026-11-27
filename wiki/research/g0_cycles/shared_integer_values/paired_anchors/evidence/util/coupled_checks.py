"""Author checks of exact witnesses; all guards survive Python optimization."""

import json
from fractions import Fraction
from itertools import combinations
from math import gcd
from pathlib import Path

from flint import fmpz_poly, nmod_poly

from .arithmetic import (
    balanced, core, forced_source, generic_core, generic_norm,
    generic_stabilize, inspect, minus, norm, normalize, numerators,
    polynomial, require, stabilize, sylvester_resultant,
)

ASSET = (Path(__file__).resolve().parents[3] / 'cyclic_norms' / 'evidence'
         / 'assets' / 'witnesses.json')

def coupled_checks():
    asset=json.loads(ASSET.read_text())
    row=asset['principal'][3]
    w,eps,f=normalize(row['word'])
    h0,_=stabilize(f,eps)
    h1,v=stabilize([2*x for x in h0],eps)
    h2,_=stabilize([2*x for x in h1],eps)
    h3,_=stabilize([2*x for x in h2],eps)
    require(h0==f,'36-state entry is already stable')
    old_neutral=[core(norm(h,eps)) for h in (h0,h1,h2,h3)]
    require(old_neutral==[0,0,0,3041642001535276658155],
            'exact first failure of the neutral-only prefix')
    k,Q=len(w),2**sum(w)
    D=Q-3**k
    X=fmpz_poly([0,1])
    Fplus=X**(k+1)-3*Q
    P0,P1,Pv=polynomial(h0,eps),polynomial(h1,eps),polynomial(v,eps)
    require(X*(P1-2*P0)+(X-3)*(X*Pv+v[0]*Q)==v[0]*Fplus,
            'exact coupled-odometer polynomial identity')
    require(int(P1(3))==2*int(P0(3))-v[0]*D,'same-source phase-zero identity')
    anchors=[]
    for h in (f,h0,h1):
        p=polynomial(h,eps)
        direct=sylvester_resultant(Fplus,p)
        library=int(Fplus.resultant(p))
        require(direct==library,'Sylvester determinant versus polynomial resultant')
        anchors.append(core(direct))
    repaired=gcd(*anchors,core(norm(h0,eps)),core(norm(h1,eps)))
    require(repaired==833521<D,'36-state repair')
    verify=dict(word=w,eps=eps,h0=h0,h1=h1,odometer=v,D=D,
                old_neutral=old_neutral,
                anchors=anchors,repaired=repaired,controls=[])
    controls=asset['controls']+[
        dict(name='offset47',word=[1,1,1,4],m=3,c=47,values=[65,121,205,331]),
        dict(name='offset125',word=asset['surplus_word'],m=3,c=125),
    ]
    for control in controls:
        e,m,c=control['word'],control['m'],control['c']
        ss=n=0
        for a in e:
            n=m*n+2**ss
            ss+=a
        dd=2**ss-m**len(e)
        val=Fraction(c*n,dd)
        values=[]
        for a in e:
            require(val>0 and val.denominator==1 and val.numerator%2==1,'literal odd integer control')
            values.append(int(val))
            val=(m*val+c)/2**a
        require(val==values[0],'literal control closure')
        if 'values' in control:
            require(values==control['values'],'retained control states')
        rec=dict(name=control['name'],m=m,c=c,D=dd,values=values)
        if dd>0 and c>0:
            _,ee,base=normalize(e)
            forcing=[c*x for x in base]
            h=generic_stabilize(forcing,ee,m)
            joint=generic_norm(forcing,ee,m,True)
            for _ in range(2):
                joint=gcd(joint,generic_norm(h,ee,m,False),generic_norm(h,ee,m,True))
                h=generic_stabilize([2*x for x in h],ee,m)
            require(joint>=dd and joint%dd==0,'physical scale complete D-divisibility')
            rec['coupled_certificate']=joint
        else:
            rec['excluded_from_stabilization']='negative D and forcing; positive dissipation is absent'
        verify['controls'].append(rec)
    transient=[27,41,31,47,71,107,161,121,91,137,103,155,233,175,263,395,593]
    exps=[]
    for a,b in zip(transient,transient[1:]):
        ratio=(3*a+1)//b
        require(3*a+1==ratio*b and ratio>1 and ratio&(ratio-1)==0,'transient literal edge')
        exps.append(ratio.bit_length()-1)
    require(transient[-1]!=transient[0],'transient does not close')
    verify['transient']=dict(values=transient,exponents=exps,closed=False)
    positions={5,6,12,18,24,25}
    cyclotomic=X**8+X**7-X**5-X**4-X**3+X+1
    vanishing=sum((X**i for i in positions),fmpz_poly())
    quotient,remainder=divmod(vanishing,cyclotomic)
    require(not remainder,'exact positive vanishing sum at order 30')
    for order in (2,3,5):
        for a in range(30):
            require(not all((a+j*(30//order))%30 in positions for j in range(order)),
                    'no positive regular polygon decomposition')
    verify['nonpolygon_sum']=dict(order=30,support=sorted(positions),
                                 quotient=str(quotient))
    swap_word=[2,2,2,1,1,2,2,1,2,2,1,2,1,2,1,1,2]
    swap_d,swap_ns=numerators(swap_word)
    swap_core=core(norm([1]*len(swap_word),swap_word))
    require(swap_core==8885731>swap_d==5077565 and min(swap_ns)>3*swap_d,
            'three-defect size bound remains refuted')
    verify['three_swap_counterexample']=dict(word=swap_word,D=swap_d,
                minimum_numerator=min(swap_ns),neutral_core=swap_core)
    return verify
