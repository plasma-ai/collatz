"""Exact midpoint/moment test on the 992 retained profiles and original controls.
No stable-state iteration to find recurrence: native edges give the fiber forest.
"""
from checks import require
import itertools, json
from fractions import Fraction as F
from math import prod
from pathlib import Path
BASE = Path(__file__).resolve().parents[1] / "output"
BASE.mkdir(exist_ok=True)

def solve(Q,m,c):
    a,b=F(1),F(0)
    for q,t in zip(Q,c): a,b=m*a/q,(m*b+t)/q
    p=b/(1-a); ans=[]
    for q,t in zip(Q,c): p=(m*p+t)/q; ans.append(p)
    return tuple(ans)
def apply(Q,m,z): return tuple(q*z[i]-m*z[i-1] for i,q in enumerate(Q))
def stab(c,Q,m):
    c=list(c); u=[0]*len(Q)
    while True:
        moved=False
        for i,q in enumerate(Q):
            d=c[i]//q
            if d: moved=True; c[i]-=q*d; c[(i+1)%len(Q)]+=m*d; u[i]+=d
        if not moved: return tuple(c),tuple(u)
def check(Q,m,full=True):
    r=len(Q); P=prod(Q); D=P-m**r; b=tuple(q-1 for q in Q); x=solve(Q,m,[1]*r)
    phi={t:stab(t,Q,m) for t in itertools.product(range(m),repeat=r)}
    require(len({v[0] for v in phi.values()})==m**r, 'midpoint.py: len({v[0] for v in phi.values()})==m**r')
    sh=tuple(sum(v[1][i] for v in phi.values()) for i in range(r))
    sw=tuple(m**r+2*h for h in sh)
    trans={v[0] for v in phi.values()}
    sr=[0]*r
    class_weights=[1]
    for i in range(r-1):
        class_weights.append(class_weights[-1]*pow(m,-1,D)*Q[i]%D)
    unit_class=sum(class_weights)%D
    unit_states=[]
    for c in itertools.product(*(range(q) for q in Q)):
        if sum(v*w for v,w in zip(c,class_weights))%D == unit_class:
            unit_states.append(c)
        if c not in trans:
            for i in range(r):sr[i]+=c[i]
    rhs=solve(Q,m,[2*sr[i]-D*b[i] for i in range(r)])
    require(rhs==sw, 'midpoint.py: rhs==sw')
    out=dict(Q=Q,m=m,D=D,x=[str(v) for v in x],sum_scripts=sw,
             moment_identity=True,native_half_odom_sum=sh)
    if m==3:
        # Lower half: c=1-Lz stable iff z_i=floor((3 z_{i-1}+1)/Q_i).
        low=[]
        for z0 in range(x[0].numerator//x[0].denominator+1):
            z=[z0]
            for i in range(1,r):z.append((3*z[-1]+1)//Q[i])
            if (3*z[-1]+1)//Q[0]==z0:
                c=tuple(1-v for v in apply(Q,3,z)); require(all(0<=c[i]<Q[i] for i in range(r)), 'midpoint.py: all(0<=c[i]<Q[i] for i in range(r))')
                require(all(F(z[i])<=x[i] for i in range(r)), 'midpoint.py: all(F(z[i])<=x[i] for i in range(r))');low.append((tuple(z),c))
        require(2*len(low)==len(unit_states), "native lower-half count equals half the independent lattice fiber")
        ordered=sorted(unit_states,key=lambda c:solve(Q,m,c)[0],reverse=True)
        require(ordered[len(ordered)//2]==tuple(1 for _ in Q), "literal unit midpoint")
        require(all(ordered[j]==tuple(b[i]-ordered[-1-j][i] for i in range(r)) for j in range(len(ordered))), "complement reflection")
        bottom=low[-1][1]; zmax=low[-1][0]
        top=tuple(b[i]-bottom[i] for i in range(r))
        require((bottom==tuple(0 for _ in Q))==all(v.denominator==1 for v in x), 'midpoint.py: (bottom==tuple(0 for _ in Q))==all(v.denominator==1 for v in x)')
        require(top not in trans, 'midpoint.py: top not in trans')
        require(1+min(v.numerator//v.denominator for v in x)>=len(low), 'midpoint.py: 1+min(v.numerator//v.denominator for v in x)>=len(low)')
        out.update(lower_count=len(low),bottom=bottom,top=top,zmax=zmax,
                   floor_deficit=[int(v)-zmax[i] for i,v in enumerate(x)])
    return out
def profiles():
    def compositions(length, remaining, prefix=()):
        if length == 0:
            if remaining == 0:
                yield prefix
            return
        for a in range(1, min(7, remaining-length+1)+1):
            yield from compositions(length-1, remaining-a, prefix+(a,))
    for r in range(1,8):
        for K in range(r,14):
            if 2**K <= 3**r:
                continue
            for a in compositions(r,K):
                if a == min(a[i:]+a[:i] for i in range(r)):
                    yield dict(a=a)
rows=list(profiles())
require(len(rows)==992, "complete specified exponent grid")
ans=[]
for i,row in enumerate(rows):
    rec=check(tuple(2**a for a in row['a']),3)
    # Native scripts are used to check the identity, not postulated via fixed counts.
    ans.append({k:rec[k] for k in ('Q','D','x','lower_count','bottom','top','zmax','floor_deficit')})
fixtures={"terminal":(3,(4,)),"r19_5":(3,(8,2,2)),"r5_7":(3,(8,2)),
          "p5_13":(5,(32,2,2)),"p5_17":(5,(8,2,8)),
          "threshold10":(3,(10,2,2,2,2,4,4,2,4))}
fx={k:check(q,m) for k,(m,q) in fixtures.items()}
summary=dict(profiles=len(ans),identities_pass=True,fixtures=fx,
             nonintegral_floor_rounding_exact=sum(all(d==0 for d in a['floor_deficit']) and any('/' in v for v in a['x']) for a in ans),
             nonintegral_all_floor_failure=next((a for a in ans if any(a['floor_deficit'])),None),
             same_height_count_examples=ans[:5])
(BASE/'midpoint.json').write_text(json.dumps(dict(summary=summary,profiles=ans),indent=2))
print(json.dumps(summary,indent=2))
