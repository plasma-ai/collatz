"""First test of same-odd-count shorter inverse rewrites.

For a prescribed forward odd-exponent word a, its endpoint modulo 3^k
does not depend on the source. Search all positive inverse exponents with
the same odd count and smaller total cost, keeping exact congruences.
This is a finite search, never a completeness assertion outside its cap.
"""
from itertools import product
from fractions import Fraction
from time import monotonic
import json

blocks=((1,1,2,1,2),(1,2,1,1,2))

def affine(a):
    c=0; total=0
    for e in a:
        c=3*c+2**total;total+=e
    return 3**len(a),c,2**total

def shorter(a, extra=0, max_nodes=2000000):
    k=len(a); A=sum(a); _,C,D=affine(a)
    # This residue is exact for every original source with the word a.
    mod=3**k;r=C*pow(D,-1,mod)%mod
    budget=A-1+extra
    stack=[(r,mod,0,())];nodes=0;wins=[]
    while stack:
        x,m,cost,rev=stack.pop();nodes+=1
        if nodes>max_nodes:raise RuntimeError('declared search cap exhausted')
        left=k-len(rev)
        if not left:
            wins.append(dict(a=list(reversed(rev)),cost=cost))
            continue
        if x%3==0:continue
        parity=1 if x%3==2 else 2
        cap=budget-cost-(left-1)
        # Odd inverse source is automatic for actual odd endpoint once integral.
        for b in range(parity,cap+1,2):
            nx=((2**b*x-1)//3)%(m//3)
            stack.append((nx,m//3,cost+b,rev+(b,)))
    return dict(nodes=nodes,wins=wins)

def literal(n,a):
    path=[n]
    for e in a:
        v=3*path[-1]+1
        if v%(2**e) or (v//2**e)%2==0:
            raise RuntimeError('literal odd exponent mismatch')
        path.append(v//2**e)
    return path

rows=[];start=monotonic()
for J in range(1,9):
    totals=0;hits=[]
    for es in product((0,1),repeat=J):
        a=tuple(e for bit in es for e in blocks[bit])
        rec=shorter(a);totals+=rec['nodes']
        if rec['wins']:
            p,c,d=affine(a)
            # The source congruence ensures all prescribed odd valuations.
            n=((d-c)*pow(p,-1,2*d))%(2*d)
            if n==0:n=2*d
            origin=literal(n,a)
            verified=[]
            for cand in rec['wins']:
                b=cand['a'];q,e,f=affine(b)
                y=Fraction(f*origin[-1]-e,q)
                if y.denominator!=1:raise RuntimeError('integrality guard failed')
                if y>0:
                    alternative=literal(int(y),b)
                    if alternative[-1]!=origin[-1]:raise RuntimeError('merger failed')
                    verified.append(dict(b=b,n=n,y=int(y),gain=str(Fraction(d,f))))
            hits.append(dict(es=es,wins=verified,formal_count=len(rec['wins'])))
    rows.append(dict(J=J,words=2**J,nodes=totals,hits=hits))
    print(json.dumps(rows[-1]),flush=True)
print(json.dumps(dict(seconds=monotonic()-start)))
