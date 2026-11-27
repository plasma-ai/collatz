"""Power-retaining higher-order Newton products on the SAME actual cuts.

The normalized product at the source has exactly the precision of its deepest
factor. Clearing its normalization puts the earlier precision in the denominator
charge. This checks that particular nonlinear instrument, not all nonlinear ones.
"""

from util.checking import need
from fractions import Fraction as F
from pathlib import Path
import importlib.util
import json
import math

HERE=Path(__file__).resolve().parent
ROOT = next(p for p in HERE.parents if (p / 'pyproject.toml').is_file())
BASE=ROOT/'wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns'
spec=importlib.util.spec_from_file_location('newton_arithmetic',HERE/'divided_cuts.py')
a=importlib.util.module_from_spec(spec)
spec.loader.exec_module(a)
spec=importlib.util.spec_from_file_location('newton_periodic_guards',BASE/'power_separation/joint_residue_transfer/evidence/util/cuts.py')
cu=importlib.util.module_from_spec(spec)
spec.loader.exec_module(cu)




def val(q):
    q=F(q)
    need(q!=0,'nonzero rational')
    return a.v2(q.numerator)-a.v2(q.denominator)


def logq(q):
    return math.log2(abs(q.numerator))-math.log2(q.denominator)


def inspect(cs,qs,label):
    need(all(q<r for q,r in zip(qs,qs[1:])),'strict actual-cut nesting')
    rows=[]
    primitive=[1]
    for j,c in enumerate(cs):
        for i in range(j):
            need(val(c-cs[i])==qs[i],'earlier cut controls the distance')
        D=F(1)
        for i in range(j):
            D*=c-cs[i]
        s=sum(qs[:j])
        need(val(D)==s,'Newton denominator exact valuation')
        need(sum(qs[:j+1])-val(D)==qs[j],'normalized product precision equals final cut')
        # Primitive polynomial product of reduced linear factors.
        num,den=c.numerator,c.denominator
        nxt=[0]*(len(primitive)+1)
        for i,b in enumerate(primitive):
            nxt[i]-=b*num
            nxt[i+1]+=b*den
        g=0
        for b in nxt: g=math.gcd(g,b)
        primitive=[b//g for b in nxt]
        need(math.gcd(*primitive)==1,'primitive polynomial coefficients')
        rows.append(dict(order=j+1,deepest_precision=qs[j],
                         raw_product_precision=sum(qs[:j+1]),
                         normalization_v2=val(D),
                         normalized_precision=qs[j],
                         normalization_numerator_bits=abs(D.numerator).bit_length(),
                         normalization_denominator_bits=D.denominator.bit_length(),
                         primitive_polynomial_height_bits=math.log2(max(abs(b) for b in primitive))))
    return dict(label=label,rows=rows)


def main():
    out=[]
    for N in (122420,5334230,1215047510):
        w,ys,_=a.word_from_res(a.zres(N,480),480)
        w=w[:-1]
        cs=[a.phi(w[:i]) for i in range(1,len(w)+1)]
        source=pow(3,N,1<<480)
        qs=[a.v2res(source-a.fr2(c),480) for c in cs]
        out.append(inspect(cs,qs,f'power N={N}'))
    for label in ('weak_fake','strong_fake'):
        row=json.loads((BASE/f'terminal_bank/evidence/assets/{label}.json').read_text())
        U=int(row['U_hex'],16)
        w=[int(c) for c in row['word'][:24]]
        cs=[a.phi(w[:i]) for i in range(1,len(w)+1)]
        qs=[val(U-c) for c in cs]
        out.append(inspect(cs,qs,label+' first 24 cuts'))
    for u,n,C in (((2,3),58,68),((2,3),59,76),((2,2,3),151,268),
                  ((2,2,3),149,352),((2,2,3),213,940),((2,3,3),33,2512),((2,3,3),37,2044)):
        rec,z=cu.periodic_fixture(u,n,C)
        w=[int(c) for c in rec['future_word']]
        Q,E,o=(rec[k] for k in ('Q','E_u','o'))
        cs=[(7*Q*a.phi(w[:i])-7*Q+22*E)/(22*C) for i in range(1,len(w)+1)]
        qs=[val(3**(o*n)-c) for c in cs]
        out.append(inspect(cs,qs,f"period {''.join(map(str,u))}, n={n}, C={C}"))
    # Native negative cycle, and literal quinary prefix.
    for p,sgn,z,w,label in ((3,-1,4,[2]*12,'native negative cycle'),
                            (5,1,14743768,[3,3,2,2,2,3],'literal quinary prefix')):
        cs=[]
        qs=[]
        for i in range(1,len(w)+1):
            c=F(0)
            for d in reversed(w[:i]):
                c=(2**(d+1)*c-sgn*2**d)/p**d
            cs.append(c)
            qs.append(val(z-c))
        out.append(inspect(cs,qs,label))
    return out
