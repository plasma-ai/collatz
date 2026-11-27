"""Symbolic finishing-head supplier; all query branches are retained."""
from fractions import Fraction as Q
import exact_heads as E

def supplier(g,t):
    v=Q(0)
    for l in g: v=E.F[l](v)
    ag=sum(E.AB[l][0] for l in g); bg=sum(E.AB[l][1] for l in g)
    for ah,h in E.zero_spectrum(v.numerator,v.denominator.bit_length()-1):
        bh=sum(E.AB[l][1] for l in h)
        d=(bh-ah)-(bg-ag)
        rem=t+ag-ah
        if rem<0: continue
        vv=Q(2)**(d-1)
        j=E.head(vv.numerator,vv.denominator.bit_length()-1,2-2*d)
        if j is None: continue
        return {'tail':g,'reset':h,'d':d,'tail_V':rem,'cycle_finish':j,
                'charge_gain':3-2*d-sum(E.C[l] for l in j)}
    return None
