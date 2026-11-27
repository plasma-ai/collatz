"""Exact first-generation test of the multiplier-five adelic analogue.
It does NOT bound the sum over all side generations.
"""
from fractions import Fraction as F

def need(p,m):
    if not p: raise RuntimeError(m)

def row(j):
    e=3+4*j
    m=(2**(e+2)+3)//5
    need(5*m==2**(e+2)+3 and m%2==1,'one-odd tree element')
    r=(-m+2**(e+1))%5
    if not r:
        return e,m,r,F(0)
    i=next(i for i in range(4) if 2**i*r%5==4)
    c=F(5,4)*F(1,2**e)
    weight=F(1,2**i)/(1-F(1,16))
    return e,m,r,c*weight
def first_generation():
    rows = [row(j) for j in range(10)]
    for j in range(5):
        need(rows[j+5][2] == rows[j][2], 'residue period five')
        need(rows[j+5][3] == rows[j][3]/16**5, 'geometric period')
    return sum((r[3] for r in rows[:5]), F(0))/(1-F(1,16**5))
