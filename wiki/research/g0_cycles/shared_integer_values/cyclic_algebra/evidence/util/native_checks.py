"""Full-algebra closure, literal forcing controls, and the transient boundary."""
from fractions import Fraction as F
from math import gcd
import json
import flint
from common import *
from structural_checks import orbit
from member_tests import core,candidates
from degree_change import norm_at,field
from target_cells import minimum_numerator,slot_profile


def red(terms,k,total):
    out=[F(0)]*k
    for i,c in terms:
        q,r=divmod(i,k);out[r]+=c*F(2)**(total*q)
    return out


def closed_check(w,m,c):
    k,total,S,D,C=word_data(w,m);xs=cycle_values(w,m,c)
    P=[0]*k;Q=[F(0)]*k
    for j in range(k):
        P[k-1-j]=2**S[j];Q[k-1-j]=xs[j]*2**S[j]
    lhs=red([(j+1,q) for j,q in enumerate(Q)]+[(j,-m*q) for j,q in enumerate(Q)],k,total)
    if lhs!=[c*p for p in P]:raise RuntimeError("full ring identity")
    f=flint.fmpz_poly([-2**total]+[0]*(k-1)+[1])
    raw=abs(int(f.resultant(flint.fmpz_poly(P))))
    while raw and raw%2==0:raw//=2
    integral=all(x.denominator==1 for x in xs)
    if integral and raw*c**k%D!=0:raise RuntimeError("native norm divisibility")
    return dict(word=w,m=m,c=c,K=k,E=total,D=D,G=gcd(C,D),
                minimum=str(min(xs)),integral=integral,full_odd_norm=raw,
                full_forcing_divides=(raw*c**k%D==0),identity=True)


def transient():
    xs=[27];w=[]
    for j in range(16):
        v=3*xs[-1]+1;e=0
        while v%2==0:v//=2;e+=1
        w.append(e);xs.append(v)
    k,total,S,D,C=word_data(w)
    P=[0]*k;Q=[0]*k
    for j in range(k):P[k-1-j]=2**S[j];Q[k-1-j]=xs[j]*2**S[j]
    lhs=red([(j+1,q) for j,q in enumerate(Q)]+[(j,-3*q) for j,q in enumerate(Q)],k,total)
    boundary=2**total*(xs[0]-xs[-1]);P[0]+=boundary
    if lhs!=P or not boundary:raise RuntimeError("nonclosed boundary")
    return dict(word=w,K=k,E=total,source=xs[0],end=xs[-1],boundary=boundary,identity=True)


if __name__=='__main__':
    for name,m,c,x in [('unit',3,1,1),('signed5',3,-1,5),('signed17',3,-1,17),
                       ('multiplier5_13',5,1,13),('multiplier5_17',5,1,17),
                       ('offset5_19',3,5,19),('offset5_23',3,5,23),
                       ('offset5_187',3,5,187),('offset59_217',3,59,217)]:
        w,xs=orbit(x,m,c)
        for j in range(len(w)):
            closed_check(w[j:]+w[:j],m,c)
        print(json.dumps(dict(name=name,all_rotations_checked=len(w),**closed_check(w,m,c))))
    for name,w in [('one4_two6',[1]*4+[2]*6),('primitive_projection',[1]*5+[5])]:
        print(json.dumps(dict(name=name,**closed_check(w,3,1))))
    print(json.dumps(dict(transient=transient())))
    hard=[]
    for w in capped_words(8,13):
        _,_,_,D,C=word_data(w)
        raw=norm_at(w,field(8,13,1,0))
        if raw%D==0:
            aa,aw=candidates(w);dd,dw=candidates(w,dual=True)
            hard.append(dict(word=w,profile=slot_profile(w),C=C,D=D,G=gcd(C,D),
                             minimum=str(F(minimum_numerator(w,C,D),D)),
                             raw=raw,alpha_best=aa,dual_best=dd))
    print(json.dumps(dict(norm_divisibility_false_positives=hard)))
