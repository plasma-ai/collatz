"""Pay the full original price of a two-refinement parity-rank repair."""

import json
import math
from fractions import Fraction
from pathlib import Path

from literal_banks import Orb, Kc, need, report, v2


def pivot_add(basis, bits):
    while bits:
        k = bits.bit_length()-1
        if k in basis:
            bits ^= basis[k]
        else:
            basis[k] = bits
            return True
    return False


def solve(cols, rhs):
    d = len(rhs)
    a = [[Fraction(cols[j][i]) for j in range(d)] + [Fraction(rhs[i])]
         for i in range(d)]
    for i in range(d):
        p = next(j for j in range(i,d) if a[j][i])
        a[i],a[p] = a[p],a[i]
        f = a[i][i]
        a[i] = [x/f for x in a[i]]
        for j in range(d):
            if j != i:
                f = a[j][i]
                a[j] = [x-f*y for x,y in zip(a[j],a[i])]
    rr = [row[-1] for row in a]
    D = math.lcm(*(x.denominator for x in rr))
    need(D % 2 == 1, 'odd minor gives odd denominator')
    gg = [int(D*x) for x in rr]
    need(all(sum(g*c[i] for g,c in zip(gg,cols)) == D*rhs[i]
             for i in range(d)), 'exact joint lift')
    return D,gg


def paid(ob, picked, rhs, m, h):
    D,coeffs = solve([p['W'] for p in picked],rhs)
    gamma = {}
    for c,p in zip(coeffs,picked):
        for t,hh,f in p['expansion']:
            gamma[t,hh] = gamma.get((t,hh),0)+f*c
    gamma = {k:v for k,v in gamma.items() if v}
    T = max(t for t,hh in gamma)
    A = B = N = 0
    weight = Fraction(0)
    for (t,hh),g in gamma.items():
        c = ob.col(t,hh)
        A += g*2**(T-t)*c['A']
        B += g*2**(T-t)*c['B']
        N += g*c['u']
        weight += Fraction(abs(g)*(abs(c['A'])+abs(c['B'])),2**t)
    need(N == D*rhs[0], 'original target retained')
    need(A*ob.z0+B == 2**T*N, 'full original pullback')
    need(N != 0, 'same selected nonzero value')
    Ws = [sum(g*ob.window(t,hh,m+1)[s] for (t,hh),g in gamma.items())
          for s in range(m+2)]
    need(Ws == [D*x for x in rhs], 'expanded selector same window')
    innovations = [2*Ws[s+1]-3**(Kc(s+1)-Kc(s))*Ws[s]
                   for s in range(m+1)]
    need(innovations[:-1] == [0]*m and innovations[-1]%2,
         'zero innovations and odd next')
    return dict(T=T,onset=min(t for t,hh in gamma),h=h,m=m,
                target_denominator=str(D),source=str(A),constant=str(B),
                N0=str(N),source_zero=A==0,
                norm_l1=str(sum(map(abs,gamma.values()))),
                log2_l1=math.log2(sum(map(abs,gamma.values()))),
                log2_weight=math.log2(weight.numerator)-math.log2(weight.denominator),
                gamma=[[t,hh,str(g)] for (t,hh),g in sorted(gamma.items())],
                full=report(ob,A,B))


def bank(ob, lo,hi,m,h_override=None):
    M = m+1
    h = 0
    while 3**h < 60*(M+1)*2**M:
        h += 1
    if h_override is not None:
        h=h_override
    digits, full = [],[]
    ts = []
    for t in ob.pd:
        if not lo <= t <= hi:
            continue
        w0,w1 = ob.window(t,h,M),ob.window(t,h+1,M)
        if w0 is None or w1 is None:
            continue
        ts.append(t)
        dd = [b-3*a for a,b in zip(w0,w1)]
        need(all(x>=0 for x in dd), 'refinement digit nonnegative')
        c0,c1 = ob.col(t,h),ob.col(t,h+1)
        need(c1['A']-3*c0['A']==0, 'digit cancels entire source')
        need(c1['B']-3*c0['B']==2**t*dd[0], 'digit full constant')
        digits.append(dict(W=dd,expansion=[(t,h+1,1),(t,h,-3)]))
        full.extend([dict(W=w0,expansion=[(t,h,1)]),
                     dict(W=w1,expansion=[(t,h+1,1)])])
    basis,picked = {},[]
    for p in digits:
        bits = sum((x%2)<<s for s,x in enumerate(p['W']))
        if pivot_add(basis,bits):
            picked.append(p)
    digit_rank = len(picked)
    for p in full:
        bits = sum((x%2)<<s for s,x in enumerate(p['W']))
        if pivot_add(basis,bits):
            picked.append(p)
    out = dict(seed_bits=ob.x0.bit_length(),lo=lo,hi=hi,m=m,h=h,
               actual_pd_starts=len(ts),max_depth=max((v2(ob.z[t]) for t in ts),default=0),
               rows=M+1,digit_rank=digit_rank,joint_rank=len(picked),
               required_sourceful_columns=len(picked)-digit_rank,
               maximum_digit_entry=max((x for p in digits for x in p['W']),default=0),
               finite_bank_not_asymptotic_hypothesis=True)
    if len(picked) == M+1:
        r0 = [3**Kc(s)*2**(m-s) for s in range(m+1)]+[0]
        r1 = [3*x for x in r0]
        r1[-1] = 3**Kc(m+1)
        out['targets'] = [paid(ob,picked,r,m,h) for r in (r0,r1)]
    return out


def controls():
    out=[]
    for q,sgn,x0 in ((3,1,4),(3,-1,5),(3,-1,17),(5,1,7)):
        x=x0; z0=(q-2)*x0+sgn; P=1; E=0
        count=0
        for t in range(40):
            z=(q-2)*x+sgn
            need(2**t*z == P*z0+E, 'changed-sign/base original identity')
            if P>=q:
                # Actual level one and zero, with both prefix divisions.
                u1,r1=divmod(z,q)
                A1=P//q; B1=(E-2**t*r1)//q
                A0=P; B0=E
                need(A0- q*A1==0 and B0-q*B1==2**t*r1,
                     'full-digit source-zero identity')
                if r1:
                    g=math.gcd(A0-q*A1,B0-q*B1)
                    need((A0-q*A1,(B0-q*B1)//g)==(0,1),
                         'full content leaves constant precision zero')
                    count+=1
            if x%2:
                x=(q*x+sgn)//2; P*=q; E*=q
            else:
                x//=2; E+=sgn*2**t
        out.append(dict(q=q,sign=sgn,seed=x0,constant_controls=count))
    return out


def source_corrector(ob,lo,hi,m,h):
    digits=[]; starts=[]
    for t in ob.pd:
        if not lo<=t<=hi:
            continue
        ws=[ob.window(t,h+j,m+1) for j in range(4)]
        if any(w is None for w in ws):
            continue
        starts.append(t)
        for j in range(3):
            digits.append(dict(W=[b-3*a for a,b in zip(ws[j],ws[j+1])],
                               expansion=[(t,h+j+1,1),(t,h+j,-3)]))
    basis,picked={},[]
    for p in digits:
        bits=sum((x%2)<<s for s,x in enumerate(p['W']))
        if pivot_add(basis,bits):
            picked.append(p)
    ans=dict(seed_bits=ob.x0.bit_length(),lo=lo,hi=hi,m=m,h=h,
             all_available_pd_starts=len(starts),rows=m+2,
             digit_rank=len(picked),max_depth=max((v2(ob.z[t]) for t in starts),default=0))
    if len(picked)!=m+2:
        return ans
    T=max(starts)
    U=ob.window(T,0,m+1)
    S=3**ob.k[T]
    V=2**(T+m)
    rr=V//((ob.z0+1)*S)
    choices={1}
    near=[r for r in range(max(1,rr-4),rr+6) if r%2]
    choices.add(min(near,key=lambda r:max(r*S,abs(V-ob.z0*r*S))))
    rhs=[3**Kc(s)*2**(m-s) for s in range(m+1)]+[0]
    ans['selectors']=[]
    for r in sorted(choices):
        rem=[v-r*u for v,u in zip(rhs,U)]
        D,cc=solve([p['W'] for p in picked],rem)
        gamma={(T,0):D*r}
        for c,p in zip(cc,picked):
            for t,hh,f in p['expansion']:
                gamma[t,hh]=gamma.get((t,hh),0)+c*f
        gamma={k:v for k,v in gamma.items() if v}
        A=B=N=0;weight=Fraction(0)
        for (t,hh),g in gamma.items():
            c=ob.col(t,hh)
            A+=g*2**(T-t)*c['A'];B+=g*2**(T-t)*c['B'];N+=g*c['u']
            weight+=Fraction(abs(g)*(abs(c['A'])+abs(c['B'])),2**t)
        need((A,B,N)==(D*r*S,D*(V-ob.z0*r*S),D*2**m),
             'prescribed affine source survives digit correction')
        need(math.gcd(A,B)==D, 'entire odd denominator is content, no lost dyadic bit')
        ww=[sum(g*ob.window(t,hh,m+1)[s] for (t,hh),g in gamma.items())
            for s in range(m+2)]
        need(ww==[D*v for v in rhs], 'same corrected transport window')
        ans['selectors'].append(dict(T=T,source_multiplier=str(r),D=str(D),
                   primitive=[str(r*S),str(V-ob.z0*r*S)],
                   source_nonzero=True,original_eval=str(V),
                   log2_l1=math.log2(sum(map(abs,gamma.values()))),
                   log2_weight=math.log2(weight.numerator)-math.log2(weight.denominator),
                   gamma=[[t,hh,str(g)] for (t,hh),g in sorted(gamma.items())],
                   full=report(ob,A,B)))
    # A free target absorbs exactly the original odd source S, and the
    # full content must absorb it in both coordinates.  Include the seed
    # zero line and a nonprimitive constant to prevent nonvanishing errors.
    aa=V//(ob.z0+1)
    near=[a for a in range(max(1,aa-3),aa+5) if a%2]
    aa=min(near,key=lambda a:max(abs(a),abs(V-ob.z0*a)))
    ans['free_target_prefix_lifts']=[]
    for a,b,R,label in ((aa,V-ob.z0*aa,1,'nonzero_primitive'),
                         (1,-ob.z0,0,'seed_zero'),
                         (0,V,1,'source_zero_constant')):
        target=[S*R*v for v in rhs]
        D,cc=solve([p['W'] for p in picked],
                   [v-a*u for v,u in zip(target,U)])
        gamma={(T,0):D*a}
        for c,p in zip(cc,picked):
            for t,hh,f in p['expansion']:
                gamma[t,hh]=gamma.get((t,hh),0)+c*f
        gamma={k:v for k,v in gamma.items() if v}
        A=B=N=0
        for (t,hh),g in gamma.items():
            c=ob.col(t,hh)
            A+=g*2**(T-t)*c['A'];B+=g*2**(T-t)*c['B'];N+=g*c['u']
        need((A,B,N)==(D*S*a,D*S*b,D*S*R*2**m),
             'free target is original prefix reconstruction')
        need(math.gcd(A,B)==D*S*math.gcd(a,b), 'complete free-target content')
        for s in range(m+2):
            need(sum(g*ob.window(t,hh,m+1)[s] for (t,hh),g in gamma.items())
                 ==D*target[s], 'same free-target selector all rows')
        ans['free_target_prefix_lifts'].append(dict(label=label,D=str(D),
                     original_source=str(S),target_R=str(R),
                     log2_l1=math.log2(sum(map(abs,gamma.values()))),
                     gamma=[[t,hh,str(g)] for (t,hh),g in sorted(gamma.items())],
                     full=report(ob,A,B)))
    return ans


def two_source_fixture(ob):
    # First small literal example of the codimension-two residual, not a
    # large orbit census or an assertion of the late-density hypothesis.
    m=4; h=0; M=m+1
    fallback=None
    for j in range(len(ob.pd)-3):
        tt=ob.pd[j:j+4]
        if tt[0]<3 or tt[-1]>80:
            continue
        ds={}; full={}; legal=True
        for t in tt:
            ww=[ob.window(t,h+i,M) for i in range(2)]
            if any(w is None for w in ww):
                legal=False;break
            dd=[b-3*a for a,b in zip(*ww)]
            pivot_add(ds,sum((v%2)<<s for s,v in enumerate(dd)))
            for w in ww:
                pivot_add(full,sum((v%2)<<s for s,v in enumerate(w)))
        if legal and len(ds)==4 and len(full)==6:
            ans=bank(ob,tt[0],tt[-1],m,h_override=h)
            p1,p2=ans['targets']
            det=int(p1['source'])*int(p2['N0'])-int(p2['source'])*int(p1['N0'])
            ans['joint_image_determinant_AN']=str(det)
            if det:
                T=p1['T'];need(p2['T']==T,'two targets share actual endpoint')
                V=2**(T+m)
                center=V//(ob.z0+1)
                candidates=[a for a in range(max(1,center-3),center+5) if a%2]
                a=min(candidates,key=lambda a:max(a,abs(V-ob.z0*a)))
                b=V-ob.z0*a
                A1,A2=int(p1['source']),int(p2['source'])
                R1,R2=int(p1['N0'])//2**m,int(p2['N0'])//2**m
                dd=A1*R2-A2*R1
                xx=Fraction(a*R2-A2,dd);yy=Fraction(A1-a*R1,dd)
                D=math.lcm(xx.denominator,yy.denominator)
                need(D%2==1,'literal two-target index odd')
                gamma={}
                for c,p in ((int(D*xx),p1),(int(D*yy),p2)):
                    for t,hh,g in p['gamma']:
                        gamma[t,hh]=gamma.get((t,hh),0)+c*int(g)
                gamma={k:g for k,g in gamma.items() if g}
                A=B=N=0;weight=Fraction(0)
                for (t,hh),g in gamma.items():
                    col=ob.col(t,hh)
                    A+=g*2**(T-t)*col['A'];B+=g*2**(T-t)*col['B'];N+=g*col['u']
                    weight+=Fraction(abs(g)*(abs(col['A'])+abs(col['B'])),2**t)
                need((A,B,N)==(D*a,D*b,D*2**m),'two-target primitive prefix lift')
                need(math.gcd(A,B)==D,'two-target entire odd content')
                ww=[sum(g*ob.window(t,hh,m+1)[s] for (t,hh),g in gamma.items())
                    for s in range(m+2)]
                need(all(2*ww[s+1]==3**(Kc(s+1)-Kc(s))*ww[s] for s in range(m)),
                     'joint lift keeps all zero innovations')
                need((2*ww[m+1]-3**(Kc(m+1)-Kc(m))*ww[m])%2==1,
                     'joint lift keeps odd next innovation')
                ans['coupled_optimum']=dict(D=str(D),primitive=[str(a),str(b)],
                      coefficients=[str(int(D*xx)),str(int(D*yy))],
                      log2_l1=math.log2(sum(map(abs,gamma.values()))),
                      log2_weight=math.log2(weight.numerator)-math.log2(weight.denominator),
                      gamma=[[t,hh,str(g)] for (t,hh),g in sorted(gamma.items())],
                      full=report(ob,A,B))
                return ans
            if fallback is None:
                fallback=ans
    return fallback or dict(found=False,scope='consecutive four-pd banks of seed 27 in [3,80]')



def run():
    rows=[]
    for seed,lo,hi in ((8**150-5,150,249),(10**120+7,220,310),
                       (2**200-1,107,167),(2**200-1,185,255)):
        ob=Orb(seed)
        for m in (2,4,8):
            r=bank(ob,lo,hi,m); rows.append(r)
    corrected=[]
    for seed,lo,hi,h in ((27,3,80,0),(8**150-5,150,249,0),
                         (2**200-1,185,255,7)):
        ob=Orb(seed)
        for m in (2,4,8):
            corrected.append(source_corrector(ob,lo,hi,m,h))
    residuals=[]
    ob=Orb(27)
    for h in (0,1,2):
        for m in (4,8):
            residuals.append(bank(ob,3,80,m,h_override=h))
    ans=dict(rows=rows,source_correctors=corrected,
             two_level_residuals=residuals,two_source_fixture=two_source_fixture(ob),
             controls=controls())
    return ans
