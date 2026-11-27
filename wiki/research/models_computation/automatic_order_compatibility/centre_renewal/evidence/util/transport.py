"""Carry an indexed divisibility budget through two distinct literal blocks.

The family u=(0,0,1,1,1,1) has, in the fixed low context x=4*A,
g(A)=(81*A+65)/64. An inverse-centre stack pays u^r followed by s halvings.
This is a finite-path certificate, not an all-input terminating rewrite.
"""

from fractions import Fraction
from pathlib import Path
import json

from .checks import require, path, v2


HERE=Path(__file__).resolve().parent
U=(0,0,1,1,1,1)


def valuation(x):
    x=Fraction(x)
    require(x and x.denominator%2,'nonzero odd-denominator budget')
    return v2(x.numerator)


def carry(r):
    return 65*(81**r-64**r)//17


def preimage(r):
    return Fraction(-carry(r),81**r)


def construct(r,s):
    modulus=81**r
    multiplier=64**r*2**s
    C=carry(r)
    require(17*C==65*(81**r-64**r),'integer geometric carry')
    b=C*pow(multiplier,-1,modulus)%modulus
    if b%2==0:b+=modulus
    # The extra even modulus keeps b odd and ensures a positive start.
    b+=2*modulus
    A=(multiplier*b-C)//modulus
    B=2**s*b
    require(A>0 and b>0 and b%2==1,'positive ordinary source')
    require(modulus*A+C==64**r*B,'same source endpoint identity')
    require(valuation(A-preimage(r))==6*r+s,'initial stack budget')
    tops=[A]
    budgets=[6*r+s]
    actual=[4*A]
    current=A
    for left in range(r,0,-1):
        p=path(4*current,U)
        require(p[-1]%4==0,'fixed low context')
        current=p[-1]//4
        require(valuation(current-preimage(left-1))==6*(left-1)+s,
                'transported budget spends exactly six')
        actual.extend(p[1:]);tops.append(current);budgets.append(6*(left-1)+s)
    require(current==B,'literal u repetitions')
    for left in range(s,0,-1):
        p=path(4*current,(0,))
        require(p[-1]%4==0,'halving preserves this low context')
        current=p[-1]//4
        require(valuation(current)==left-1,'zero-centre budget spends one')
        actual.extend(p[1:]);tops.append(current);budgets.append(left-1)
    require(current==b and actual[-1]==4*b>1,'terminal remains unabsorbed')
    require(len(actual)==6*r+s+1,'literal clock')
    return dict(r=r,s=s,A=A,B=B,b=b,source=4*A,target=4*b,
                initial_centre=str(preimage(r)),tops=tops,budgets=budgets,
                path=actual)


def verify():
    rows=[construct(r,s) for r in (1,2,3,8,16,64)
                         for s in (1,2,7,32,64)]
    tau=Fraction(-65,17)
    recharge=[]
    for row in rows:
        if row['r']!=1:continue
        A,B=row['A'],row['B']
        before=[valuation(A-tau),valuation(A)]
        after=[valuation(B-tau),valuation(B)]
        require(before==[6,0] and after==[0,row['s']],
                'arbitrary recharge invisible to the two displayed old budgets')
        recharge.append(dict(s=row['s'],A=A,B=B,before=before,after=after))
    report=dict(literal_families=rows,recharge=recharge,
                standing='Exact same-integer finite path tests; no global rank or coverage')
    return report
