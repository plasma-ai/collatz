"""Exact normalized-period shifts and variable unit-phase norm tests."""

from fractions import Fraction as F
from functools import reduce
from math import gcd, lcm, log2
m = None
checks=0


def require(ok, label):
    global checks
    checks+=1
    if not ok:raise RuntimeError(label)


def mul(x,y):
    a,b=x;c,d=y
    return a*c-3*b*d,a*d+b*c-b*d


def norm(x):
    a,b=x
    return a*a-a*b+3*b*b


def period(l):
    l%=11
    return (F(5),F(0)) if l==0 else ((F(0),F(1)) if pow(l,5,11)==1 else (F(-1),F(-1)))


def weight(t,l):
    a,b=period(t)
    q=norm((a,b))
    return mul(period(t+l),((a-b)/q,-b/q))


def shifted(a,tail,t):
    u=a;v=F(0);first=None
    for l,b in sorted(tail.items()):
        w=weight(t,l)
        u+=b*w[0];v+=b*w[1]
        if w!=(1,0) and first is None:first=m.vp(b)
    D=lcm(u.denominator,v.denominator)
    A=int(D*u);V=int(D*v)
    raw=[A*A-A*V+3*V*V,D*(2*A-V),D*D]
    J,c=m.primitive(raw)
    return dict(D=D,A=A,V=V,raw=raw,J=J,c=c,first=first)


def unit_form(a,b,k,ts):
    D=lcm(a.denominator,b.denominator)
    A=int(D*a);B=int(D*b)
    raw=[3**k*(A*A+B*B)+ts[k]*A*B,
         D*(2*3**k*A+ts[k]*B),3**k*D*D]
    J,c=m.primitive(raw)
    va=m.vp(A,3) if A else None
    vb=m.vp(B,3)
    resonance=bool(va is not None and min(va,vb)==0 and abs(va-vb)==k)
    return dict(D=D,A=A,B=B,J=J,c=c,resonance=resonance,va=va,vb=vb)


def compute_phases(mod):
    global m, checks
    m, checks = mod, 0
    ts=[2,-5]
    for k in range(2,65):ts.append(-5*ts[-1]-9*ts[-2])
    require(all(abs(ts[k])<2*3**k for k in range(1,65)),'nonreal unit powers')
    # A direct cyclotomic coefficient proof of the period identity.
    import sympy as sp
    z=sp.Symbol('z');eta=sum(z**r for r in (1,3,4,5,9))
    require(sp.rem(eta*eta+eta+3,sp.cyclotomic_poly(11,z),z)==0,'eta polynomial')
    require(sp.rem(eta.subs(z,z**3)-eta,sp.cyclotomic_poly(11,z),z)==0,'Frobenius three fixes the projected period')
    require(sp.rem(eta.subs(z,z**2)+eta+1,sp.cyclotomic_poly(11,z),z)==0,'Frobenius two conjugates the projected period')
    lam=(F(-2,3),F(1,3));power=(F(1),F(0))
    for k in range(1,65):
        power=mul(power,lam)
        vals=[m.vp(a) for a in (power[0]-1,power[1]) if a]
        expected=0 if k%3 else (1 if k%2 else 3+m.vp(k))
        require(min(vals)==expected,'complete unit LTE precision')
    require(pow(2,11,683)==682 and pow(2,2,683)!=1 and pow(3,31,683)==1,'683 orders')
    require(all(683%q for q in (2,3,5,7,11,13,17,19,23)),'683 primality')
    # First conductor-change test: complete CRT action, no numerical roots.
    for s in range(5):
        for r in range(4):
            modulus=2**s*3**r
            if modulus==1:continue
            e=next(e for e in range(modulus) if (not s or e%2**s==3%2**s) and (not r or e%3**r==2%3**r))
            require(gcd(e,modulus)==1,'mixed conductor action is an automorphism')
            require(gcd(e-1,modulus)<=2,'mixed conductor fixed roots are rational')
    # Independent resultant and the named resonant original value.
    a,tail=m.window_data(m.orbit_blocks(27,180),3,3)
    q=unit_form(a,sum(tail.values(),F(0)),2,ts)
    require(q['c']==6561 and q['J']==[2925200,7380360,4782969], 'complete resonant C28 witness')
    require(m.vp(m.evaluate(q['J'],28))==26,'unchanged original C28 value')
    X,Y=sp.symbols('X Y')
    D=q['D'];A=q['A'];B=q['B']
    power=mul(lam,lam)
    expr=D*X+A+B*(power[0]+power[1]*Y)
    exact=sp.Poly(9*sp.resultant(Y*Y+Y+3,expr,Y),X)
    require([int(exact.nth(j)) for j in range(3)]==[q['c']*c for c in q['J']], 'independent quadratic resultant clearing')
    summaries={'shifted':0,'unit':0,'resonant':0,'extra_content':0,'shift_escape':0}
    best_shift=None;best_unit=None;extra=[]
    starts=[7,19,26,27,38,62,305,30206]+[2**d-k for d in (16,32,64,96) for k in (1,2,3,9)]
    for x0 in starts:
        C=x0+1
        blocks=[b for b in m.orbit_blocks(x0,180) if b['L']<=125]
        seen=set()
        for end,block in enumerate(blocks):
            if block['before'] in seen:break
            seen.add(block['before'])
            for length in (1,2,3,5):
                start=end+1-length
                if start<0:continue
                a,tail=m.window_data(blocks,start,end)
                B=sum(tail.values(),F(0))
                for t in range(11):
                    q=shifted(a,tail,t)
                    if q['first'] is None:continue
                    summaries['shifted']+=1
                    require(q['V']!=0,'changed normalized period nonrational')
                    value=m.evaluate(q['J'],C)
                    require(value>0 and m.vp(value)==2*q['first'],'full shifted source value')
                    require(q['c']%2==1,'no hidden binary content')
                    ratio=F(2**(2*q['first']),sum(map(abs,q['J'])))/(2*B)**2
                    if ratio>1:summaries['shift_escape']+=1
                    gain=q['first']-log2(sum(map(abs,q['J'])))/2
                    row=dict(x0=x0,C=C,start=start,end=end,t=t,content=q['c'],gain=gain,
                             J=q['J'],ratio=str(ratio))
                    if best_shift is None or gain>best_shift['gain']:best_shift=row
            a,tail=m.window_data(blocks,end,end)
            b=sum(tail.values(),F(0))
            T=m.vp(b);K=m.vp(C+a+b)-T
            local_y=block['before']+1
            for k in range(1,65):
                q=unit_form(a,b,k,ts)
                summaries['unit']+=1
                if q['resonance']:summaries['resonant']+=1
                if q['c']>3**k:
                    summaries['extra_content']+=1
                    require(q['resonance'],'extra unit clearing content only at resonance')
                require(q['c']==3**m.vp(q['c'],3),'complete ternary unit content')
                value=m.evaluate(q['J'],C)
                require(value>0,'positive unit norm')
                vp=m.vp(value)
                require(vp%2==0,'inert norm has even binary order')
                s=0 if k%3 else (1 if k%2 else 3+m.vp(k))
                if K!=s:require(vp==2*(T+min(K,s)),'exact unit power precision away from tie')
                else:require(vp<=2*(T+K+1),'complete tied precision cap')
                h=m.vp(q['D'],3)
                va=q['va'];vb=q['vb']
                if not q['resonance']:
                    require(m.vp(q['c'],3)<=k,'nonresonant complete content ceiling')
                    if h>0 and va is not None:
                        M=abs(va-vb)
                        require(m.vp(q['c'],3)<=min(k,M),'nonresonant content pays the full phase exponent')
                        require(F(2**vp,sum(map(abs,q['J']))) <= F(2**(2*T)*256*(M+1)**2,3**(2*h)),
                                'uniform nonresonant gain bound')
                if a.denominator>1 and b.denominator>1:
                    qlocal=min(m.vp(local_y,3),m.vp(2**block['r']-1,3))
                    u=local_y//3**qlocal
                    v=(2**block['r']-1)//3**qlocal
                    localnorm=3**k*(u*u+v*v)+ts[k]*u*v
                    require(h==block['L']-qlocal,'complete local denominator')
                    require(m.vp(q['c'],3)==min(h+min(k,vb),m.vp(localnorm,3)),
                            'whole content from the actual local norm')
                row=dict(x0=x0,C=C,end=end,k=k,content=q['c'],resonance=q['resonance'],
                         gain=vp/2-log2(sum(map(abs,q['J'])))/2,
                         h=h,va=va,vb=vb,T=T,K=K,J=q['J'],value_order=vp,
                         y=local_y,r=block['r'])
                if q['c']>3**k and len(extra)<4:extra.append(row)
                if best_unit is None or row['gain']>best_unit['gain']:best_unit=row
    result=dict(checks=checks,counts=summaries,best_shift=best_shift,best_unit=best_unit,extra=extra)
    return result
