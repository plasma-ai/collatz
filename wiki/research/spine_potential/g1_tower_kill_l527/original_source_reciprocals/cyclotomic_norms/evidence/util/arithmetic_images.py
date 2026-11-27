"""Complete bounded-disk branching, contrasted with greedy local rounding.

Every completed domain retains every allowed next algebraic value; duplicate
values have identical future constraints, so exact image deduplication is
valid. A stated state cap reports an unevaluated domain, never a beam result.
"""

from fractions import Fraction as F
from math import isqrt, log2
from pathlib import Path
import json

from util import arithmetic_lifts as c


def ceil_sqrt(x):
    x = F(x)
    n = isqrt(x.numerator // x.denominator)
    if n*n < x:
        n += 1
    return n


def full_disk(alpha, phi, C, b, s, radius2):
    nearest, distance = c.full_coset(alpha, phi, C, b, s)
    base = nearest[0][1]
    if c.norm(base) > radius2:
        return []
    step = c.scale(2**b, c.mul(c.eta_power(s), c.THETA))
    center = c.scale(-1,c.div(base,step))
    u,v = map(F,center)
    normalized = radius2/c.norm(step)
    q0 = v.numerator//v.denominator
    qbound = ceil_sqrt(4*normalized/11)+1
    pbound = ceil_sqrt(normalized)+1
    outputs = []
    for q in range(q0-qbound,q0+qbound+2):
        if F(11,4)*(q-v)**2 > normalized:
            continue
        midpoint = u+(q-v)/2
        p0 = midpoint.numerator//midpoint.denominator
        for p in range(p0-pbound,p0+pbound+2):
            error = c.add(center,(-p,-q))
            if c.norm(error) > normalized:
                continue
            correction = c.add(base,c.mul(step,(p,q)))
            beta = c.add(alpha,c.mul(phi,correction))
            c.require(c.norm(correction) <= radius2, "entire complex correction disk")
            c.require(all(c.modf(z,2**b)==0 for z in c.div(c.add(beta,(C,0)),phi)),
                      "every disk element has full binary contact")
            c.require(c.pi_mod(c.div(beta,phi),s)==0,
                      "every disk element has full ternary contact")
            outputs.append(beta)
    c.require(len(outputs)==len(set(outputs)), "local coset parameterization is injective")
    c.require(all(beta in outputs for beta,_ in nearest), "every closest tie is retained")
    return outputs


def tree(x0,k,b,s,initial,weight=5,cap=50000):
    C=x0+1
    blocks=c.source.orbit_blocks(x0,600)
    selected=blocks[3:3+k]
    a,tail=c.source.window_data(blocks,3,3+k-1)
    G=c.source.vp(a.denominator,3)
    if initial<0 or initial>c.source.vp(C+a):
        return dict(C=C,k=k,b=b,s=s,initial=initial,evaluated=True,final_count=0)
    states={(a,F(0)):()}
    counts=[]
    edges=0
    collisions=0
    for j,block in enumerate(selected):
        L,T,r=block['L'],block['L']+block['E'],block['r']
        m=L-G+j*s-c.source.vp(2**r-1,3)
        phi=c.scale(F(2**(initial+j*b)*(2**r-1),3**L),c.eta_power(m))
        literal=F(2**T*(2**r-1),3**L)
        radius2=weight*weight*literal*literal/c.norm(phi)
        next_states={}
        for alpha in sorted(states):
            outputs=full_disk(alpha,phi,C,b,s,radius2)
            edges+=len(outputs)
            for beta in outputs:
                collisions+=beta in next_states
                if beta not in next_states:
                    correction=c.div(c.add(beta,c.scale(-1,alpha)),phi)
                    c.require(F(correction[0]).denominator==1
                              and F(3*correction[1]).denominator==1,
                              "stored original lift belongs to full correction module")
                    next_states[beta]=states[alpha]+(correction,)
            if len(next_states)>cap:
                return dict(C=C,k=k,b=b,s=s,initial=initial,evaluated=False,
                            reason="complete state budget exceeded",stage=j)
        states=next_states
        counts.append(len(states))
    rows=[]
    for alpha in sorted(states):
        row=c.norm_price(alpha,C)
        row.update(alpha=[str(z) for z in alpha],
                   source_lift=[[str(z) for z in correction] for correction in states[alpha]])
        rows.append(row)
    roots=sum(row['root'] for row in rows)
    nonroots=[r for r in rows if not r['root']]
    best=max(nonroots,key=lambda r:F(r['ratio'])) if nonroots else None
    greedy=c.bulk_trial(x0,3,[b]*k,[s]*k,[weight]*k,initial)
    result=dict(C=C,k=k,b=b,s=s,initial=initial,evaluated=True,
                final_count=len(states),counts=counts,edges=edges,collisions=collisions,
                roots=roots,best=best,greedy=greedy)
    if nonroots:
        c.require(F(best['ratio'])<=C*C,"entire tree preserves original integer floor")
    if greedy['affordable'] and not greedy['root']:
        c.require(best is not None and F(best['ratio'])>=F(greedy['ratio']),
                  "complete tree contains the entire greedy trajectory")
    return result


def compute():
    c.CHECKS = 0
    rows=[]
    for x0 in (27,2**16-1):
        for k in (2,4):
            for b,s in ((1,1),(1,2),(2,1)):
                base=c.bulk_trial(x0,3,[b]*k,[s]*k,[5]*k)
                for initial in range(max(0,base['initial']),max(0,base['initial'])+3):
                    rows.append(tree(x0,k,b,s,initial))
    # A repeated nearest-lattice reduction need not multiply its radius.
    vertex=(F(8,11),F(5,11))
    for _ in range(8):
        radius,winners=c.nearest_O(vertex)
        c.require((0,0) in winners and radius==c.R2,"stationary nearest-point control")
        vertex=c.add(vertex,(0,0))
    for p in (3,5):
        u,v=F(3*p-1,4*p-1),F(2*p-1,4*p-1)
        norm_p=lambda a,b:a*a-a*b+p*b*b
        radius=F(p*p,4*p-1)
        c.require(norm_p(u,v)==radius,"exact ternary/quinary lattice radius")
        c.require(min(norm_p(u-i,v-j) for i in range(-3,4) for j in range(-3,4))==radius,
                  "ternary/quinary complete nearest-point control")
        c.require(1/radius==F(4*p-1,p*p),"generic gain ceiling respects multiplier change")
    result=dict(checks=c.CHECKS,rows=rows)
    return result
