"""Exact finite pole-event and reset-packet test on original annuli."""
from fractions import Fraction


def v2(x):
    if x==0: return None
    if isinstance(x,Fraction):
        return v2(x.numerator)-v2(x.denominator)
    return (abs(x)&-abs(x)).bit_length()-1


def trajectory(start,H,c=1):
    x=start; A=0; b=0
    rows=[]
    for t in range(H+1):
        q=x&1
        a=v2(x+c)
        pole=Fraction(-(b+c*(1<<t)),3**A)
        lam=Fraction(1<<t,3**A)
        reset=0 if q else v2(x//2+c)
        rows.append({'x':x,'A':A,'a':a,'pole':pole,'lam':lam,'q':q,'reset':reset})
        if t<H:
            x=(3*x+c)//2 if q else x//2
            b=3*b+c*(1<<t) if q else b
            A+=q
    for t,row in enumerate(rows[:-1]):
        nxt=rows[t+1]
        wanted=row['pole'] if row['q'] else row['pole']-c*row['lam']
        if nxt['pole']!=wanted: raise RuntimeError(('pole recurrence',start,t,c))
        if v2(Fraction(start)-row['pole'])!=t+row['a']:
            raise RuntimeError(('pole valuation',start,t,c))
        if nxt['a']-row['a']!=-row['q']+row['reset']:
            raise RuntimeError(('valuation reset',start,t,c))
    return rows
