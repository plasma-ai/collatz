"""First exact test of the quadratic period trace for conductor eleven."""

from fractions import Fraction as F
from math import gcd, log2
from functools import reduce

m = None
checks=0


def require(value, message):
    global checks
    checks+=1
    if not value:
        raise RuntimeError(message)


def period_form(a,tail):
    zero=plus=minus=F(0)
    for l,b in tail.items():
        if l%11==0:zero+=b
        elif pow(l%11,5,11)==1:plus+=b
        else:minus+=b
    u=a+zero-minus/5
    v=(plus-minus)/5
    h=max(m.vp(u.denominator,3),m.vp(v.denominator,3))
    D=5*3**h
    A=int(D*u);V=int(D*v)
    require(F(A,D)==u and F(V,D)==v,'complete integral period coordinates')
    raw=[A*A-A*V+3*V*V,D*(2*A-V),D*D]
    c=reduce(gcd,map(abs,raw))
    J=[q//c for q in raw]
    return dict(u=u,v=v,h=h,D=D,A=A,V=V,raw=raw,c=c,J=J)


def compute_periods(mod):
    global m, checks
    m, checks = mod, 0
    best=None;high=[];cases=escaped=0
    starts=list(range(1,301))+[2**d-k for d in (16,32,64,96) for k in (1,2,3,5,9,17,33)]
    for x0 in starts:
        C=x0+1
        blocks=[b for b in m.orbit_blocks(x0,160) if b['L']<=110]
        # Repeated cycle windows are not needed for this constructor's first test.
        seen=set()
        for end in range(len(blocks)):
            if blocks[end]['before'] in seen:break
            seen.add(blocks[end]['before'])
            for length in (1,2,3,5,8):
                start=end+1-length
                if start<0:continue
                a,tail=m.window_data(blocks,start,end)
                q=period_form(a,tail)
                if q['V']==0:continue
                cases+=1
                first=next((b for l,b in sorted(tail.items()) if l%11),None)
                require(first is not None,'nonrational trace has a changed term')
                T=m.vp(first)
                value=m.evaluate(q['J'],C)
                require(value>0,'positive definite original value')
                require(m.vp(value)==2*T,'exact inert binary clock')
                require(m.vp(q['c'],3)==min(q['h'],m.vp(q['raw'][0],3)),'full ternary content')
                residual=q['c']//3**m.vp(q['c'],3)
                require(residual in (1,5,25),'all remaining content paid')
                B=sum(tail.values(),F(0))
                ratio=F(2**(2*T),sum(map(abs,q['J'])))/(2*B)**2
                row=dict(x0=x0,C=C,start=start,end=end,length=length,
                         content=q['c'],kappa=m.vp(q['c'],3),T=T,
                         a=str(a),B=str(B),u=str(q['u']),v=str(q['v']),
                         J=q['J'],ratio=str(ratio),gain=T-log2(sum(map(abs,q['J'])))/2)
                if ratio>1:
                    escaped+=1
                    if len(high)<4:high.append(row)
                if best is None or ratio>best[0]:best=(ratio,row)
    result=dict(checks=checks,cases=cases,escaped=escaped,best=best[1],examples=high)
    return result
