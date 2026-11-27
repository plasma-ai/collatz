"""Two-stage full-algebra descent for paired-one tails in {2,3}.

1122 -> 2121; 11222 -> 12122.
The first stage is L2663. The second is centred at -7 with ratio 205/256.
The combined boundary law is z=(697*x-1039*b)/576, so every prime power
of the ordinary target is automatic without assuming the intermediate is
integral. The full multiplier is checked on all forcing and cofactor rows.
"""

from checks import require
from fractions import Fraction as F
from math import gcd
from pathlib import Path
import json
import random
import sympy as sp

from common import rho, prim_period
from segment_checks import Z, polynomial, states

ROOT = Path(__file__).resolve().parents[1] / "output"
ROOT.mkdir(parents=True, exist_ok=True)
MOVES={2:[2,1,2,1],3:[1,2,1,2,2]}
DEN=sp.Poly(64*Z**2*(Z+2),Z)
NUM=sp.Poly((Z**2+8)*(256+64*Z-Z**5),Z)


def prefix(w):
    s=0; out=[]
    for a in w:
        out.append(2**s);s+=a
    return out


def action(poly,vector,A):
    out=[F(0)]*len(vector)
    v=list(vector)
    for j in range(poly.degree()+1):
        c=int(poly.nth(j))
        out=[u+c*w for u,w in zip(out,v)]
        v=v[1:]+[2**A*v[0]]
    return out


def domination():
    out={}
    bound=F(697,768)
    for tail,q in MOVES.items():
        a,b=F(697,576),F(-19,32)
        coeff=[]
        for v in q:
            coeff.append((a,b));a,b=3*a/2**v,(3*b+1)/2**v
        coeff.append((a,b))
        require((all(a<=bound*F(9,4) and b<bound*F(7,2) for a,b in coeff)), 'tail_pair: all((a <= bound * F(9, 4) and b < bound * F(7, 2) for a, b in coeff))')
        out[tail]=[[str(a),str(b)] for a,b in coeff]
    return out


def fixture(ts):
    e=sum(([1,1]+[2]*t for t in ts),[])
    first=sum(([2,1,2,1]+[2]*(t-2) for t in ts),[])
    v=sum((MOVES[t] for t in ts),[])
    K,A=len(e),sum(e);D=2**A-3**K
    if D<=0:return None
    b=D//gcd(D,rho(e,3))
    xs,ys,zs=states(e,b=b),states(first,b=b),states(v,b=b)
    require((all(x.denominator==1 for x in xs+zs)), 'tail_pair: all((x.denominator == 1 for x in xs + zs))')
    require((zs[0]==F(697*xs[0]-1039*b,576)), 'tail_pair: zs[0] == F(697 * xs[0] - 1039 * b, 576)')
    j=0
    for t in ts:
        require((zs[j]==F(697*xs[j]-1039*b,576)), 'tail_pair: zs[j] == F(697 * xs[j] - 1039 * b, 576)')
        require((zs[j]+7*b==F(205,256)*(ys[j]+7*b)), 'tail_pair: zs[j] + 7 * b == F(205, 256) * (ys[j] + 7 * b)')
        j+=t+2
    require((len(v)==K and sum(v)==A), 'tail_pair: len(v) == K and sum(v) == A')
    require((min(zs)>0), 'tail_pair: min(zs) > 0')
    require((max(zs)<=F(697,768)*max(xs)<max(xs)), 'tail_pair: max(zs) <= F(697, 768) * max(xs) < max(xs)')
    require((prim_period(v)>1), 'tail_pair: prim_period(v) > 1')
    require(((prim_period(v),max(zs))<(prim_period(e),max(xs))), 'tail_pair: (prim_period(v), max(zs)) < (prim_period(e), max(xs))')
    require((all(3*zs[i]+b==2**v[i]*zs[(i+1)%K] for i in range(K))), 'tail_pair: all((3 * zs[i] + b == 2 ** v[i] * zs[(i + 1) % K] for i in range(K)))')
    W,V=prefix(e),prefix(v)
    C=[w*x for w,x in zip(W,xs)];H=[w*x for w,x in zip(V,zs)]
    require((action(DEN,V,A)==action(NUM,W,A)), 'tail_pair: action(DEN, V, A) == action(NUM, W, A)')
    require((action(DEN,H,A)==action(NUM,C,A)), 'tail_pair: action(DEN, H, A) == action(NUM, C, A)')
    require((2**A!=(-2)**K), 'tail_pair: 2 ** A != (-2) ** K')  # DEN is a unit in the full cyclic algebra.
    return dict(tails=ts,K=K,A=A,count_gcd=gcd(K,A),D=D,b=b,
                E=D//gcd(D,b),source_word=e,target_word=v,
                source_rank=[prim_period(e),str(max(xs))],
                target_rank=[prim_period(v),str(max(zs))],
                intermediate_denominators=sorted({y.denominator for y in ys}),
                max_ratio=str(max(zs)/max(xs)),
                start_source=str(xs[0]),start_target=str(zs[0]))


def main():
    # Symbolic second-stage cocycle; its denominator is the constant -512.
    B=[2,1];P=B+B+[2];Q=MOVES[3]
    def phi(w):
        return sp.expand((8-Z**2)*polynomial(w).as_expr()
                         -(Z+4)*(2**sum(w)-Z**len(w)))
    require((phi(P)==-512), 'tail_pair: phi(P) == -512')
    require((sp.expand(phi(Q)+2*(256+64*Z-Z**5))==0), 'tail_pair: sp.expand(phi(Q) + 2 * (256 + 64 * Z - Z ** 5)) == 0')
    require((phi(B+B)==0), 'tail_pair: phi(B + B) == 0')
    coeff=domination()
    specs=[[3],[2]+[3]*5,[2]+[3]*6,[2]+[3]*14,[2,2,2]+[3]*15,
           [2,2]+[3]*28]
    rng=random.Random(1323)
    for n in range(6,22):
        k2=max(1,n//8)
        ts=[2]*k2+[3]*(n-k2)
        rng.shuffle(ts);specs.append(ts)
    rows=[r for ts in specs if (r:=fixture(ts)) is not None]
    require((any(r['count_gcd']==1 for r in rows)), "tail_pair: any((r['count_gcd'] == 1 for r in rows))")
    require((any(r['count_gcd']%2==1 and r['count_gcd']>1 for r in rows)), "tail_pair: any((r['count_gcd'] % 2 == 1 and r['count_gcd'] > 1 for r in rows))")
    require((any(r['E']%25==0 and r['intermediate_denominators']==[5] for r in rows)), "tail_pair: any((r['E'] % 25 == 0 and r['intermediate_denominators'] == [5] for r in rows))")
    out=dict(numerator=str(NUM.as_expr()),denominator=str(DEN.as_expr()),
             contraction='697/768',boundary='(697*x-1039*b)/576',
             domination=coeff,fixtures=rows)
    (ROOT/'tail_pair.json').write_text(json.dumps(out,indent=2)+'\n')
    for r in rows[:5]:
        print('K,A',r['K'],r['A'],'g',r['count_gcd'],'E',r['E'],
              'intermediate',r['intermediate_denominators'],'ratio',r['max_ratio'],flush=True)
    print('PASS',len(rows),'literal integer descents with every forcing/cofactor row')


if __name__=='__main__':
    main()
