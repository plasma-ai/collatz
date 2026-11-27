"""Exact same-source transport and finite inverse-dictionary controls."""
from fractions import Fraction as F
from math import gcd, log2
import random
from .checks import require as need
from .words import affine, valuation as v2

def trajectory(n, a=3, b=1, limit=2000):
    states=[];bits=[];seen={};x=n
    for _ in range(limit):
        if x in seen:
            return states,bits,seen[x]
        seen[x]=len(states);states.append(x);v=x%2;bits.append(v)
        x=(a*x+b)//2 if v else x//2
    return states,bits,None


def transport_tests():
    rng=random.Random(47031)
    output=[];checks=0
    for n,a,b in [(1,3,1),(3,3,1),(27,3,1),(21845,3,1),
                  (2**30,3,1),(1410123943,3,1),(-5,3,1),(-17,3,1),
                  (5,3,-1),(7,5,1)]:
        states,bits,cycle=trajectory(n,a,b)
        A0=1;B0=0;q0=1;best=None;largest_content=0
        for t,(x,v) in enumerate(zip(states,bits)):
            need(A0*n+B0==q0*x,'one original source')
            N=5+(t%11);q=1<<N
            for _ in range(3):
                u=rng.randrange(1,32)
                vv=(-u*x)%q+q*rng.randrange(3)
                aa=A0*u;bb=B0*u+q0*vv
                g=gcd(aa,bb);M=N+t-v2(g)
                aa//=g;bb//=g
                val=aa*n+bb
                need(val==0 or v2(val)>=M,'exact pullback precision')
                # The inverse of the odd-local pullback sends every original
                # congruence pair to an odd-denominator local pair.
                h=rng.randrange(1,32)
                z=(-n*h)%(q*q0)
                local_u=F(h,A0);local_v=(F(z)-B0*local_u)/q0
                need(local_u.denominator%2 and local_v.denominator%2,
                     'odd-local inverse coordinates')
                w=(local_u*x+local_v)/q
                need(w.denominator%2,'odd-local inverse congruence')
                if n>=1 and b==1:
                    S=F(B0,A0)
                    cap=F(n+S,1+S)
                    gain=F(2)**M/(aa+bb)
                    need(aa>0 and bb>=0 and gain<=cap,
                         'source-dependent cone cap')
                    # Before individual content removal the ratio transports
                    # by the correct weighted local height, not u+v.
                    raw_gain=F(q*q0,A0*u+B0*u+q0*vv)
                    need(raw_gain==F(q,F(A0+B0,q0)*u+vv),
                         'weighted-height transport')
                    if best is None or gain>best:best=gain
                    largest_content=max(largest_content,g//2**v2(g))
                checks+=1
            B0=a**v*B0+b*v*q0;A0*=a**v;q0*=2
        output.append(dict(n=str(n),a=a,b=b,distinct_steps=len(states),
                           cycle_start=cycle,complete=cycle is not None,
                           largest_odd_content=str(largest_content),
                           best_gain=None if best is None else str(best)))
    return dict(checks=checks,sources=output)


def dictionary_packing():
    out=[]
    cases=[('depth12_even1',3,(1,2),(1,)),
           ('depth12_even12',3,(1,2),(1,2)),
           ('depth23_even1',3,(2,3),(1,)),
           ('five_depth12_even1',5,(1,2),(1,)),
           ('depth12_even123',3,(1,2),(1,2,3))]
    for label,a,depths,evens in cases:
        blocks=[[1]*d+[0]*e for d in depths for e in evens]
        m=len(blocks);pressure=sum((F(1,a**sum(w)) for w in blocks),F(0))
        words=[[]]
        finite=[]
        for k in range(1,6):
            words=[prefix+w for prefix in words for w in blocks]
            X=5000;possible=set();majorant=F(0)
            for word in words:
                p,B,q=affine(word,a,1)
                residue=(B*pow(q,-1,p))%p
                possible.update(range(residue or p,X+1,p))
                majorant+=F(X,p)+1
            need(majorant==X*pressure**k+m**k,'word pressure product')
            need(len(possible)<=majorant,'direct inverse residue count')
            finite.append(dict(k=k,X=X,represented=len(possible),
                               pressure_bound=str(majorant)))
        delta=None if pressure>=1 else log2(m)/log2(F(m,pressure))
        out.append(dict(label=label,a=a,depths=depths,even_lengths=evens,
                        alphabet=m,pressure=str(pressure),
                        counting_exponent=delta,finite=finite))
    return out


def backward_full_units():
    # The d=1 maps with e=1,...,4 have enough freedom to choose a
    # predecessor prime to 3 for every endpoint prime to 3. Their inverse
    # residue sets therefore remain the full unit set at every level.
    output=[]
    for E in (2,3,4):
        residues={0};mod=1;counts=[]
        for k in range(1,10):
            mod*=3
            residues={(3*r+1)*pow(2**(e+1),-1,mod)%mod
                      for r in residues for e in range(1,E+1)}
            need(all(r%3 for r in residues),'all endpoints are ternary units')
            if E==4:need(len(residues)==2*3**(k-1),'complete unit cover')
            counts.append(dict(k=k,count=len(residues),modulus=mod))
        output.append(dict(even_length_cap=E,counts=counts))
    # Positive, ordinary predecessors; all chosen odd heads have depth one.
    examples=[]
    for y in (1,5,7,11,17,101,1001):
        need(y%2 and y%3,'unit odd target')
        x=y;es=[];chain=[x]
        for _ in range(20):
            options=[]
            for e in range(1,5):
                num=2**(e+1)*x-1
                if num%3:continue
                z=num//3
                if z%3 and (z+1)%4==2:options.append((z,e))
            need(options,'unit positive predecessor exists')
            z,e=min(options);need(z>0,'positive predecessor')
            x=z;es.append(e);chain.append(x)
        examples.append(dict(target=y,predecessor=str(x),even_lengths=es,
                             states=list(map(str,chain))))
    return dict(residue_sets=output,positive_histories=examples)


def run():
    return dict(transport=transport_tests(), dictionary_packing=dictionary_packing(),
                backward_units=backward_full_units())
