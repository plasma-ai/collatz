"""Exact complete-rank cone, dense signed quotients and Perron rounding test.

The cone is a criterion and its continuous feasibility is automatic. The
independent floor/ceiling rounding test retains every full residual modulus;
success on changed forcing is never called an ordinary-source supplier.
"""
import json
from fractions import Fraction as F
from itertools import product
from math import gcd, lcm
from pathlib import Path
from census import need, carry, numerators, period, controls
from algebra import inv, mulY

HERE=Path(__file__).resolve().parents[1] / "output"


def prefixes(e):
    s=[0]
    for a in e[:-1]:s.append(s[-1]+a)
    return s


def dot(a,b):
    return sum(x*y for x,y in zip(a,b))


def matrices(e,m,b):
    K=len(e);A=sum(e);D=(1<<A)-m**K
    S=prefixes(e);f=[F(1<<s) for s in S]
    ycols=[]
    for j in range(K):
        z=[F(int(i==j)) for i in range(K)]
        ycols.append(mulY(z,K,A,1))
    Y=[[ycols[j][i] for j in range(K)] for i in range(K)]
    H=inv([[Y[i][j]-m*int(i==j) for j in range(K)] for i in range(K)])
    B=[[b*H[i][j]*f[j]/f[i] for j in range(K)] for i in range(K)]
    xs=[F(b*x,D) for x in numerators(e,m)]
    need(all(sum(row)==x for row,x in zip(B,xs)),'cone row sums are source states')
    need(all(z>0 for row in B for z in row),'strictly positive cone matrix')
    return S,f,B,xs


def dense_quotient(row):
    e=tuple(row['source']);v=tuple(row['target']);b=row['b']
    K=len(e);A=sum(e);D=(1<<A)-3**K;E=D//gcd(D,b)
    S,f,B,xs=matrices(e,3,b)
    T=prefixes(v);g=[F(1<<t) for t in T];u=[y/x for x,y in zip(f,g)]
    ys=[dot(r,u)/z for r,z in zip(B,u)]
    need(ys==list(map(F,row['target_values'])),'cone agrees with literal target')
    need(all(dot(r,u)<max(xs)*z for r,z in zip(B,u)),'strict complete rank cone')
    cols=[mulY(f,K,A,j) for j in range(K)]
    M=[[cols[j][i] for j in range(K)] for i in range(K)]
    Q=inv(M);gamma=[dot(r,g) for r in Q]
    need([dot(r,gamma) for r in M]==g,'exact signed multiplication')
    den=lcm(*(x.denominator for x in gamma));odd=den
    while odd%2==0:odd//=2
    c=[gamma[i]*(1<<S[i]) for i in range(K)]
    need(sum(c)==1,'signed mass')
    trace=[]
    for i in range(K):
        weights=[]
        for j in range(K):
            z=i+j
            ex=S[z%K]+(A if z>=K else 0)-S[j]-T[i]
            weights.append(c[j]*F(2)**ex)
        need(sum(weights)==1,'every signed mass row')
        val=sum(w*xs[(i+j)%K] for j,w in enumerate(weights))
        need(val==ys[i],'every signed trace row')
        trace.append([str(w) for w in weights])
    return dict(source=e,target=v,b=b,E=E,D=D,source_max=int(max(xs)),
                target_max=int(max(ys)),odd_denominator=odd,
                gcd_odd_E=gcd(odd,E),gcd_odd_D=gcd(odd,D),
                gamma=[str(x) for x in gamma],amplitudes=[str(x) for x in c],
                heights=[T[i]-S[i] for i in range(K)],trace_weights=trace)


def rounding(e,m,b):
    K=len(e);A=sum(e);D=(1<<A)-m**K;E=abs(D)//gcd(abs(D),abs(b))
    ns=numerators(e,m);xs=[F(b*x,D) for x in ns];M=max(xs)
    opts=[sorted({i*A//K,(i*A+K-1)//K}) for i in range(1,K)]
    cand=0;rank=0;integ=0;both=0;best=None
    for h in product(*opts):
        pref=(0,)+h+(A,);v=tuple(pref[i+1]-pref[i] for i in range(K))
        if min(v)<1:continue
        cand+=1
        ys=[F(b*x,D) for x in numerators(v,m)]
        low=max(ys)<M
        admitted=carry(v,m)%E==0
        rank+=low;integ+=admitted;both+=low and admitted
        if low and admitted:
            need(all(y.denominator==1 and y>0 and int(y)%2 for y in ys),'rounded literal target')
            need(all(m*x+b==(1<<a)*y for x,a,y in zip(ys,v,ys[1:]+ys[:1])),'all rounded rows')
            if best is None or max(ys)<best['maximum']:
                best=dict(target=v,maximum=int(max(ys)),values=[int(y) for y in ys])
    return dict(source=e,m=m,b=b,E=E,positive_words=cand,rank_words=rank,
                integral_words=integ,integral_rank_words=both,best=best)


data=json.loads((HERE/'strata.json').read_text())
quotients=[]
for r in data['repairs']:
    q=dense_quotient(r);quotients.append(q)
    print('QUOTIENT',json.dumps({k:v for k,v in q.items() if k not in ['trace_weights','gamma','amplitudes']}),flush=True)
rounds=[]
specs=[(tuple(r['source']),3,r['b']) for r in data['repairs']]
specs += [(tuple(r['best']['source']),3,r['forcing']) for r in data['minimal']]
specs += [(tuple(c['source']),c['m'],c['b']) for c in controls() if c['b']==-1 or c['m']==5]
for e,m,b in specs:
    S,f,B,xs=matrices(e,m,b)
    r=rounding(e,m,b);rounds.append(r)
    print('ROUND',json.dumps(r),flush=True)
(HERE/'geometry.json').write_text(json.dumps(dict(quotients=quotients,rounding=rounds),indent=2)+'\n')
