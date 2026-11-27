"""Bounded state-dependent affine test for B9/8, lookahead two blocks.
Four context slots 00,01,10,11 are allowed at most three distinct affine
states. Every emitted edge has length <=7. Original guards remain separate.
"""
from itertools import product
from fractions import Fraction as F
from pathlib import Path
import json,time
import z3
OUT=Path(__file__).resolve().parents[1]/'output'
def dep(w):
    c=0
    for k,b in enumerate(w):c=3*c if b=='1' else c+2**k
    return c
def q(x):x=F(x);return z3.Q(x.numerator,x.denominator)
def f(x):return F(x.numerator_as_long(),x.denominator_as_long())
words=[''.join(w) for l in range(8) for w in product('01',repeat=l)]
a=[z3.Real('a'+str(i)) for i in range(4)];b=[z3.Real('b'+str(i)) for i in range(4)]
s=z3.Solver();s.set(timeout=45000)
s.add(*[x>0 for x in a]);s.add(a[0]<1)
# Four contexts have at most three distinct affine coordinate pairs.
s.add(z3.Or(*[z3.And(a[i]==a[j],b[i]==b[j]) for i in range(4) for j in range(i+1,4)]))
rows=[]
for i,k in product(range(4),range(2)):
    label=i//2;j=2*(i%2)+k;c=[4,6][label]
    opts=[]
    for w in words:
        L=len(w);O=w.count('1');A=F(3**O,2**L);B=F(dep(w),2**L)
        opts.append(z3.And(a[j]*q(F(9,8))==q(A)*a[i],a[j]*q(F(c,8))+b[j]==q(A)*b[i]+q(B)))
    s.add(z3.Or(*opts));rows.append((i,k,j))
t=time.monotonic();ans=s.check();out=dict(scope='lookahead two, <=3 distinct maps, edge lengths 0..7, positive slopes, a00<1',answer=str(ans),seconds=time.monotonic()-t)
if ans==z3.sat:
    mod=s.model();aa=[f(mod.eval(x)) for x in a];bb=[f(mod.eval(x)) for x in b]
    out.update(a=list(map(str,aa)),b=list(map(str,bb)),edges=[])
    for i,k,j in rows:
        good=[]
        for w in words:
            L=len(w);O=w.count('1');A=F(3**O,2**L);B=F(dep(w),2**L)
            if aa[j]*F(9,8)==A*aa[i] and aa[j]*F([4,6][i//2],8)+bb[j]==A*bb[i]+B:good.append(w)
        if len(good)!=1:raise AssertionError(('nonunique edge',i,k,j,good))
        out['edges'].append([i,k,j,good[0]])
if ans==z3.unknown:out['reason']=s.reason_unknown()
(OUT/'context_atlas.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2),flush=True)

from core import require
require(ans==z3.unsat, "bounded rational context system is unsatisfiable; unknown is failure")
