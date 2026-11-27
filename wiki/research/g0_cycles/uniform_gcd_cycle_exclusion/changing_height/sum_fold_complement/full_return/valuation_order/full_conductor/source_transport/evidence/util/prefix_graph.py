"""Exact outgoing-residue graph on one fixed integral sum loop.

For forcing one the proof bounds the vertex count by 2**(h-1).
The generic changed-forcing implementation retains every representative
in the real interval and therefore also supplies inhabited controls.
"""
from fractions import Fraction as F
from itertools import product
from math import ceil, floor, gcd
from pathlib import Path
import json
from paired import need, numerator, period


def rational_mod(x, modulus):
    x=F(x)
    need(gcd(x.denominator,modulus)==1,'rational residue denominator')
    return x.numerator*pow(x.denominator,-1,modulus)%modulus


def graph(H, gamma, f=1, allow_rational_sum=False):
    B,c=2**H,2**H-1
    n,b=len(gamma),sum(gamma)
    X,Y=2**b,3**n
    high=[j for j,e in enumerate(gamma) if e>H]
    need(high and high[-1]==n-1 and X>Y and f>0,'graph domain')
    need(period(gamma)==n,'primitive sum word')
    z=F(f*numerator(gamma),X-Y)
    zs=[]
    q=z
    for e in gamma:
        zs.append(q)
        q=(3*q+f)/2**e
    need(q==z,'sum closure')
    sums=[(B+1)*q for q in zs]
    if not allow_rational_sum and any(q.denominator != 1 for q in sums):
        return dict(H=H,gamma=gamma,f=f,status='actual sum is nonintegral')
    need(all(rational_mod(q,2)==1 for q in sums),'odd rational sums')
    radius=c*z
    lo,hi=floor(-radius)+1,ceil(radius)-1
    vertices=set()
    raw=[]
    mod=2*X
    for flags in product((False,True),repeat=len(high)-1):
        rev={j for j,on in zip(high[:-1],flags) if on}
        A,C,P=1,0,0
        for j,e in enumerate(gamma):
            s=-1 if j in rev else 1
            A,C=s*3*A,s*(3*C-f*c*2**P)
            P+=e
        residue=((X-C)*pow(A,-1,mod))%mod
        first=ceil(F(lo-residue,mod))
        last=floor(F(hi-residue,mod))
        need(last-first<10000,'control graph allocation cap')
        for q in range(first,last+1):
            W=residue+mod*q
            raw.append(W)
            if rational_mod(sums[0]-W-2*B,4*B)==0:
                vertices.add(W)
    if f==1:
        need(radius<X and len(raw)<=2**(len(high)-1),'forcing-one vertex theorem')
    edges={}
    for W0 in sorted(vertices):
        W=W0
        flags=[]
        pairs=[]
        for j,e in enumerate(gamma):
            S=sums[j]
            ell,sig=(S+W)/2,(S-W)/(2*B)
            need(rational_mod(ell,2)==1 and rational_mod(sig,2)==1
                 and 0<sig<ell<B*B*sig,'inverse odd rational cone')
            if not allow_rational_sum:
                need(ell.denominator==sig.denominator==1,'ordinary inverse phases')
            pairs.append((ell,sig))
            num=3*W-f*c
            if num%2**e or not ((num//2**e)%2):
                break
            v=num//2**e
            valid=[]
            for flip in ((False,True) if e>H else (False,)):
                nxt=-v if flip else v
                Snext=sums[(j+1)%n]
                if rational_mod(Snext-nxt-2*B,4*B)==0 and abs(nxt)<c*zs[(j+1)%n]:
                    valid.append((nxt,flip))
            need(len(valid)<=1,'full grid determines reversal flag')
            if not valid:
                break
            W,flip=valid[0]
            flags.append(flip)
        else:
            if W in vertices:
                edges[W0]=dict(to=W,flags=flags,pairs=pairs)
    cycles=[]
    done=set()
    for start in sorted(vertices):
        path=[]
        pos={}
        W=start
        while W in edges and W not in pos and W not in done:
            pos[W]=len(path)
            path.append(W)
            W=edges[W]['to']
        if W in pos:
            cyc=path[pos[W]:]
            flags=[flag for w in cyc for flag in edges[w]['flags']]
            r=sum(flags)
            row=dict(W=cyc,k=len(cyc),reversals=r,odd_reversals=bool(r%2))
            if r%2:
                side=0
                words=[[],[]]
                vals=[[],[]]
                for w in cyc:
                    for e,flip,pair in zip(gamma,edges[w]['flags'],edges[w]['pairs']):
                        words[side].append(e+H if flip else e)
                        words[1-side].append(e-H if flip else e)
                        vals[side].append(pair[0])
                        vals[1-side].append(pair[1])
                        side ^= flip
                literal=words[0]+words[1]
                orbit=vals[0]+vals[1]
                for i,(x,e) in enumerate(zip(orbit,literal)):
                    need(3*x+f==2**e*orbit[(i+1)%len(orbit)],'literal graph reconstruction')
                row.update(literal=literal,orbit=list(map(str,orbit)),
                           primitive=period(literal)==len(literal))
                beta=gamma*len(cyc)
                pp=[pair for w in cyc for pair in edges[w]['pairs']]
                WW=[pair[0]-B*pair[1] for pair in pp]
                zz=[(pair[0]+B*pair[1])/(B+1) for pair in pp]
                rev=[i for i,v in enumerate(flags) if v]
                XX,YY=X**len(cyc),Y**len(cyc)
                gD,gM=gcd(B+1,XX-YY),gcd(B-1,XX+YY)
                g,qD=gD*gM,(XX-YY)//gD
                units=[]
                for j,last in enumerate(rev):
                    start=(last+1)%len(beta)
                    end=rev[(j+1)%len(rev)]
                    m=(end-start)%len(beta)+1
                    Ab=sum(beta[(start+d)%len(beta)] for d in range(m))
                    v=F(g)*(pp[start][0]-pp[start][1])/((B*B-1)*2**(Ab-H))
                    direct=F(g)*(zz[start]+WW[start]/c)/(2*2**Ab)
                    need(v==direct,'SC unit from same sum/difference source')
                    need((qD*v).denominator==1,'actual qM-cancelled integral J')
                    units.append(v)
                row.update(qD=qD,min_v=str(min(units)),min_J=str(qD*min(units)))
                if f==1 and row['primitive']:
                    need(len(cyc)<=2**(len(high)-1),'cycle length bound')
            cycles.append(row)
        done.update(path)
    return dict(H=H,gamma=gamma,f=f,status='exact fixed-sum graph',
                sum_is_integral=all(q.denominator==1 for q in sums),
                allows_rational_sum=allow_rational_sum,
                sum_min=str(min(zs)),radius=str(radius),X=X,
                raw_representatives=raw,vertices=sorted(vertices),
                edges={str(w):dict(to=q['to'],flags=q['flags']) for w,q in edges.items()},
                cycles=cycles)


def t5_gamma(seed):
    y=seed
    ys=[]
    gamma=[]
    while not ys or y!=ys[0]:
        ys.append(y)
        z=3*y+5
        e=(z & -z).bit_length()-1
        gamma.append(e)
        y=z>>e
        need(len(ys)<=100,'fixed T5 control closure')
    cut=next(j for j,e in enumerate(gamma) if e>2)
    return gamma[cut+1:]+gamma[:cut+1]


def main():
    controls=[graph(2,[3],11),graph(1,[2],25),graph(1,[2],91),
              graph(4,[2,5],137)]
    need(any(c['k']==2 and c['primitive'] for c in controls[1]['cycles']),
         'forcing25 two-cycle recovered')
    need(any(c['k']==3 and c['primitive'] for c in controls[2]['cycles']),
         'forcing91 three-cycle recovered')
    sums=[dict(seed=seed,graph=graph(2,t5_gamma(seed))) for seed in (19,187,347)]
    need(all(not q['graph']['cycles'] for q in sums),'fixed T5 sums have no paired return')
    rational=graph(3,[6],67,allow_rational_sum=True)
    ordinary=graph(3,[6],67)
    need(ordinary['status']=='actual sum is nonintegral','ordinary sum filter retained')
    need(not rational['sum_is_integral'] and rational['cycles'][0]['W']==[7],
         'SC graph retains integral W with rational sum')
    need(rational['cycles'][0]['min_J']=='1','rational-sum SC normalization control')
    return dict(controls=controls,sum5_controls=sums,
                rational_sum_control=rational,ordinary_rejection=ordinary,
                scope='Exact graphs for the specified sums only; no uniform acyclicity assertion')
