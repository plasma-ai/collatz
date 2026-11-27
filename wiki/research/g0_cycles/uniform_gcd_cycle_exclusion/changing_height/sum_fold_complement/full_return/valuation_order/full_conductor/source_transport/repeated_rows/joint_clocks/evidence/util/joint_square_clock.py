"""Exact joint 4,9 subgroup condition for a two-copy actual denominator.

-1 in <4,9> modulo d is stronger than every prime being 1 mod4.
Only the 2-primary projection is needed; the odd exponent kills every
odd component. This is a necessary arithmetic condition, not a source.
"""
from math import lcm
from pathlib import Path
import json


def need(ok,msg):
    if not ok:raise ArithmeticError(msg)


def factors(n):
    fs={};p=2
    while p*p<=n:
        while n%p==0:
            fs[p]=fs.get(p,0)+1;n//=p
        p=3 if p==2 else p+2
    if n>1:fs[n]=1
    return fs


def inspect(d):
    fs=factors(d)
    lam=lcm(*(p**(e-1)*(p-1) for p,e in fs.items()))
    odd=lam
    while odd%2==0:odd//=2
    g4,g9=pow(4,odd,d),pow(9,odd,d)
    powers={};x=1;i=0
    while x not in powers:
        need(i<1000000,'2-primary order cap')
        powers[x]=i;x=x*g4%d;i+=1
    need(x==1,'cyclic subgroup closure')
    y=1;j=0;hit=None
    while True:
        if (-y)%d in powers:
            ii=powers[(-y)%d]
            b,n=odd*ii,odd*j
            if b==0:b+=lam
            if n==0:n+=lam
            need((pow(4,b,d)+pow(9,n,d))%d==0,'full joint exponent witness')
            hit=dict(b=b,n=n)
            break
        y=y*g9%d;j+=1
        need(j<1000000,'2-primary order cap')
        if y==1:break
    return dict(d=d,factors=fs,lambda_value=lam,odd_projection_exponent=odd,
                projected_order4=len(powers),projected9_steps=j,
                joint_admissible=hit is not None,witness=hit)


def main():
    rows=[inspect(d) for d in (5,17,85,257,4369,21845,616318177,2147483647)]
    need(next(r for r in rows if r['d']==21845)['joint_admissible'] is False,
         'the entire additive counterfamily has this forbidden divisor')
    need(pow(3,128,257)==256 and pow(2,8,257)==256,'exact dyadic clocks modulo257')
    need(all(r['joint_admissible'] for r in rows if r['d'] in (5,17,85,257,4369)),
         'the joint condition is not a blanket exclusion of square-root denominators')
    return rows
