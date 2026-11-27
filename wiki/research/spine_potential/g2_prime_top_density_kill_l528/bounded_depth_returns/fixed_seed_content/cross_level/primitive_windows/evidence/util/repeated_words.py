"""Explicit simultaneous source circuits from repeated finite branch words.

These are actual prefix coefficients. Matching gaps, dyadic alignment, and
the complete output content are all retained. Fixed-word lifts are controls.
"""
from pathlib import Path
from evidence_paths import output_path
from math import gcd
from functools import reduce
from fractions import Fraction
import json
from sympy import Matrix
import source_precondition as sp
al,ad,ker,ar,mb,pm=sp.al,sp.ad,sp.ker,sp.ar,sp.mb,sp.pm


def construct(z,H,T,n,p=3,beta=1,offsets=None,early=None):
    bits=[r[0]%2 for r in H]
    U=list(range(n)) if early is None else list(early)
    mask=[[bits[T+u+j] for u in U] for j in range(n)]
    if mb.binary_rank(mask)[0]<n:
        return None
    if offsets is None:
        V=[]
        for u in U:
            v=next((v for v in range(max(n,u+1),len(H)-T-n-45)
                    if bits[T+v:T+v+n-1]==bits[T+u:T+u+n-1]),None)
            if v is None:
                return None
            V.append(v)
    else:
        V=list(offsets)
    S=max(V);rho=[2**(S-t) for t in range(S+1)];circuits=[]
    for u,v in zip(U,V):
        al.need(bits[T+v:T+v+n-1]==bits[T+u:T+u+n-1], 'actual repeated source word')
        ratio=H[T+v][1]//H[T+u][1]
        w=[0]*(S+1);w[u]=ratio;w[v]=-2**(v-u);circuits.append(w)
        for j in range(n):
            aa=[rho[t]*H[T+t+j][1] for t in range(S+1)]
            al.need(ad.dot(w,aa)==0,'simultaneous raw source cancellation')
    D=Matrix([[sum(w[t]*H[T+t+j][0] for t in range(S+1)) for w in circuits]
              for j in range(n)])
    delta=int(D.det());al.need(delta%2,'parity of each circuit period is its early source state')
    b=Matrix([H[T+S+j][0] for j in range(n)])
    coeff=[int(v) for v in delta*D.inv()*b]
    w=[-sum(c*K[t] for c,K in zip(coeff,circuits)) for t in range(S+1)];w[S]+=delta
    unnormalized=w[:];g=reduce(gcd,w,0);al.need(g%2,'odd removable raw factor')
    w=[v//g for v in w]
    rr=lambda j:[tuple(rho[t]*a for a in H[T+t+j][1:3]) for t in range(S+1)]
    al.need(all(ker.val(ker.mix(w,rr(j)),z)==0 for j in range(n)),'all prescribed evaluated zeros')
    al.need(w[-1]%2 and ker.mix(w,rr(0))[0]%2,'odd genuine original source')
    J=n
    while J<n+40 and not ker.val(ker.mix(w,rr(J)),z):
        J+=1
    out=dict(z=z,T=T,n=n,p=p,beta=beta,U=U,V=V,S=S,delta=delta,period_matrix=D.tolist(),
             circuit_prices=[sum(r*abs(v) for r,v in zip(rho,K)) for K in circuits],
             unnormalized=unnormalized,weights=w,raw_divisor=g,price=sum(r*abs(v) for r,v in zip(rho,w)))
    if J==n+40:
        out.update(verdict='no_failure_in_finite_horizon')
    else:
        F=ker.mix(w,rr(J));content=gcd(*F);precision=ar.v2(ker.val(F,z)//content)
        raw=[r*v for r,v in zip(rho,w)]
        al.need(content%2 and precision>=T+S+J,'full dyadic charge')
        out.update(verdict='nonzero',J=J,row=F,content=content,Q=ar.Qfrac(F,z),precision=precision,
                   pullback=pm.content_check(z,H,T,raw,J,p))
    return out


def lift_tests():
    tests=[]
    for p,beta,y,n in ((3,1,94,2),(3,1,61,3),(3,-1,4,2),(5,1,22,2)):
        H=ker.generalized_history(y,500,p,beta,False)
        for T in range(30):
            base=construct(y,H,T,n,p,beta)
            if base is not None:
                break
        else:
            continue
        yy=H[T][0];L=base['S']+n+3
        records=[]
        for k in (0,1,2,3,8,31,100):
            # Preserve the shifted quinary lattice as well as the full word.
            yy2=yy+k*2**L*(3 if p==5 else 1)
            HH=ker.generalized_history(yy2,base['S']+n+80,p,beta,False)
            rec=construct(yy2,HH,0,n,p,beta,offsets=base['V'])
            al.need(rec is not None,'same mask on every finite-word lift')
            al.need(rec['period_matrix']==base['period_matrix'],'period image is independent of source size')
            records.append(rec)
        w0=records[0]['unnormalized'];w1=records[1]['unnormalized']
        for k,rec in zip((0,1,2,3,8,31,100),records):
            al.need(rec['unnormalized']==[a+k*(b-a) for a,b in zip(w0,w1)],
                    'all original preconditioned coefficients are affine in the fixed-word lift')
        tests.append(dict(p=p,beta=beta,n=n,source=yy,word_length=L,records=records))
    return tests


def avoidance_test():
    # Every length-five window of these tapes has at most one transition.
    # Thus the n=2,S=4 source-period test has rank <2 throughout.
    bits=[]
    for k in range(30):
        e=8+(k.bit_count()%2)
        bits += [0]*e+[1]*4
    patterns=sorted(set(tuple(bits[t:t+5]) for t in range(len(bits)-4)))
    ranks=[]
    for word in patterns:
        y=sp.realizer(word);H=ker.generalized_history(y,10,3,1,False)
        r=sp.analyze(y,H,0,2,construct=False)
        al.need(r['binary_period_rank']<2,'explicit positive-drift bounded-depth avoidance tape')
        ranks.append(dict(word=word,rank=r['binary_period_rank']))
    al.need(3**8>2**12 and 3**9>2**13,'strict positive growth on each of the two block types')
    return dict(blocks='E^(8+ThueMorse(k)) C^4',depth_bound=9,
                positive_drift_certificate='3^8 > 2^12 and 3^9 > 2^13',patterns=ranks,
                qualification='Formal aperiodic tape only; no infinite ordinary positive realizer asserted.')


def main():
    cases=[]
    for z,p,beta in ((28,3,1),(704,3,1),(63728128,3,1),(22,5,1),(4,3,-1)):
        H=ker.generalized_history(z,2000,p,beta,False)
        for n in (1,2,3,4):
            found=0
            for T in range(100):
                r=construct(z,H,T,n,p,beta)
                if r is not None:
                    cases.append(r);found+=1
                    if found==2:
                        break
    out=dict(cases=cases,lifts=lift_tests(),avoidance=avoidance_test())
    output_path(Path(__file__).stem + '.json').write_text(json.dumps(out,indent=2,default=str)+'\n')
    for r in cases:
        print(json.dumps({k:r.get(k) for k in ('z','T','p','beta','n','S','V','price','J','Q','verdict')},default=str),flush=True)
    print('lift_families',len(out['lifts']),'avoidance_patterns',len(out['avoidance']['patterns']),flush=True)


if __name__=='__main__':
    main()
