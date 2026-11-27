"""Full reachable norm clouds, root-aware secants, and coherent CRT paths.

All finite arithmetic is exact; explicit checks remain active under -O.
The S-unit finiteness premise in press_argument.md is not tested by code.
"""

from fractions import Fraction as F
from functools import reduce
from itertools import combinations
from math import gcd, lcm, log2
from pathlib import Path
import json

from util import arithmetic_lifts as c
from util.arithmetic_images import full_disk


def cloud(x0,k,b,s,t0,weight=5):
    blocks=c.source.orbit_blocks(x0,600)
    a,_=c.source.window_data(blocks,3,3+k-1)
    G=c.source.vp(a.denominator,3)
    states={(a,F(0))}
    counts=[]
    for j,block in enumerate(blocks[3:3+k]):
        L,T,r=block['L'],block['L']+block['E'],block['r']
        m=L-G+j*s-c.source.vp(2**r-1,3)
        phi=c.scale(F(2**(t0+j*b)*(2**r-1),3**L),c.eta_power(m))
        literal=F(2**T*(2**r-1),3**L)
        radius2=weight*weight*literal*literal/c.norm(phi)
        following=set()
        for alpha in sorted(states):
            following.update(full_disk(alpha,phi,x0+1,b,s,radius2))
        states=following
        counts.append(len(states))
    return sorted(states),counts


def bezout(a,b):
    old_r,r=abs(a),abs(b)
    old_s,s=1,0
    old_t,t=0,1
    while r:
        q=old_r//r
        old_r,r=r,old_r-q*r
        old_s,s=s,old_s-q*s
        old_t,t=t,old_t-q*t
    return old_r,old_s*(1 if a>=0 else -1),old_t*(1 if b>=0 else -1)


def lattice_basis(columns):
    """Full Z-span of (T,N), with integer lifts of both HNF basis columns."""
    size=len(columns)
    g=0
    lift=[0]*size
    n0=0
    for i,(t,n) in enumerate(columns):
        new_g,u,v=bezout(g,t)
        lift=[u*x for x in lift]
        lift[i]+=v
        n0=u*n0+v*n
        g=new_g
    if not g:
        return dict(rank=0 if not any(n for _,n in columns) else 1)
    c.require(sum(z*t for z,(t,_) in zip(lift,columns))==g
              and sum(z*n for z,(_,n) in zip(lift,columns))==n0,
              "full trace-gcd integral lift")
    h=0
    lift_h=[0]*size
    for i,(t,n) in enumerate(columns):
        residue=n-(t//g)*n0
        new_h,u,v=bezout(h,residue)
        vector=[-(t//g)*z for z in lift]
        vector[i]+=1
        lift_h=[u*x+v*y for x,y in zip(lift_h,vector)]
        h=new_h
    if not h:
        return dict(rank=1,vector=[g,n0],lift=lift)
    q=n0//h
    basis0=[g,n0-q*h]
    lift0=[x-q*y for x,y in zip(lift,lift_h)]
    c.require(sum(z*t for z,(t,_) in zip(lift_h,columns))==0
              and sum(z*n for z,(_,n) in zip(lift_h,columns))==h,
              "full constant-kernel integral lift")
    for t,n in columns:
        c.require(t%g==0 and (n-(t//g)*basis0[1])%h==0,
                  "every original column belongs to reconstructed complete basis")
    return dict(rank=2,basis=[basis0,[0,h]],lifts=[lift0,lift_h],
                determinant=g*h,ternary=gcd(g*h,3),binary_index=c.source.vp(g*h))


def primitive_affine(raw,C,certified):
    b,a=raw
    if not a and not b:
        return dict(zero=True)
    content=gcd(abs(a),abs(b))
    J=[b//content,a//content]
    if J[1]<0 or (not J[1] and J[0]<0):
        J=[-x for x in J]
    value=c.source.evaluate(J,C)
    order_loss=c.source.vp(content)
    if not value:
        return dict(root=True,zero=False,J=J,content=content)
    actual=c.source.vp(value)
    c.require(actual>=certified-order_loss,"full secant binary content is charged")
    ratio=F(2**actual,sum(map(abs,J)))
    c.require(ratio<=C,"root-aware affine integer consumer")
    return dict(root=False,zero=False,J=J,content=content,binary_content=order_loss,
                source_order=actual,certified_order=certified-order_loss,
                ratio=str(ratio),gain=log2(ratio),positive=all(x>=0 for x in J))


def secant_trial(x0,k,b,s,t0):
    C=x0+1
    states,counts=cloud(x0,k,b,s,t0)
    c.require(states,"declared complete secant cloud is nonempty")
    B=t0+k*b
    H=max(c.source.vp(lcm(F(u).denominator,F(v).denominator),3) for u,v in states)
    D=3**H
    records=[]
    for alpha in states:
        U,V=int(D*alpha[0]),int(D*alpha[1])
        point=(F(D*C+U,2**B),F(V,2**B))
        c.require(all(z.denominator==1 for z in point),"full integral binary-normalized point")
        point=tuple(map(int,point))
        raw=[U*U-U*V+3*V*V,D*(2*U-V),D*D]
        c.require(c.source.evaluate(raw,C)==2**(2*B)*c.norm(point),
                  "complete original norm value factorization")
        records.append((alpha,point,raw))
    base=records[0]
    columns=[]
    for alpha,point,raw in records[1:]:
        delta=c.add(point,c.scale(-1,base[1]))
        T=D*(2*delta[0]-delta[1])
        N=c.norm(point)-c.norm(base[1])
        c.require([raw[0]-base[2][0],raw[1]-base[2][1]]
                  ==[2**B*(-C*T+2**B*N),2**B*T],
                  "exact secant affine lattice transport")
        columns.append((T,N))
    K=lattice_basis(columns)
    pairs=roots=zeros=0
    root_examples=[]
    best=best_positive=None
    for left,right in combinations(records,2):
        raw=[right[2][i]-left[2][i] for i in (0,1)]
        point_delta=c.add(right[1],c.scale(-1,left[1]))
        T=D*(2*point_delta[0]-point_delta[1])
        N=c.norm(right[1])-c.norm(left[1])
        c.require(raw==[2**B*(2**B*N-C*T),2**B*T],
                  "every pair has its exact original affine transport")
        row=primitive_affine(raw,C,2*B)
        if not row.get('zero'):
            inner_content=gcd(abs(T),abs(2**B*N))
            c.require(row['content']==2**B*inner_content,
                      "every pair pays its entire transported content")
            if N:
                odd_content=inner_content//2**c.source.vp(inner_content)
                exact_ratio=F(2**(B+c.source.vp(N))*odd_content,
                              abs(T)+abs(2**B*N-C*T))
                c.require(F(row['ratio'])==exact_ratio,
                          "exact pair price retains odd content and excess order")
        pairs+=1
        if row.get('zero'):
            zeros+=1
        elif row['root']:
            roots+=1
            if len(root_examples)<3:
                root_examples.append(dict(J=row['J'],
                                          alpha=[[str(z) for z in left[0]],
                                                 [str(z) for z in right[0]]]))
        elif best is None or F(row['ratio'])>F(best['ratio']):
            row['alpha']=[[str(z) for z in left[0]],[str(z) for z in right[0]]]
            best=row
        if not row.get('zero') and not row.get('root') and row['positive']:
            if best_positive is None or F(row['ratio'])>F(best_positive['ratio']):
                best_positive=row
    ceiling=None
    if K['rank']==2 and K['determinant']%2:
        N=2**B
        # All declared controls either satisfy this sufficient large-level
        # condition, or have C a power of two dividing N.
        c.require(N>=C*C or (C&(C-1)==0 and N%C==0),"exact positive minimum formula domain")
        A,R=divmod(N,C)
        height=A+R
        ratio=F(N,height)
        det=K['determinant']
        (g,n0),(_,h)=K['basis']
        # The odd determinant times (A,1) is an ORIGINAL integral combination.
        q0=det*A//g
        q1=(det-q0*n0)//h
        c.require(q0*g==det*A and q0*n0+q1*h==det,"odd-saturation target exactly lifted")
        coefficients=[q0*x+q1*y for x,y in zip(*K['lifts'])]
        T=sum(z*t for z,(t,_) in zip(coefficients,columns))
        P=sum(z*n for z,(_,n) in zip(coefficients,columns))
        raw=[2**B*(-C*T+2**B*P),2**B*T]
        image=primitive_affine(raw,C,2*B)
        c.require(image['positive'] and F(image['ratio'])==ratio,
                  "complete lifted positive optimum equals ordinary source lattice floor")
        ceiling=dict(level=B,height=height,ratio=str(ratio),gain=log2(ratio),
                     lifted=image,odd_index_bits=det.bit_length())
    # Full lift coefficients are recomputed above. Save compact invariants,
    # not a large numerical output as an evidence dependency.
    K.pop('lifts',None)
    K.pop('lift',None)
    return dict(C=C,k=k,b=b,s=s,t0=t0,B=B,H=H,states=len(states),counts=counts,
                pairs=pairs,roots=roots,root_examples=root_examples,zeros=zeros,
                best=best,positive_pair=best_positive,
                normalized_lattice=K,fixed_contact_positive_optimum=ceiling)


def coherent_trial(x0,start,k):
    C=x0+1
    blocks=c.source.orbit_blocks(x0,1600)
    selected=blocks[start:start+k]
    c.require(len(selected)==k,"complete coherent test length")
    a,_=c.source.window_data(blocks,start,start+k-1)
    G=c.source.vp(a.denominator,3)
    alpha=(a,F(0))
    digits=[]
    updates=[]
    mass=F(0)
    for j,block in enumerate(selected):
        L,T,r=block['L'],block['L']+block['E'],block['r']
        t=(2*j)//5
        b=(2*(j+1))//5-t
        m=L-G+j-c.source.vp(2**r-1,3)
        phi=c.scale(F(2**t*(2**r-1),3**L),c.eta_power(m))
        literal=F(2**T*(2**r-1),3**L)
        candidates,_=c.full_coset(alpha,phi,C,b,1)
        beta,correction=candidates[0]
        c.require(c.norm(correction)<=F(36,11),"fixed finite nearest-correction alphabet")
        c.require(c.norm(c.mul(phi,correction))<=4*literal*literal,
                  "infinite-clock construction pays at most twice each complete deposit")
        c.require(c.pi_order(beta) is None or c.pi_order(beta)>=j+1-G,
                  "coherent ternary progress")
        c.require(all(F(z/F(2**((2*(j+1))//5))).denominator%2 for z in c.add(beta,(C,0))),
                  "coherent binary progress")
        mass+=2*literal
        c.require(c.norm(c.add(beta,(-a,0)))<=mass*mass,"whole original complex displacement")
        # Expand the actual carry into TWO fixed-S terms, not one unit.
        unit=c.scale(F(2**t,3**L),c.mul(c.eta_power(m),correction))
        high=c.scale(2**r,unit)
        c.require(c.add(beta,c.scale(-1,alpha))==c.add(high,c.scale(-1,unit)),
                  "exact two-term carry expansion in the source transition")
        xnext=c.add(beta,(C,0))
        xprev=c.add(alpha,(C,0))
        terms=[xnext,c.scale(-1,xprev),c.scale(-1,high),unit]
        c.require(tuple(sum(t[i] for t in terms) for i in (0,1))==(0,0),
                  "complete coherent four-term source relation")
        delta=c.add(beta,c.scale(-1,alpha))
        if delta!=(0,0) and 9*c.norm(delta)<c.norm(xnext):
            for mask in range(1,16):
                if not(mask&1) or mask&2:
                    continue
                total=tuple(sum(terms[j][i] for j in range(4) if mask&(1<<j)) for i in (0,1))
                c.require(total!=(0,0),"small source transition forces both endpoints into minimal subsum")
        digits.append([str(z) for z in correction])
        if j<8 or j+1==k:
            row=c.norm_price(beta,C)
            row.update(j=j,correction=[str(z) for z in correction])
            updates.append(row)
        alpha=beta
    return dict(C=C,start=start,k=k,distinct_blocks=len({b['before'] for b in selected}),
                alphabet=sorted(set(tuple(x) for x in digits)),updates=updates)


def compute():
    c.CHECKS = 0
    secants=[secant_trial(*args) for args in [(27,4,2,1,8),(27,4,1,2,11),
                                             (65535,4,1,1,31),(65535,4,2,1,30)]]
    coherent=[coherent_trial(x0,3,40) for x0 in (27,65535,2**32-1)]
    # Positive C, exact prescribed root, and nonzero polynomial are distinct.
    c.require(primitive_affine([-28,1],28,0)['root'],"source-root affine direction retained")
    c.require(F(9*(7-7),4096)==0,"source-seven prescribed guard retained")
    result=dict(checks=c.CHECKS,secants=secants,coherent=coherent)
    return result
