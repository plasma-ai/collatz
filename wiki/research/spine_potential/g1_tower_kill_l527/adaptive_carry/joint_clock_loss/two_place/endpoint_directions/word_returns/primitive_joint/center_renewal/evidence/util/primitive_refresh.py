"""Repair raw-unit reduction by allowing every primitive content divisor.

Two independent primitive cores span every rational direction. The exact
adjugate representation records all coefficients and common content.
For each fixed primitive residual k prime to six, a modular-inverse scan
computes the largest possible denominator-bound margin over ALL positive
primitive pairs, with no coefficient or numerator cutoff.
"""
from fractions import Fraction as F
from math import gcd
from pathlib import Path
import contextlib
import io
import json
import sys
import time

BASE = Path(__file__).resolve().parents[3]
sys.path.insert(0,str(BASE/'packet_trees/evidence/util'))
sys.path.insert(0,str(BASE/'complete_centers/evidence/util'))
from common import records, hist, v, lg, out
from common import require
from complete_grid import cover
HERE = Path(__file__).resolve().parents[1] / 'output'


def representation(v1,v2,vnew):
    x1,y1=v1
    x2,y2=v2
    x,y=vnew
    delta=x1*y2-x2*y1
    require(delta and gcd(x, y) == 1, 'primitive_refresh: delta and gcd(x, y) == 1')
    A=x*y2-x2*y
    B=x1*y-x*y1
    g=gcd(gcd(A,B),delta)
    a,b,d=A//g,B//g,delta//g
    if d<0:
        a,b,d=-a,-b,-d
    require(gcd(a, b) == 1 and d > 0 and (delta % d == 0), 'primitive_refresh: gcd(a, b) == 1 and d > 0 and (delta % d == 0)')
    require(a * x1 + b * x2 == d * x and a * y1 + b * y2 == d * y, 'primitive_refresh: a * x1 + b * x2 == d * x and a * y1 + b * y2 == d * y')
    require(gcd(a * x1 + b * x2, a * y1 + b * y2) == d, 'primitive_refresh: gcd(a * x1 + b * x2, a * y1 + b * y2) == d')
    rawQ=a*(x1-y1)+b*(x2-y2)
    require(rawQ == d * (x - y), 'primitive_refresh: rawQ == d * (x - y)')
    require(F(x, out(x - y)) == F(a * x1 + b * x2, d // out(d) * out(rawQ)), 'primitive_refresh: F(x, out(x - y)) == F(a * x1 + b * x2, d // out(d) * out(rawQ))')
    return dict(a=a,b=b,content=d,determinant=delta,
                coefficient_height=max(abs(a),abs(b)),raw_residual=rawQ,
                x=x,y=y,Q=x-y)


def envelope(N,S,k):
    """Exact maximum of 2^min(v2 x,N) 3^min(v3 y,S)/(y k).

    Domain: x,y positive coprime integers with |x-y|=k, gcd(k,6)=1.
    A cell u,z chooses the least positive t with y=3^z t,
    t=-eps*k*3^(-z) mod 2^u, gcd(t,k)=1, x=y+eps*k>0.
    Minimal t maximizes the cell's lower valuation factor. The cell of
    each pair's exact capped valuations proves global completeness.
    """
    require(k > 0 and gcd(k, 6) == 1, 'primitive_refresh: k > 0 and gcd(k, 6) == 1')
    bestn,bestd=0,1
    best=None
    p3=[3**z for z in range(S+1)]
    skip=0
    for u in range(N+1):
        mod=1<<u
        inv3=0 if mod==1 else pow(3,-1,mod)
        inv=1%mod
        for z in range(S+1):
            base=(k*inv)%mod
            for eps in [-1,1]:
                residue=base if eps==-1 else (-base)%mod
                lower=1 if eps==1 else (k+1+p3[z]-1)//p3[z]
                t=residue+max(0,(lower-residue+mod-1)//mod)*mod
                while gcd(t,k)!=1:
                    t+=mod
                    skip+=1
                den=t*k
                if mod*bestd>bestn*den:
                    bestn,bestd=mod,den
                    best=dict(u=u,z=z,eps=eps,t=t)
            inv=(inv*inv3)%mod
    require(best, 'primitive_refresh: best')
    u,z,eps,t=(best[s] for s in ['u','z','eps','t'])
    y=p3[z]*t
    x=y+eps*k
    require(min(x, y) > 0 and gcd(x, y) == 1 and (abs(x - y) == k), 'primitive_refresh: min(x, y) > 0 and gcd(x, y) == 1 and (abs(x - y) == k)')
    actual=F(2**min(v(x,2),N)*3**min(v(y,3),S),y*k)
    require(actual == F(bestn, bestd), 'primitive_refresh: actual == F(bestn, bestd)')
    return dict(N=N,S=S,k=k,cells=2*(N+1)*(S+1),coprimality_skips=skip,
                factor=str(actual),margin=lg(actual.numerator)-lg(actual.denominator),
                winner=dict(x=x,y=y,**best))


full=[]
for name,original,es in records():
    ms,ns,ss=hist(es)
    started=time.monotonic()
    ans=[envelope(ns[-1],ss[-1],k) for k in [1,5,527]]
    full.append(dict(name=name,M=ms[0],N=ns[-1],S=ss[-1],envelopes=ans,
                     root_bound=ns[-1]-lg(ms[0]+1)))
    print(name,'envelopes',[round(a['margin'],6) for a in ans],
          'seconds',round(time.monotonic()-started,3),flush=True)


# Exact finite correspondence to unrestricted primitive refresh on small words.
prior=json.loads((HERE/'ray_refresh.json').read_text())
wordmap={name:es for name,original,es in records()}
comparisons=[]
all_rep_checks=0
for old in prior['complete']:
    name,p=old['name'],old['p']
    ms,ns,ss=hist(wordmap[name])
    j=p+1
    with contextlib.redirect_stdout(io.StringIO()):
        cov=cover(name,ms[0],ms[j],ns[j],ss[j])
    cheapest={}
    max_content=0
    for z in cov['witnesses']:
        q=F((1<<ns[j])*z['b0'],3**ss[j]*z['r0'])
        r=representation(*old['seeds'],(q.numerator,q.denominator))
        require(gcd(abs(z['Q']), 6) == 1, "primitive_refresh: gcd(abs(z['Q']), 6) == 1")  # the full cover is in the interior
        require(out(z['Q']) == 1 if abs(z['Q']) == 1 else out(z['Q']) > 1, "primitive_refresh: out(z['Q']) == 1 if abs(z['Q']) == 1 else out(z['Q']) > 1")
        k=abs(z['Q'])
        if k not in cheapest or z['W']<cheapest[k]['center']['W']:
            cheapest[k]=dict(center=z,representation=r)
        max_content=max(max_content,r['content'])
        all_rep_checks+=1
    best=cov['best']
    row=dict(name=name,p=p,j=j,N=ns[j],S=ss[j],
             primitive_unit_best=cheapest.get(1),
             global_best=cheapest[abs(best['Q'])],
             primitive_unit_attains_global=1 in cheapest and cheapest[1]['center']['W']==best['W'],
             distinct_residuals=sorted(cheapest),max_content=max_content,
             paid_witnesses=len(cov['witnesses']))
    comparisons.append(row)
    print('PRIMITIVE',name,p,'unit global',row['primitive_unit_attains_global'],
          'global Q',best['Q'],'max gcd',max_content,flush=True)


# Independent brute force includes at least a least positive primitive point
# for each congruence class (gcd restriction has period k).
smallchecks=0
for N in range(1,6):
    for S in range(1,5):
        for k in [1,5,7,11]:
            e=envelope(N,S,k)
            limit=(1<<N)*3**S*k+k+1
            brute=max(F(2**min(v(y+eps*k,2),N)*3**min(v(y,3),S),y*k)
                      for y in range(1,limit+1)
                      for eps in [-1,1]
                      if y+eps*k>0 and gcd(y,k)==1)
            require(brute == F(e['factor']), "primitive_refresh: brute == F(e['factor'])")
            smallchecks+=1

# A small coefficient at each large-prefix point need not have small total
# height. All matrices are unimodular and every vector remains primitive.
growth=[]
x,y,N=1,1,0
sum_heights=0.0
for i in range(1,65):
    x,y=(1<<i)*x+y,x
    N+=i
    require(gcd(x, y) == 1 and x >= 1 << N and (x < 1 << N + 2), 'primitive_refresh: gcd(x, y) == 1 and x >= 1 << N and (x < 1 << N + 2)')
    sum_heights+=lg(x)
    if i in [4,8,16,32,64]:
        growth.append(dict(i=i,N=N,point_height=lg(x),last_matrix_height=i,
                           total_matrix_height=N,sum_point_heights=sum_heights,
                           exact_sum_clock=i*(i+1)*(i+2)//6))

(HERE/'primitive_refresh.json').write_text(json.dumps(dict(full=full,comparisons=comparisons,
    representation_checks=all_rep_checks,small_exhaustive_checks=smallchecks,
    unimodular_height_control=growth),indent=2)+'\n')
print('all adjugate representations',all_rep_checks,'brute force envelopes',smallchecks,flush=True)
