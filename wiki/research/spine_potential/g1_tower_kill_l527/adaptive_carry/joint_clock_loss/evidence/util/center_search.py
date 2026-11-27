"""Exact bounded search of nonmonotone rational boundary centers.

This tests a genuine remaining repair: neither center is constrained to be
a local fixed point or a finite-prefix carry, and the full signed residual
is normalized. Finite optimization is not an asymptotic nonexistence claim.
"""
import json
import math
from fractions import Fraction

from checks import require
from chain import lg, out, v2
from positive_compression import actual, fixture


def search(name,ch,H=8):
    rationals=sorted({Fraction(a,b) for a in range(-H,H+1) for b in range(1,H+1)})
    M,mk=ch["banks"][0],ch["banks"][-1]
    D,K=ch["D"],ch["K"]
    best=None
    best_ratio=None
    count=zeros=0
    for q0 in rationals:
        if M+q0<=0:
            continue
        for qk in rationals:
            if mk+qk<=0:
                continue
            L=math.lcm(q0.denominator,qk.denominator)
            source=L*(M+q0)
            endpoint=L*(mk+qk)
            require(source.denominator==endpoint.denominator==1,"cleared boundary centers")
            A=3**D*source.numerator
            Z=endpoint.numerator<<K
            R=Z-A
            if not R:
                require((M+1)*max(abs(q0.numerator),q0.denominator)*max(abs(qk.numerator),qk.denominator)>=1<<K,
                        "zero residual still pays the boundary cost")
                zeros+=1
                continue
            g=math.gcd(A,R)
            P,Q=A//g,R//g
            require(P+Q==Z//g and math.gcd(P,Q)==1,"full primitive signed pair")
            cp,cq=out(P),out(Q)
            up,uq=abs(P)//cp,abs(Q)//cq
            precision=v2(Z//g)
            hu=lg(max(up,uq)); hc=lg(max(cp,cq)); hy=lg(max(abs(P),abs(Q)))
            # Optimize the exact ratio before the optional epsilon loss;
            # this does not select a winner by floating-point ordering.
            margin_ratio=Fraction(1<<precision,cp*cq)
            row=dict(q0=str(q0),qk=str(qk),precision=precision,smooth_height=hu,
                     coefficient_height=hc,primitive_height=hy,
                     phi=lg(margin_ratio.numerator)-lg(margin_ratio.denominator))
            if best_ratio is None or margin_ratio>best_ratio:
                best_ratio,best=margin_ratio,row
            count+=1
    print(json.dumps(dict(test="rational_center_search",name=name,H=H,clock=K,
                         source_log=lg(M),cases=count,zero_residuals=zeros,best=best)),flush=True)


if __name__=="__main__":
    for name,ds,sts in [
        ("regular_deep_ramp",list(range(5,14)),[[0]]*8),
        ("pd_shallow_burst",[7+6*i for i in range(9)],
         [[0]+[1,1,0]*((7+6*i+8)//3) for i in range(8)])]:
        base=fixture(ds,sts)
        for k in [4,8]:
            search(name+"_prefix_"+str(k),fixture(ds[:k+1],sts[:k],base["banks"][0]))
    search("seed7",actual(7,1,12))
    search("seed27",actual(27,1,12))
