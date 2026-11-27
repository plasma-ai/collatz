"""Exact checks of conditional endpoint law, center bridge and unit guards.

These check the formulas on the owning mathematical pages. No finite success is used as
an all-source supply theorem. All assertions survive python -O.
"""
from fractions import Fraction as F
from itertools import product
import json
from util.center_math import check, literal, value, clock, Engine

def affine(w, q=3, b=1):
    P, C, D = 1, 0, 1
    for bit in w:
        if bit == "1":
            P *= q
            C = q*C + b*D
        D *= 2
    return P,C,D

def residue(w, q=3, b=1):
    P,C,D = affine(w,q,b)
    return (-C*pow(P,-1,D)) % D

def conditional_law():
    trials = 0
    for t in range(1,8):
        for bits in product("01", repeat=t):
            w = "".join(bits)
            P,C,D = affine(w)
            r = residue(w)
            a = (P*r+C)//D
            # q is uniform in a complete ternary period, not endpoints Haar.
            endres = []
            for j in range(27):
                n = r+D*(j+1)
                xs,v = literal(n,t)
                check(v == w and xs[-1] == a+P*(j+1), (w,n))
                endres.append((xs[-1]-a)//P % 27)
            check(sorted(endres) == list(range(27)), w)
            trials += 1
    # A whole cylinder with a word-determined strict UNIT gain far below
    # any proposed product-modulus/height threshold.
    k=6; w="1"*k+"00"; v="1"*(k-2)+"01"
    for j in (0,1,10,10**20):
        n=5*2**k-1+2**(k+2)*j
        m=3*(n+1)//4-1
        xs,ww=literal(n,len(w)); ys,vv=literal(m,len(v))
        check(ww==w and vv==v and xs[-1]==ys[-1], (n,m))
        check(m%3 and clock(v)/clock(w)==F(4,3), n)
    return trials

def center17():
    u="11110111000"; X="000000001"; Y="010101100"
    check(value(F(-17),u)==-17, "center")
    check(value(F(-17),X)==value(F(-1),Y)==F(205,512), "collision")
    records=[]
    check(2187**84 < 256*2048**84 and 2187**85 >= 256*2048**85, 'NC threshold')
    for k in (1,2,3,8,31,85,128):
        W=u*k+X
        # Strip one leading donor odd so the donor is automatically a unit.
        V="1"*(7*k-4)+Y
        O, C, D=affine(W)
        PV,CV,DV=affine(V)
        r=residue(W)
        for j in (0,1,2,7):
            n=r+D*j
            check(n>0, (k,r))
            m=F(3*(n+17),2**(4*k+4))-1
            check(m.denominator==1 and 0<m<n and m.numerator%3, (k,j,m))
            m=m.numerator
            xs,w=literal(n,len(W)); ys,v=literal(m,len(V))
            check(w==W and v==V and xs[-1]==ys[-1], (k,j))
            check(DV*xs[-1]-CV==PV*m, "full conductor")
            check(clock(V)/clock(W)==F(2**(4*k+4),3), "gain")
            if k>=85:
                # Demonstrate a globally noncontracting original cylinder.
                check(all(clock(W[:i])>=1 for i in range(len(W)+1)), "NC")
        if k<=8:
            records.append({"k":k,"canonical_source":r,"donor":str(F(3*(r+17),2**(4*k+4))-1),
                            "length":len(W),"donor_length":len(V),
                            "gain":str(F(2**(4*k+4),3))})
    # No false plus-five transplant. The literal center and collision fail.
    check(value(F(-17),u,5)!=-17, "p5 center unexpectedly fixed")
    check(value(F(-17),X,5)!=value(F(-1),Y,5), "p5 collision unexpectedly equal")
    # Minus sign conjugacy is exact; these centers are then positive.
    check(value(F(17),u,3,-1)==17, "m3 center")
    check(value(F(17),X,3,-1)==value(F(1),Y,3,-1)==F(-205,512), "m3 collision")
    return records

def simple_cascade():
    # Every inverse odd and inverse even is already an empty-original CCB.
    for x in range(1,300):
        check(value(F(-10),"0")==-5, "even center edge")
        m=-10+2*(x+5)
        check(m==2*x and literal(m,1)[0][-1]==x, "even edge")
        if x%3==2:
            m=-1+F(2*(x+1),3)
            check(m.denominator==1 and literal(m.numerator,1)[0][-1]==x, "odd edge")
    # The unrestricted best donor run can be nonunit, while a shorter run
    # still has a strict unit gain. A unit census must retain this option.
    check(literal(15,2)[0][-1]==35 and literal(23,1)[0][-1]==35, "unit loss")
    check(clock("11")==F(9,4) and clock("1")==F(3,2), "unit clocks")
    return {"endpoint":35,"unrestricted_run_source":15,"unit_source":23}

def census_scope():
    w='11000'+'1'*6
    check(clock(w[:5],5)==F(25,32)<1, 'contracting period')
    check(all(clock(w[:j],5)>=1 for j in range(6,len(w)+1)),
          'suffix-only allowed predicate')
    return {'five_map_suffix_predicate_misses_prefix':5,'clock':'25/32'}

if __name__=="__main__":
    print(json.dumps({"conditional_words":conditional_law(),
                      "center17":center17(),"unit_guard":simple_cascade(),
                      "census_scope":census_scope()},indent=2))
