"""First test: bypass the zero intermediate by a complete cycle head.

The dyadic first-integer decoder enumerates all possible binary counts,
and every division reserve is checked against K=2^h. The remaining
choice is which actual prefix to consume; no outer bound is assumed.
"""
from pathlib import Path
import importlib.util
from fractions import Fraction as Q
import json
import sys

P=Path(__file__).with_name('adaptive_decode.py')
spec=importlib.util.spec_from_file_location('adaptive',P)
A=importlib.util.module_from_spec(spec)
spec.loader.exec_module(A)
Z=A.Z
C=A.C
E=A.E


def all_paying(v,aF,bF,K):
    d=v.denominator.bit_length()-1
    result=[]
    for bH in range(d,d+3):
        lo=max(0,(2*bH-(2*bF-3*aF-1)+2)//3)
        for aH in range(lo,min(bH,aF+K)+1):
            D=2*3**aH-v.numerator*2**(bH-d)
            H=Z.decode(D,bH,aH)
            if H is None:
                continue
            C.require(E.replay(v,H)==2,'full cycle head')
            beta=aH-aF
            e=1+bH-bF
            C.require(beta>=0 and beta<=K and e>=0,'full reserve')
            newK=K-beta
            ratio=Q(2)**(bH-bF+3*(newK//2-K//2))*3**(newK%2-K%2)
            C.require(ratio<1,'canonical original payment')
            result.append(dict(H=H,aH=aH,bH=bH,beta=beta,change=2*bH-3*aH-2*bF+3*aF,
                               shifted_original_ratio=str(ratio)))
    return result


def one(h,budget=512):
    t=h+3
    K=2**h
    bits=budget+3
    modulus=2**bits
    B=1
    for j in range(1,min(h,bits-1)):
        B=B*(1+2**(j+1)*B)%modulus
    x=(pow(3,t,modulus)*B-1)%modulus
    v=Q(3**t,2**(t-1))
    g=''
    aF=t
    bF=t
    while bF-t+2<=budget:
        c='o' if x%2 else 'u' if x%4==0 else 'p'
        g+=c
        v=E.F[c](v)
        if c=='o':
            x=(3*x+1)//2
            aF+=1
            bF+=1
            bits-=1
        elif c=='u':
            x=3*x//4
            aF+=1
            bF+=2
            bits-=2
        else:
            x=(x-2)//4
            bF+=2
            bits-=2
        x%=2**bits
        found=all_paying(v,aF,bF,K)
        if found:
            best=min(found,key=lambda r:Q(r['shifted_original_ratio']))
            return dict(h=h,t=t,g=g,aF=aF,bF=bF,binary_precision=bF-t,
                        within_stable_precision=bF-t<=h+1,**best)
    return dict(h=h,status='unresolved',binary_budget=budget,last_binary_cost=bF-t)


if __name__=='__main__':
    (Path(__file__).resolve().parents[1] / 'output').mkdir(exist_ok=True)
    budget,lo,hi=map(int,sys.argv[1:4])
    result=[]
    for h in range(lo,hi+1):
        row=one(h,budget)
        result.append(row)
        print(json.dumps(row),flush=True)
    (Path(__file__).resolve().parents[1] / 'output' / f'full_cycle_{budget}_{lo}_{hi}.json').write_text(json.dumps(result,indent=2)+'\n')
