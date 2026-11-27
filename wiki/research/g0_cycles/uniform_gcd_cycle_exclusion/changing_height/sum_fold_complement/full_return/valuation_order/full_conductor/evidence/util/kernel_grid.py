"""First tests of a single-conductor form of the full kernel/grid test."""
import importlib.util
import json
import random
from fractions import Fraction
from math import gcd
from pathlib import Path

SOURCE = Path(__file__).resolve().parents[3] / 'source_clocks/evidence/util/units.py'
spec = importlib.util.spec_from_file_location('held_units', SOURCE)
units = importlib.util.module_from_spec(spec)
spec.loader.exec_module(units)


def kernel(data,p=3):
    info = data['info']
    B = 1 << data['H']
    r = len(info)
    numerator=denominator=1
    K=0
    vertex=0
    for _ in range(r):
        i=(vertex+1)%r
        nxt=(i+1)%r
        d=B*B*(1 << (info[i]['T']+info[nxt]['T']))
        n=p**(info[i]['m']+info[vertex]['m'])
        K=n*K+denominator*info[i]['R']
        numerator*=n
        denominator*=d
        vertex=nxt
    if vertex:
        raise ArithmeticError('Skip-two return')
    return K


def check(H,blocks,p=3,f=1):
    data=units.build(H,blocks,multiplier=p,forcing=f)
    if data is None:
        return None
    B=1 << H
    a=sum(z['A'] for z in data['info'])
    t=sum(z['m'] for z in data['info'])
    D=(1 << a)-p**t
    M=(1 << a)+p**t
    N=abs(D*M)
    gd=gcd(D,B+1)
    gm=gcd(M,B-1)
    g=gd*gm
    if gcd(data['C'],(1 << a)+B*p**t) != g:
        raise ArithmeticError('Aligned guard product')
    Q=N//g
    K=kernel(data,p)
    predicted=Q//gcd(Q,f*K)
    denominators={x[k].denominator for x in data['vertices'] for k in ('l','sig')}
    if denominators!={predicted}:
        raise ArithmeticError(('Full conductor mismatch',H,blocks,p,f,denominators,predicted))
    qd=abs(D)//gd
    qm=M//gm
    for vertex in data['vertices']:
        if (vertex['l']+B*vertex['sig']).denominator != qd//gcd(qd,f*K):
            raise ArithmeticError('Complete sum conductor')
        if (vertex['l']-B*vertex['sig']).denominator != qm//gcd(qm,f*K):
            raise ArithmeticError('Complete difference conductor')
    normalized=[Fraction(g,data['C'])*x['u'] for x in data['vertices']]
    if {x.denominator for x in normalized}!={predicted}:
        raise ArithmeticError('Normalized unit denominator mismatch')
    if (predicted==1) != ((f*K)%Q==0):
        raise ArithmeticError('Scalar divisibility')
    return dict(H=H,blocks=blocks,p=p,f=f,t=t,a=a,g= g,Q=Q,
                predicted_denominator=predicted,
                minimum_normalized=str(min(normalized)),
                minimum_unit=str(min(x['u'] for x in data['vertices'])))


def main():
    rng=random.Random(233803)
    counts={}
    examples=[]
    for p,f in ((3,1),(3,-1),(5,1),(3,59)):
        accepted=0
        for _ in range(400):
            h=rng.randrange(1,9)
            blocks=[]
            for _ in range(rng.choice((1,3,5,7))):
                word=[rng.randrange(1,5) for _ in range(rng.randrange(0,6))]
                word.append(h+rng.randrange(1,5))
                blocks.append(word)
            row=check(h,blocks,p,f)
            if row is not None:
                accepted+=1
        counts[f'{p},{f}']=accepted
    counts['3,-1,chosen']=0
    for h in range(2,9):
        for r in (1,3):
            row=check(h,[[1]*(4*h+j-1)+[h+1] for j in range(r)],3,-1)
            if row is None:
                raise ArithmeticError('Expected positive minus-map return')
            counts['3,-1,chosen']+=1
    examples.append(check(2,[[1,1,3]],3,59))
    examples.append(check(1,[[1,1,1,2]]*4+[[2]]*13))
    examples.append(check(42,[[2]*8+[1]*74+[43]]))
    if examples[0]['predicted_denominator'] != 1:
        raise ArithmeticError('Forcing-59 ordinary control')
    if Fraction(examples[1]['minimum_normalized'])<=1:
        raise ArithmeticError('Held H1 real-ceiling countercontrol')
    return dict(counts=counts, examples=examples)
