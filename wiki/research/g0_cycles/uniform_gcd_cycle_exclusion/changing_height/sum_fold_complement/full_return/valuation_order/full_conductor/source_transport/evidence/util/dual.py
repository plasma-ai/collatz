"""Replay the exact radius certificate without an optimizer or NumPy.

The data contain only rational dual vectors for rotation representatives
of nonempty reset masks. All inequalities are regenerated here.
"""
from fractions import Fraction as F
from pathlib import Path
import json


def need(condition,message):
    if not condition:
        raise ArithmeticError(message)


def canonical(mask,h):
    full=(1<<h)-1
    return min(((mask>>j)|(mask<<(h-j)))&full for j in range(h))


def inequalities(h,mask):
    nv=3*h+1; out=[];rhs=[]
    def row(terms,b=0):
        v=[F(0)]*nv
        for j,x in terms:v[j]+=F(x)
        out.append(v);rhs.append(F(b))
    row([(h+j,1) for j in range(h)],1)
    for j in range(h):row([(h+j,1),(j,F(-8,5))])
    for j in range(h):
        row([(j,1),((j+1)%h,1),(2*h+j,-1),(3*h,-1)])
    for j in range(h):
        if mask & (1<<j):row([(2*h+(j+1)%h,1),(h+j,F(-3,8))])
        else:row([(2*h+(j+1)%h,1),(2*h+j,-1),(h+j,-1),(j,1)])
    return out,rhs


def check_certificates(data):
    result=[]
    need([case['h'] for case in data]==list(range(4,11)),'all seven intended source cases')
    for case in data:
        h=case['h'];floor=F(case['floor']);certs={c['mask']:c for c in case['certificates']}
        need(len(certs)==len(case['certificates']),'unique reset representatives')
        required={canonical(mask,h) for mask in range(1,1<<h)}
        need(set(certs)==required,'complete reset-mask coverage')
        minimum=None
        for mask,cert in certs.items():
            rows,rhs=inequalities(h,mask)
            dual=[F(0)]*len(rows)
            for i,value in cert['dual']:
                need(0<=i<len(rows) and dual[i]==0,'valid unique dual coordinate')
                dual[i]=F(value)
            nu=F(cert['nu']);need(max(dual)<=0,'dual signs')
            for v in range(3*h+1):
                cost=F(int(v==3*h))
                contribution=sum(weight*row[v] for weight,row in zip(dual,rows))
                if v<h:contribution+=nu
                need(contribution<=cost,f'dual coefficient h={h}, mask={mask}, variable={v}')
            lower=nu+sum(weight*b for weight,b in zip(dual,rhs))
            need(lower==F(cert['lower']) and lower>=floor,'claimed dual lower bound')
            minimum=lower if minimum is None else min(minimum,lower)
        result.append(dict(h=h,masks=(1<<h)-1,representatives=len(required),
                           exact_lower=str(minimum),retained_lower=str(floor)))
    return result


def fringe(h,power,end=4000):
    # log2[hX/(X-Y)]/b < 1/power. At fixed n the left side decreases
    # with b, and both necessary lower bounds on b are retained.
    first=35*h+1;tested=0
    for n in range(first,end+1):
        Y=3**n;b=max(Y.bit_length(),n+35*h)
        if b>=2*n:continue
        X=1<<b;D=X-Y
        need(h**power*X**(power-1)<D**power,f'finite fringe h={h}, n={n}, b={b}')
        tested+=1
    # Held L328 consequence: X/(X-Y)<541*n^(133/10).
    # Raise to 10*power, and bound X>3^n.
    need(3**(10*end)>(h*541)**(10*power)*end**(133*power),'exact infinite-tail base')
    # The derivative of the logarithmic ratio is positive since ln(3)>1.
    need(10*end>133*power,'positive logarithmic derivative')
    return dict(h=h,first=first,last=end,tested=tested,exceptions=[],
                uniform_error_upper=f'1/{power}',tail_base=end)
