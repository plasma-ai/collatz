"""Direct replay of a non-greedy original-source witness and full CRT index."""

from fractions import Fraction as F
from pathlib import Path
import json

from util import arithmetic_lifts as c


def compute():
    c.CHECKS = 0
    for b in range(1,7):
        for s in range(1,7):
            first=c.scale(2**b,c.mul(c.eta_power(s),c.THETA))
            second=c.mul(first,(0,1))
            columns=[(x[0],3*x[1]) for x in (first,second)]
            c.require(all(F(z).denominator==1 for x in columns for z in x),
                      "both difference columns in the full fractional module")
            determinant=columns[0][0]*columns[1][1]-columns[1][0]*columns[0][1]
            c.require(abs(determinant)==2**(2*b)*3**s,
                      "full binary/ternary congruence index")
            for vector in (first,second):
                c.require(c.pi_mod(vector,s)==0,"full ternary kernel column")
                c.require(all(c.modf(z,2**b)==0 for z in vector),
                          "full binary kernel column")
    C=28
    blocks=c.source.orbit_blocks(C-1,100)
    selected=blocks[3:7]
    a,tail=c.source.window_data(blocks,3,6)
    G=c.source.vp(a.denominator,3)
    alpha=(a,F(0))
    history=[(F(12),F(16,3)),(F(1),F(7,3)),(F(0),F(0)),(F(-1),F(2,3))]
    greedy=(a,F(0))
    greedy_failure=None
    rows=[]
    for j,(block,correction) in enumerate(zip(selected,history)):
        L,T,r=block['L'],block['L']+block['E'],block['r']
        previous,_=c.source.window_data(blocks,3+j,3+j)
        c.require(C+previous==F(2**T*(block['before']+1),3**L),
                  "exact full original source identity")
        m=L-G+j-c.source.vp(2**r-1,3)
        phi=c.scale(F(2**(10+2*j)*(2**r-1),3**L),c.eta_power(m))
        literal=F(2**T*(2**r-1),3**L)
        c.require(c.norm(c.mul(phi,correction))<=25*literal*literal,
                  "explicit non-greedy correction pays its full real budget")
        alpha=c.add(alpha,c.mul(phi,correction))
        c.require(c.pi_order(alpha)>=j+1-G,"explicit witness ternary order")
        c.require(all(F(z/F(2**(12+2*j))).denominator%2 for z in c.add(alpha,(C,0))),
                  "explicit witness full binary order")
        row=dict(j=j,L=L,T=T,r=r,m=m,literal=str(literal),
                 phi=[str(z) for z in phi],alpha=[str(z) for z in alpha])
        if greedy_failure is None:
            candidates,distance=c.full_coset(greedy,phi,C,2,1)
            beta,gcorrection=candidates[0]
            radius2=25*literal*literal/c.norm(phi)
            row.update(greedy_correction=[str(z) for z in gcorrection],
                       minimum_squared_size=str(c.norm(gcorrection)),
                       allowed_squared_size=str(radius2),distance=str(distance))
            if c.norm(gcorrection)>radius2:
                greedy_failure=j
            else:
                greedy=beta
        rows.append(row)
    expected=[9390287888,10022418504,3486784401]
    price=c.norm_price(alpha,C)
    c.require(price['J']==expected and price['order']==38,
              "fixed complete primitive non-greedy witness")
    c.require(greedy_failure==3,"exact local optimum cannot continue at fourth block")
    c.require(price['h']==18 and price['kappa']==16,
              "fixed least denominator and complete content")
    value=c.source.evaluate(expected,C)
    c.require(value>0 and F(2**38,sum(map(abs,expected)))==F(price['ratio']),
              "nonzero unchanged-source value and exact gain")
    result=dict(checks=c.CHECKS,prefix=str(a),G=G,rows=rows,price=price,
                value=value,greedy_failure=greedy_failure)
    return result
