"""Complete fixed-cut rational-circle optimization with exact exclusion bounds.

All positive coprime p,q are covered, not just a parameter box. The complete
content divides the gcd of three 2x2 minors. Binary valuation strata bound
the raw source precision. A known feasible ratio then supplies a finite
ellipse in each stratum containing every possible improvement. Bounds and
comparisons are rational/integer; floats only label the final gain.
"""

from fractions import Fraction as F
from functools import reduce
from math import gcd, isqrt, lcm, log2
from time import monotonic
import json
from .resonant_source import OWNER, load


checks=0


def require(condition,label):
    global checks
    checks+=1
    if not condition:
        raise RuntimeError(label)


def oddpart(x):
    return x//(x & -x)


def optimize(source,x0,block_index,execute=True):
    C=x0+1
    block=source.orbit_blocks(x0,200)[block_index]
    blocks=source.orbit_blocks(x0,200)
    a,tail=source.window_data(blocks,block_index,block_index)
    b=sum(tail.values(),F(0))
    D=lcm(a.denominator,b.denominator)
    A,B=int(D*a),int(D*b)
    T=source.vp(b)
    K=source.vp(C+a+b)-T
    minors=[44*D**3*B,44*D**2*A*B,44*D*B*(A*A-B*B)]
    content_cap=reduce(gcd,minors)
    cap_odd=oddpart(content_cap)
    require(content_cap==44*D*B*gcd(gcd(D*D,D*A),A*A-B*B),"complete maximal-minor content cap")
    up,um=A+B,A-B
    ep,em=(D+up)**2,(-D+up)**2
    fp,fm=11*(D+um)**2,11*(-D+um)**2
    require(ep>0 and max(fp,fm)>0,"nondegenerate norm ellipse")
    require(K>=2,"actual complete-even-block precision")

    def result(p,q):
        raw=[p*p*up*up+11*q*q*um*um,
             2*D*(p*p*up+11*q*q*um),D*D*(p*p+11*q*q)]
        content=reduce(gcd,raw)
        require(content_cap%content==0,"whole content divides the maximal-minor cap")
        height=sum(map(abs,raw))
        require(height==max(ep*p*p+fp*q*q,em*p*p+fm*q*q),"exact max of both coefficient-norm quadratics")
        val=source.evaluate(raw,C)
        nu=source.vp(val)
        ratio=F(2**nu*oddpart(content),height)
        J=[x//content for x in raw]
        require(ratio==F(2**source.vp(source.evaluate(J,C)),sum(map(abs,J))),"full primitive ratio reconstruction")
        return ratio,dict(p=p,q=q,content=content,coefficients=J,
                          order=source.vp(source.evaluate(J,C)),
                          ratio=str(ratio),gain=log2(ratio)/2)

    best,winner=result(1,1)
    # A cheap feasible pool tightens only the certified search bound; it does
    # not replace enumeration of all improving classes below.
    for p in range(1,13):
        for q in range(1,33):
            if gcd(p,q)==1:
                value,row=result(p,q)
                if value>best:
                    best,winner=value,row
    initial=best
    strata=[]
    for v in range(K):
        nu=2*T+2+2*v if v<K-1 else 2*T+2*K+2
        strata.append((v,2**v,2**(v+1),nu))
    strata.append(('at_least_K',2**K,2**K,2*T+2*K))
    outlines=[]
    visits=0
    started=monotonic()
    for label,qstart,qstep,nu in strata:
        bound=(2**nu*cap_odd*best.denominator)//best.numerator
        qmax=isqrt(bound//max(fp,fm))
        pmax=isqrt(bound//ep)
        outlines.append(dict(stratum=label,q_start=qstart,q_step=qstep,
                             q_max=qmax,p_max=pmax,raw_binary_order=nu))
        if not execute:
            continue
        q=qstart
        while q<=qmax:
            bound=(2**nu*cap_odd*best.denominator)//best.numerator
            qmax=isqrt(bound//max(fp,fm))
            if q>qmax:
                break
            residuals=[(bound-fp*q*q,ep),(bound-fm*q*q,em)]
            if any(bnd<0 for bnd,_ in residuals):
                q+=qstep
                continue
            pm=min(isqrt(bnd//coef) for bnd,coef in residuals if coef)
            for p in range(1,pm+1):
                if gcd(p,q)!=1:
                    continue
                visits+=1
                raw0=p*p*up*up+11*q*q*um*um
                raw1=2*D*(p*p*up+11*q*q*um)
                raw2=D*D*(p*p+11*q*q)
                content=gcd(gcd(raw0,raw1),raw2)
                require(content_cap%content==0,"whole content divides the maximal-minor cap")
                height=raw0+abs(raw1)+raw2
                numerator=2**nu*oddpart(content)
                if numerator*best.denominator>best.numerator*height:
                    new_value,new_winner=result(p,q)
                    require(new_value==F(numerator,height) and new_value>best,"binary stratum and strict update")
                    best,winner=new_value,new_winner
            q+=qstep
    return dict(C=C,block=block_index,T=T,K=K,D=D,A=A,B=B,
                complete_odd_content_cap=cap_odd,initial_ratio=str(initial),
                global_ratio=str(best) if execute else None,winner=winner,
                checked_primitive_pairs=visits,strata=outlines,
                seconds=monotonic()-started)


def compute():
    global checks
    checks = 0
    source=load('circle_opt_source',OWNER/'main.py')
    rows=[optimize(source,*item,execute=True) for item in [(7,1),(27,3),(48,0)]]
    require([r['global_ratio'] for r in rows]==['262144/12489','67108864/15088529','4096/4405'],
            'three complete global optima')
    require([r['winner']['coefficients'] for r in rows]==[[5696,3184,3609],[2925200,7380360,4782969],[15525,-2026,69]],
            'retained primitive maximizing polynomials')
    return dict(checks=checks,rows=rows)
