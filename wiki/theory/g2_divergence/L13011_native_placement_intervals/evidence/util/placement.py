"""Exact native-placement windows for the unchanged-source preparation.

The family q_k=q_seed*(2^19/3^12)^k has an exact piecewise-convex
denominator body. Compare the unprepared seed with the contracted seed and
the native-rebalanced seed. No general schedule absence is inferred.
"""
from fractions import Fraction as F
from pathlib import Path
from math import gcd
from contextlib import redirect_stdout
import json,sys

ROOT=Path(__file__).resolve().parents[6]
OUT=Path(__file__).resolve().parents[1]/'output'
sys.path.insert(0,str(ROOT/'wiki/theory/g2_divergence/L13010_supported_contraction_preparation/evidence/util'))
import preparation_replay as rp


def main():
    OUT.mkdir(parents=True,exist_ok=True)
    X,s=[rp.N],[0]
    for _ in range(152):
        x=X[-1];X.append((3*x+1)//2 if x%2 else x//2);s.append(s[-1]+x%2)
    P=[F(3**u,2**t) for t,u in enumerate(s)]
    A,B=rp.A0,rp.B0;q0=F(A*rp.N+B,A)
    r=F(2**19,3**12);M,Q,D,CS=10460594176,10460353203,240973,300493331
    snapshots={};q=q0
    original_spec=rp.SPEC[:]
    for t,a,b in original_spec:
        q*=F(a,b);snapshots[t]=q
    initial_core=rp.non6(q0.numerator)

    def support_cut(z):
        z=rp.strip(rp.non6(z),initial_core)
        if z==1:return 0
        for j in range(1,149):
            for i in range(j):
                diff=abs(X[j]-X[i])
                if diff:z=rp.strip(z,diff)
                if z==1:return j
        return 149

    native_support=support_cut(7153);gate_support=support_cut(CS)

    def parts(q):
        a,b=q.as_integer_ratio();ex=[]
        for p in (2,3):
            e=0
            while a%p==0:a//=p;e+=1
            while b%p==0:b//=p;e-=1
            ex.append(e)
        return *ex,a,b

    def body(q,t):
        y=q*P[t]
        return 0<y<=2*X[t] and y.denominator**2<=X[t]**3

    def check(q,z,t,price=True):
        a,b=(z/q).as_integer_ratio();y,yp=q*P[t],z*P[t]
        J=y*rp.non6(a*b*(a-b))/b
        return (body(q,t) and body(z,t) and body(q/2,t)
                and 2*max(y,yp)>=X[t] and (not price or (4*J<X[t] and J**16<=X[t]**15)))

    summaries=[]
    for start in (104,112,120):
        seed=snapshots[start];e,f,U,V=parts(seed)
        rows=[];body_only=[];relaxed=[];winner=None
        native_debt=[]
        for t in range(start+1,149):
            k=0;v=V//gcd(V,1247)
            while v*v*3**(2*max(12*k-s[t]-f+21,0))<=X[t]**3:
                k+=1
            top=k-1
            if top<0:
                native_debt.append(dict(t=t,max_k_ternary=top,price_still_fails=True))
            else:
                best=seed*r**top*P[t]*CS/Q
                native_debt.append(dict(t=t,max_k_ternary=top,
                                       price_still_fails=best**16>X[t]**15))
        if start==104:
            rp.require(all(a['price_still_fails'] for a in native_debt),
                       'ternary debt alone excludes every unprepared native scaling')
        # Allow every k in the value/leading test, even if not causally
        # attainable. The k range covers all increasing-cut native chains.
        for t in range(start+1,149):
            for k in range(t-start):
                q=seed*r**k;yp=q*P[t]
                predicted=V*2**max(t-e-19*k,0)*3**max(12*k-s[t]-f,0)
                rp.require(predicted==yp.denominator,'native denominator formula')
                z=q*F(M,Q);nxt=z*P[t]
                predicted_out=V//gcd(V,1247)*2**max(t-e-19*k-23,0)*3**max(12*k-s[t]-f+21,0)
                rp.require(predicted_out==nxt.denominator,'both gate endpoint formulae')
                if 2*nxt>=X[t] and nxt<=2*X[t] and (yp*CS/Q)**16<=X[t]**15:
                    relaxed.append((t,k))
                if check(q,z,t,False) and body(z,t+1):body_only.append((t,k))
                if check(q,z,t) and body(z,t+1) and t>=gate_support:
                    rows.append((t,k))
        # Exact earliest-acquisition dynamic programming for this one-ratio
        # family. A later cut rechecks the predecessor's terminal body.
        native=[];birth=start;q=seed
        for k in range(149-start):
            for t in range(birth+1,147):
                z=q*F(M,Q);w=z*F(D,M)
                if (t>=gate_support and check(q,z,t) and check(z,w,t+1)
                    and check(w,z,t+2) and body(z,t+3)):
                    candidate=dict(k=k,gate=t,terminal=t+3,native_cuts=native[:],
                                   input_over_X=str(q*P[t]/X[t]))
                    if winner is None or (t,k)<(winner['gate'],winner['k']):winner=candidate
                    break
            nxt=next((t for t in range(birth+1,148) if t>=native_support and check(q,q*r,t)),None)
            if nxt is None:break
            native.append(nxt);birth=nxt;q*=r
        summary=dict(start=start,e=e,f=f,U=str(U),V=str(V),
                     ternary_debt=native_debt,
                     relaxed_value_price_count=len(relaxed),relaxed_first=relaxed[:8],
                     body_only_count=len(body_only),fully_paid_gate_count=len(rows),
                     first_fully_paid=rows[:8],winner=winner)
        if winner:
            # Reuse the standalone row-based replay, changing only explicit
            # ratios and the terminal. This also certifies causal supports.
            g=winner['gate']
            spec=[a for a in original_spec if a[0]<=start]
            spec += [(t,r.numerator,r.denominator) for t in winner['native_cuts']]
            spec += [(g,M,Q),(g+1,D,M),(g+2,M,D)]
            # Self-contained specifications are retained for exact replay.
            summary['spec']=spec
            target=OUT/('seed_'+str(start))
            target.mkdir(exist_ok=True)
            rp.SPEC=spec;rp.TERMINAL=g+3;rp.OUT=target
            with (target/'replay.log').open('w') as log,redirect_stdout(log):
                rp.main()
            summary['independent_replay']=str(target.relative_to(OUT)/'replay_preparation.json')
        summaries.append(summary)
    result=dict(source=str(rp.N),first_payment=71,native_support=native_support,
                gate_support=gate_support,summaries=summaries)
    (OUT/'placement.json').write_text(json.dumps(result,indent=2)+'\n')
    for row in summaries:print(json.dumps({k:v for k,v in row.items() if k not in ('spec','U','ternary_debt')},indent=2))


if __name__=='__main__':main()
