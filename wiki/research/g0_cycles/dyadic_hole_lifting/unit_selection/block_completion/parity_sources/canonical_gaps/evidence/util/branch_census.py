"""Exact joint branch/span census; five fixed source windows, not a uniform bound."""
import gc, json, math, sys, time
from pathlib import Path
from itertools import combinations
from collections import Counter
import gmpy2 as g
from gmpy2 import mpz, mpq
ROOT = next(p for p in Path(__file__).resolve().parents if (p/'pyproject.toml').is_file() and (p/'wiki').is_dir())
BASE = ROOT / 'wiki/research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/evidence'
sys.path.insert(0, str(BASE / 'util'))
from forms import canonical, val, strip
from checks import load_word
OUT = Path(__file__).resolve().parents[1] / 'output'
OUT.mkdir(exist_ok=True)

def need(ok, msg):
    if not ok: raise ArithmeticError(msg)

def src(K,E,seed,L):
    w=load_word(K,E,seed); D=(mpz(1)<<E)-mpz(3)**K
    S=mpz(0); A=0
    for a in w: S=3*S+(mpz(1)<<A); A+=a
    n=[S]
    for a in w[:L]:
        z=3*n[-1]+D; need(z%(1<<a)==0,'literal row'); n.append(z>>a)
    hs=[]
    for z in n:
        h=z.bit_length()-D.bit_length()
        if (z<D<<h) if h>=0 else (z<<-h<D): h-=1
        hs.append(h)
    return dict(K=K,E=E,w=w,n=n,h=hs,D=D)

def pct(a):
    a=sorted(a)
    return [a[int((len(a)-1)*p)] for p in [0,.25,.5,.75,1]] if a else []

def run(K,E,seed,L=60):
    start=time.monotonic(); s=src(K,E,seed,L); D=s['D']; n=s['n']
    A=[0]
    for a in s['w'][:L]: A.append(A[-1]+a)
    P=[mpq(mpz(3)**t,mpz(1)<<A[t]) for t in range(L)]
    # The offset recurrence is small even when the full rational source is huge.
    C=[mpq(0)]
    for a in s['w'][:L-1]: C.append((3*C[-1]+1)/(1<<a))
    seen=set(); ts=[]
    for lab in combinations(range(L),3):
        cs=canonical(s,lab); key=tuple(sorted((int(t),int(c)) for t,c in cs.items() if c))
        if key in seen: continue
        seen.add(key)
        T=sum((c*n[t] for t,c in key),mpz(0))
        if not T: continue
        v2,v3=val(T,2),val(T,3); u=mpq(1 if T>0 else -1,(mpz(1)<<v2)*mpz(3)**v3)
        R=u*sum((c*P[t] for t,c in key),mpq(0)); B=u*sum((c*C[t] for t,c in key),mpq(0))
        ts.append((strip(T),key,v2,v3,R,B))
    ts.sort(key=lambda z:z[0]); allrows=[]; close=[]; neq=0; eq_nonalias=0; extra3=0; reverse=None
    for t1,t2 in zip(ts,ts[1:]):
        dm=t2[0]-t1[0]; R=t2[4]-t1[4]; B=t2[5]-t1[5]
        den=g.lcm(R.denominator,B.denominator)
        need(R.numerator*(den//R.denominator)*n[0]+B.numerator*(den//B.denominator)*D==dm*den,'exact reference decomposition')
        if not dm:
            eq_nonalias += R!=0
            continue
        neq+=1
        labs=sorted(set(t for t,c in t1[1])|set(t for t,c in t2[1])); r=labs[0]
        ss=t1[2]+t2[2]; tt=t1[3]+t2[3]
        span=labs[-1]-r; aa=A[labs[-1]]-A[r]
        row=dict(span=span,exponent_span=aa,s_sum=ss,t_sum=tt,valuation_bits=ss+tt*math.log2(3))
        allrows.append(row)
        if not R:
            need(dm%(2*D)==0,'alias divisibility')
        if dm<2*D:
            need(R!=0 and strip(dm)<D,'NG0 and NG1')
            Rr=R/P[r]; Cr=B-R*C[r]/P[r]
            denbound=(mpz(1)<<(aa+max(t1[2],t2[2])))*mpz(3)**max(t1[3],t2[3])
            need((Rr*denbound).denominator==1,'NG2a denominator bound')
            need(mpq(n[r],D)<=denbound*(abs(Cr)+2),'NG2a exact inequality')
            extra3+=dm%3==0
            row.update(first=t1[1],second=t2[1],branches=[[t1[2],t1[3]],[t2[2],t2[3]]],gap=float(mpq(dm,D)),log2_xr=float(g.log2(mpq(n[r],D))),Rr=str(Rr),Cr=str(Cr))
            close.append(row)
        elif reverse is None and strip(dm)<D:
            reverse=dict(first=t1[1],second=t2[1],branches=[[t1[2],t1[3]],[t2[2],t2[3]]],gap=float(mpq(dm,D)),difference_norm=float(mpq(strip(dm),D)))
    def stat(rows):
        return dict(count=len(rows),span=pct([z['span'] for z in rows]),s_sum=pct([z['s_sum'] for z in rows]),t_sum=pct([z['t_sum'] for z in rows]),valuation_bits=pct([z['valuation_bits'] for z in rows]),low_valuation_le8=sum(z['s_sum']+z['t_sum']<=8 for z in rows),joint=sorted((f'{a},{b},{c}',n) for (a,b,c),n in Counter((z['span']//10,z['s_sum'],z['t_sum']) for z in rows).items()))
    report=dict(K=K,E=E,seed=seed,L=L,triangles=len(ts),log2_x0=float(g.log2(mpq(n[0],D))),all_distinct_adjacent=stat(allrows),close=stat(close),equal_nonalias=eq_nonalias,extra_factor3=extra3,reverse_counterexample=reverse,examples=close,seconds=time.monotonic()-start)
    (OUT/f'branches_{K}_{seed}.json').write_text(json.dumps(report,indent=1))
    summary={k:report[k] for k in ['K','seed','triangles','log2_x0','equal_nonalias','extra_factor3','reverse_counterexample','seconds']}
    for k in ['all_distinct_adjacent','close']:
        summary[k]={a:b for a,b in report[k].items() if a!='joint'}
    print(json.dumps(summary),flush=True)

if __name__=='__main__':
    for arg in sys.argv[1:]:
        run(*map(int,arg.split(':'))); gc.collect()
