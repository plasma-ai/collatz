"""Check the exact ternary clock and same-half-return root on held sources."""
from pathlib import Path
from fractions import Fraction as F
from math import gcd
import sys,json

HERE=Path(__file__).resolve().parent
from seed_distance import need,val
from relocation import rotated_build


def inspect(row):
    H=row['H'];B=1<<H;f=row['f'];C=f*(B-1);d=row['d']
    gamma=row['gamma'];n=len(gamma);b=sum(gamma);rev=set(row['rev'])
    need(C%d==0 and gcd(d,6)==1,'actual denominator')
    g=C//d
    phases,_=rotated_build(H,gamma*2,rev)
    W=[f*(l-B*s) for l,s in phases]
    need(all(w.denominator==1 for w in W),'ordinary W')
    W=[int(w) for w in W]
    groups=row['fields'];checked=interior=0
    for j,group in enumerate(groups):
        cut,A,N=group['cut'],group['A'],group['N']
        Np=groups[(j-1)%len(groups)]['N']
        U=(W[cut]-W[cut+n])//(1<<(A+1))
        V=(W[cut]+W[cut+n])//2
        need(U%g==V%g==0,'exact denominator scaling')
        u,v=U//g,V//g
        need(val(u,3)==0 and val(v,3)==Np,'exact ternary clock')
        w0,w1=W[cut]//g,W[cut+n]//g
        need(gcd(w0*w1,d)==1,'both actual units')
        r=w1*pow(w0,-1,d)%d
        eps=(-1)**sum((cut+i)%(2*n) in rev for i in range(n))
        expected=eps*pow(3,n,d)*pow(2,-b,d)%d
        need(r==expected and (r*r+1)%d==0,'actual half-return root with phase sign')
        need((u+r*pow(2,-A,d)*v)%d==0,'first-order adjacent-unit congruence')
        checked+=1
        for k in range(1,N):
            i=(cut+k)%(2*n)
            mean=F(W[i]+W[(i+n)%(2*n)],2*g)
            need(mean.denominator==1 and val(int(mean),3)==0,'interior normalized mean is a ternary unit')
            interior+=1
    return dict(H=H,d=d,groups=checked,interior=interior)


def main(held):
    rows=[inspect(r) for r in held]
    summary=dict(sources=len(rows),groups=sum(r['groups'] for r in rows),
                 interior_ternary_units=sum(r['interior'] for r in rows),
                 exact_ternary_and_same_root=True)
    return dict(summary=summary,rows=rows)
