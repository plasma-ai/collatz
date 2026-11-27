"""Complete bivariate formal gcd of a parity word, before (X,Y)=(3,2).

A_w(X,Y)=X^O-Y^L; E_w=sum_(zero i)Y^i X^(ones after i).
Compute the cyclotomic factors of A dividing E via grouped monomials.
This differs explicitly from formal gcd in a specialized stage alphabet.
"""
from collections import defaultdict
from functools import lru_cache
from itertools import product
from math import gcd
from pathlib import Path
import json
import sympy as sp

from .content import word_data, require


@lru_cache(None)
def cyclo(m):
    t=sp.Symbol('t')
    p=sp.Poly(sp.cyclotomic_poly(m,t),t,domain=sp.ZZ)
    return tuple(int(p.nth(i)) for i in range(p.degree()+1))


def divisible(coefficients, divisor):
    c=list(coefficients)
    n=len(divisor)-1
    for i in range(len(c)-1,n-1,-1):
        a=c[i]
        if a:
            for j,b in enumerate(divisor):
                c[i-n+j]-=a*b
    return not any(c[:n])


def formal(w):
    L,O=len(w),w.count('1')
    require(L>0 and O>0,'domain')
    d=gcd(L,O)
    o,l=O//d,L//d
    groups=defaultdict(lambda:[0]*(d+1))
    after=O
    for i,bit in enumerate(w):
        if bit=='1':
            after-=1
        else:
            q,r=divmod(after,o)
            groups[(r,i+q*l)][q]+=1
    factors=[]
    for m in range(1,d+1):
        if d%m==0 and all(divisible(c,cyclo(m)) for c in groups.values()):
            factors.append(m)
    x,y=3**o,2**l
    G=1
    for m in factors:
        c=cyclo(m)
        n=len(c)-1
        G*=sum(a*x**i*y**(n-i) for i,a in enumerate(c))
    *_,g,k,nn=word_data(w)
    require(g%G==0,'formal evaluation divides numerical content',(w,factors))
    return dict(L=L,O=O,d=d,factors=factors,formal_bits=G.bit_length(),
                numerical_bits=g.bit_length(),residual_bits=(g//G).bit_length(),
                G=G,g=g,residual=g//G,group_count=len(groups),
                singleton_groups=sum(sum(c)==1 for c in groups.values()))


def direct_check(w):
    X,Y=sp.symbols('X Y')
    O,L=w.count('1'),len(w)
    after=O
    e=0
    for i,b in enumerate(w):
        if b=='1': after-=1
        else: e+=Y**i*X**after
    actual=sp.Poly(sp.gcd(X**O-Y**L,e),X,Y,domain=sp.QQ).monic()
    row=formal(w)
    o,l=O//row['d'],L//row['d']
    G=sp.Integer(1)
    for m in row['factors']:
        c=cyclo(m); n=len(c)-1
        G*=sum(a*X**(o*i)*Y**(l*(n-i)) for i,a in enumerate(c))
    require(actual==sp.Poly(G,X,Y,domain=sp.QQ).monic(),'direct symbolic gcd',w)


def retained():
    from . import fixtures as old
    out={}
    inputs=json.loads((Path(__file__).resolve().parents[1] / 'assets/crosslevel_slow.json').read_text())
    for selector in ('de_bruijn','thue_morse'):
        stages=old.growing.make_slow(34**2+40,selector)
        rows=[]
        for row in inputs[selector]:
            j,mid,end=row['start'],row['mid'],row['end']
            vals={}
            for label,lo,hi in (('u',j,mid),('v',mid,end),('uv',j,end)):
                got=formal(''.join(x[3] for x in stages[lo:hi]))
                vals[label]={k:v for k,v in got.items() if k not in ('G','g','residual')}
                if got['g'].bit_length()<80: vals[label]['g']=got['g']
                if got['residual'].bit_length()<80: vals[label]['residual']=got['residual']
            rows.append(dict(start=j,mid=mid,end=end,**vals))
        out[selector]=rows
    params=old.contact.prefix_test(4)['parameters']
    stages=[old.growing.local_stage([j+8,j+9,j+10,j+8+c],e)
            for j,(c,e) in enumerate(params)]
    rows=[]
    for row in json.loads((Path(__file__).resolve().parents[1] / 'assets/crosslevel_distinct.json').read_text())['distinct_tail']:
        got=formal(''.join(x[3] for x in stages[row['start']:row['end']]))
        rows.append(dict(start=row['start'],end=row['end'],
                         **{k:v for k,v in got.items() if k not in ('G','g')}))
    out['distinct_tail']=rows
    return out
