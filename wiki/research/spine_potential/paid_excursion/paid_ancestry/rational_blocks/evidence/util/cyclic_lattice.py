"""Exact cyclic inverse witness and its fully admitted native source.

These are finite moving-source obstructions to a uniform bound.
"""

from fractions import Fraction as F
from math import lcm, log

from flint import fmpq_poly
from hankel_paid import need, original, native, replay


def run():
    rows=[]
    for m in (64,128,256,512):
        state=987654321
        a=[]
        for _ in range(m):
            state=(1664525*state+1013904223)%(2**32)
            a.append((state>>31)&1)
        f=fmpq_poly(a)
        modulus=fmpq_poly([-1]+[0]*(m-1)+[1])
        g,u,v=f.xgcd(modulus)
        need(f*u+modulus*v==g,"cyclic Bezout identity")
        if g!=1:
            rows.append({"m":m,"period":a,"invertible":False,"gcd":str(g)})
            continue
        cc=[F(str(u[j])) for j in range(m)]
        C=lcm(*(x.denominator for x in cc))
        b=[int(C*x) for x in cc]
        need(all(sum(a[i]*b[(j-i)%m] for i in range(m))==C*int(j==0)
                 for j in range(m)),"integer cyclic inverse")
        # A_(m,2m) contains two copies of this invertible cyclic Hankel bank.
        # Every integral right inverse AB=C' I requires C | C'.
        # Consequently (C'+sum|B|)^2/C' >= C.
        refuted=C*81**m>512**m
        word=[0]+(a*3)[:3*m-1]
        source=original(word,9,8,0)
        literal=native(source,word,9,8,0)
        endpoint=replay(source,word,9,8,0)[-1]
        row={"m":m,"period":a,"C":C,"inverse_coefficients":b,
             "C_bits":C.bit_length(),"log_C_over_m":log(C)/m,
             "refutes_uniform_cost_at_threshold":refuted,
             "v0":source,"vN":endpoint,"native":literal}
        rows.append(row)
    return rows
