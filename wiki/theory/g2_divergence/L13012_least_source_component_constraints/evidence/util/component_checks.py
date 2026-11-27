"""Exact tests of component minimality and bounded inverse controls.

The component search is bounded explicitly. An absent depth-60 witness is
never reported as an absent arbitrary-depth witness.
"""
from fractions import Fraction as F
from itertools import product
from pathlib import Path
import json

OUT=Path(__file__).resolve().parents[1]/'output'


def require(ok,msg):
    if not ok:raise RuntimeError(msg)


def T(n):return (3*n+1)//2 if n%2 else n//2


def depth(n):return ((n+1)&-(n+1)).bit_length()-1


def inverse_exit(y,n,D):
    # Min over all formal inverse paths of exactly e remaining moves is
    # ((2/3)^e)(y+1)-1. Its use is an optimistic lower bound; legality can
    # only increase it. Search fewer than D moves by checking each node.
    p2=[2**j for j in range(D+1)];p3=[3**j for j in range(D+1)]
    stack=[(y,0)]
    while stack:
        z,d=stack.pop()
        if z<n:return (z,d)
        e=D-d
        if e==0 or p2[e]*(z+1)>=p3[e]*(n+1):continue
        stack.append((2*z,d+1))
        if z%3==2:stack.append(((2*z-1)//3,d+1))
    return None


def orbit(n):
    xs=[n]
    while xs[-1]!=1:xs.append(T(xs[-1]))
    return xs


def main():
    OUT.mkdir(parents=True,exist_ok=True)
    result={}
    # Quantified inverse-word clause in CM: an integral positive backward
    # evaluation automatically has the specified forward parity word.
    checks=0
    for j in range(1,9):
        for w in product((0,1),repeat=j):
            c,u=0,0
            for k,b in enumerate(w):
                if b:c=3*c+2**k;u+=1
            for y in range(1,25):
                a=2**j*y-c
                if a<=0 or a%(3**u):continue
                m=a//3**u;z=m
                for b in w:
                    require(z%2==b,'CM backward word parity')
                    z=T(z)
                require(z==y,'CM backward endpoint')
                checks+=1
    result['CM_integral_word_checks']=checks

    # Strict equal-coverage validation, without counting >D matches as passes.
    compared=0
    for n in range(3,202,2):
        xs=orbit(n);stop=next(t for t,x in enumerate(xs) if x<n)
        for y in xs[:stop]:
            brute=False
            for m in range(1,n):
                z=m
                for d in range(13):
                    if z==y:brute=True;break
                    z=T(z)
                if brute:break
            require((inverse_exit(y,n,12) is not None)==brute,'equal-depth inverse validation')
            compared+=1
    result['equal_depth_validation_cuts']=compared

    # Counterexample to the assertion that X/n <=(3/2)^D obviates deeper work.
    counter=None
    for n in range(3,100):
        for y in range(n,4*n):
            if y*8>n*27:continue
            if inverse_exit(y,n,3) is None and (w:=inverse_exit(y,n,12)) is not None:
                counter=dict(n=n,y=y,depth3_exit=False,actual_witness=list(w))
                break
        if counter:break
    require(counter is not None,'counterexample to depth extrapolation')
    result['depth_extrapolation_counterexample']=counter

    # Rebuild actual controls and separately certify only the claimed bounded
    # inverse horizon. Exact cycle tail gives the full-pd envelope.
    controls=[]
    for name,n in [('fixture',59718906902231428199135911),
                   ('full_H2',(7*2**456-19)//11)]:
        xs=orbit(n);first=next(t for t,x in enumerate(xs) if x<n)
        exits=[(t,w) for t,x in enumerate(xs[:first]) if (w:=inverse_exit(x,n,60)) is not None]
        require(not exits,'a smaller ancestor occurs within the stated search depth')
        ds=[depth(x) for x in xs]
        suffix=3  # D3(1)=3, while the infinite 1,2 tail is exact.
        anchors=0
        for d in reversed(ds[:-1]):
            suffix=max(3*d,suffix-2)
            if suffix==3*d and d<=2:anchors+=1
        anchors+=1  # final 1
        controls.append(dict(name=name,first_descent=first,arrival_at1=len(xs)-1,
                             bounded_inverse_depth=60,bounded_exits=exits,
                             depth_at0=ds[0],D3_at0=suffix,shallow_anchors=anchors))
    result['controls']=controls

    expected=[(149,658,9),(956,3177,9)]
    require([(c['first_descent'],c['arrival_at1'],c['D3_at0']) for c in controls]==expected,
            'declared actual controls')
    (OUT/'component_checks.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result,indent=2))


if __name__=='__main__':main()
