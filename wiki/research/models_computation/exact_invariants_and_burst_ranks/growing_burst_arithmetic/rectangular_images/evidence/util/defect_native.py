"""Replay every native guard of the retained finite one-defect tape."""
from fractions import Fraction as F
from .native import evaluate, v2

def check(data):
    t=data["period"]
    block=list(map(int, data["block"]))
    eps=[block[j % t] for j in range(3*t+2)]
    eps[3*t]^=1
    T=3*t+1
    lam=F(128,243)
    fb=evaluate(block,lam)
    E=fb*(1+lam**t+lam**(2*t))+eps[3*t]*lam**(3*t)+eps[3*t+1]*lam**(3*t+1)
    k0=2 if eps[0] else 3
    vf=-(F(34,115)+E/27)/(1 << (k0-2))
    if vf.denominator%2==0:
        raise ArithmeticError("chosen source chart has an even denominator")
    mod=1 << (7*(T+1))
    V=int(vf.numerator*pow(vf.denominator,-1,mod)%mod)
    if V<=0 or V%2!=1:
        raise ArithmeticError("not a positive odd source")
    ks=[k for bit in eps for k in ((2,3) if bit else (3,2))]
    v=V
    for i in range(2*T):
        powered=3**ks[i]*v
        if v2(powered-1)!=1 or v2(powered+1)!=1+ks[i+1]:
            raise ArithmeticError(f"native guard failed at burst {i}")
        v=(powered+1) >> (1+ks[i+1])
        if v<=0 or v%2!=1:
            raise ArithmeticError("lost the positive odd native state")
    return 2*T, V.bit_length(), ((V << k0)-1).bit_length(), v.bit_length()
