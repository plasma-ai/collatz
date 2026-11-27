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

def generic_minus(h, eps, m):
    first = fmpz_poly([-2**sum(eps)]+[0]*(len(eps)-2)+[m])
    return generic_core(first.resultant(polynomial(h, eps)), m)


def paired_checks():
    asset=json.loads(ASSET.read_text())
    saved={}
    # Principal examples test the opposite anchors without an unproved reduction.
    for row in asset['principal']:
        result = inspect(row['word'])
        require(result['entry_pair'] < result['D']
                and result['stable_pair'] < result['D'], 'six principal paired certificates')
    result = inspect(asset['surplus_word'])
    require(result['entry_pair'] < result['D']
            and result['stable_pair'] < result['D'], 'nineteen-state surplus paired certificate')
    result = inspect([1,2,2,1,2,2,1,1,3])
    require((result['D'],result['g'],result['stable_pair']) == (13085,5,25),
            'stable paired divisor need not equal the true divisor')
    # The degree K-1 anchor is checked by an explicit integer determinant.
    w,eps,f=normalize(asset['principal'][3]['word'])
    k,Q=len(w),2**sum(w)
    X=fmpz_poly([0,1])
    Fminus=3*X**(k-1)-Q
    Fplus=X**(k+1)-3*Q
    require(3*Fplus-X**2*Fminus==Q*(X**2-9),'opposite-anchor identity')
    P=polynomial(f,eps)
    H=X**12-1024*X**6+1048576
    require((X**k-Q)%H==0 and P%H==0 and int(H(3))==833521,
            'actual common cyclic zero relation and its full closure content')
    exact=sylvester_resultant(Fminus,P)
    require(exact==int(Fminus.resultant(P)),'opposite anchor Sylvester determinant')
    require(core(exact)==1840314365751961164758355887159,'36-state lower anchor')
    require(gcd(core(exact),core(norm(f,eps,added=True)))==833521,'36-state one-entry repair')
    saved['thirty_six']=dict(word=w,D=Q-3**k,minus=core(exact),paired=833521,
                           common_factor=str(H),cofactor=str(P//H))

    # Fourfold canonicalization is sharp even for a primitive minimum-three unit word.
    w,eps,f=normalize([1,2,2])
    d,ns=numerators(w)
    base=forced_source([1]*len(w),eps)[2]
    upper=forced_source([2**e-1 for e in eps],eps)[2]
    require(all(b<=3*a for a,b in zip(base,upper)),'inverse-positive upper bound')
    states=[]
    for scale in (1,2,3,4):
        h,u=stabilize([scale*z for z in f],eps)
        full,v=stabilize([scale*z+d for z in f],eps)
        states.append(dict(scale=scale,h=h,canonical=full,already_canonical=h==full))
    require(not states[1]['already_canonical'] and states[2]['already_canonical']
            and states[3]['already_canonical'],'sharp one-versus-two dyadic steps')
    small = forced_source(states[1]['h'], eps)[2]
    large = forced_source(states[1]['canonical'], eps)[2]
    require([b-a for a,b in zip(small,large)] == [5,4,3],
            'exact larger representative in the one-doubling coset')
    saved['burnin']=dict(word=w,f=f,D=d,minimum=str(Fraction(min(ns),d)),states=states)

    # A genuinely nonintegral stable source refutes the stable-box H2 relaxation.
    eps=balanced(8,13)
    h=[1,3,1,2,0,0,3,1]
    d,n,x=forced_source(h,eps)
    require(all(0 <= a < 2**e for a,e in zip(h,eps))
            and min(x)==Fraction(78,7) and max(x)==Fraction(143,7),
            'stable counterexample satisfies its complete height domain')
    h1,v=stabilize([2*z for z in h],eps)
    h2,u=stabilize([2*z for z in h1],eps)
    cert=gcd(core(norm(h,eps)),core(norm(h,eps,added=True)),
             core(norm(h1,eps)),core(norm(h1,eps,added=True)))
    require(d==1631 and gcd(d,n)==233 and cert==d,'noninteger stable counterexample')
    require(gcd(cert,core(norm(h2,eps)),core(norm(h2,eps,added=True)))==233,
            'third observation repairs the relaxed witness')
    require(stabilize([2*z for z in h2],eps)[0]==h,'exact period-three stable orbit')
    saved['stable_counterexample']=dict(eps=eps,h=h,h1=h1,h2=h2,odometer=v,
           D=d,g=gcd(d,n),C2=cert,values=list(map(str,x)))
    unit_count=0
    for cuts in combinations(range(1,13),7):
        s=(0,)+cuts+(13,)
        word=tuple(s[i+1]-s[i] for i in range(8))
        if any(word[j:]+word[:j]<=word for j in range(1,8)):
            continue
        dd,nn=numerators(word)
        if min(nn)<3*dd:
            continue
        unit_count+=1
        require(dd//gcd(dd,nn[0])!=7,'stable counterexample is not a unit entry in this cell')
    require(unit_count==99,'complete eight-state primitive cell')
    saved['stable_counterexample']['unit_necklaces_excluded_as_entries']=unit_count

    # Positive powers alone, without the minimum-discrepancy root, do not suffice.
    eps=balanced(3,5)
    unrooted=[2,2,1]
    pair=gcd(core(norm(unrooted,eps,added=True)),minus(unrooted,eps))
    dd,nn,xx=forced_source(unrooted,eps)
    require(pair==25>dd==5 and gcd(dd,nn)==1,'unrooted power-of-two counterexample')
    q=[1,1,0]
    ee=[eps[i]+q[(i+1)%3]-q[i] for i in range(3)]
    rr=inspect(ee)
    require(rr['entry_pair']==1,'normalization repairs the unrooted example')
    require(forced_source([1]*3,ee)[2] == list(map(Fraction,['29/5','23/5','37/5'])),
            'literal unrooted unit cycle')
    saved['unrooted_counterexample']=dict(eps=eps,f=unrooted,word=ee,D=dd,
          g=gcd(dd,nn),pair=pair,normalized_pair=rr['entry_pair'])

    # Two norms can share a prime through different roots even on an actual unit word.
    word=[1,1,2,1,3,2]
    r=inspect(word)
    w,eps,f=normalize(word)
    P=polynomial(f,eps)
    p=19;k=len(w);Q=2**sum(w)
    pp=nmod_poly([int(z) for z in P],p)
    fp=nmod_poly([-3*Q]+[0]*k+[1],p)
    fm=nmod_poly([-Q]+[0]*(k-2)+[3],p)
    gp,gm=pp.gcd(fp),pp.gcd(fm)
    require(r['g']==1 and r['entry_pair']==19 and r['stable_pair']==1,'opposite-anchor alias')
    require(gp==nmod_poly([4,1],p) and gm==nmod_poly([11,1],p)
            and gp.gcd(gm)==nmod_poly([1],p),'unrelated residue roots 15 and 8')
    saved['different_roots']=dict(**r,normalized=w,P=str(P),prime=p,
            plus_gcd=str(gp),minus_gcd=str(gm))

    # Repeated (3,1,1) sources defeat the pair bound exactly every six blocks.
    repeated=[]
    for copies in (6,12,18):
        r=inspect([3,1,1]*copies)
        require(5*r['g']==r['D'] and 5*r['entry_pair']==49*r['D'],
                'exact repeated-word obstruction')
        repeated.append(dict(copies=copies,D=r['D'],g=r['g'],C=r['entry_pair']))
    saved['repeated_family']=repeated

    # A controlled unit perturbation changes the true closure content, not just a norm.
    perturbations=[]
    for blocks in (6,12,18,24):
        for positions in ((0,),(0,1),(0,2),(0,1,3)):
            word=sum(([2,2,1] if i in positions else [3,1,1] for i in range(blocks)),[])
            d,ns=numerators(word)
            H=sum(32**j*27**(blocks-1-j) for j in positions)
            require(5*ns[0]==49*d-60*H,'literal binary block closure identity')
            left,right=min(positions),max(positions)
            compressed=sum(32**(j-left)*27**(right-j) for j in positions)
            g=gcd(d,ns[0])
            require((5*compressed)%g==0,'complete true divisor bound')
            perturbations.append(dict(blocks=blocks,positions=positions,D=d,g=g,
                    divisor_bound=5*compressed,strict=5*compressed<d))
    saved['perturbations']=perturbations

    controls=asset['controls']+[
        dict(name='offset47',word=[1,1,1,4],m=3,c=47),
        dict(name='offset125',word=asset['surplus_word'],m=3,c=125)]
    saved['controls']=[]
    for control in controls:
        e,m,c=control['word'],control['m'],control['c']
        d,n,ys=forced_source([c]*len(e),e,m)
        require(all(y>0 and y.denominator==1 and y.numerator%2 for y in ys),
                'same connected literal integer control')
        rec=dict(name=control['name'],m=m,c=c,D=d,values=list(map(int,ys)))
        if d>0 and c>0:
            w,ee,ff=normalize(e)
            forcing=[c*z for z in ff]
            h=generic_stabilize(forcing,ee,m)
            pair=gcd(generic_norm(forcing,ee,m,True),generic_minus(forcing,ee,m),
                     generic_norm(h,ee,m,True),generic_minus(h,ee,m),generic_norm(h,ee,m,False))
            require(pair>=d and pair%d==0,'opposite anchors preserve every physical closure power')
            rec['certificate']=pair
        else:
            rec['outside']='positive forcing and dissipation hypotheses fail'
        saved['controls'].append(rec)
    return saved
