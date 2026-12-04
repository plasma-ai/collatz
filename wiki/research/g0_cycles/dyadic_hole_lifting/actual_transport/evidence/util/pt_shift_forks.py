"""First test of actual-unit two-sided forks for fixed integral shifts.

Interior states only: the preceding state used at each 3-adic terminal
branch must follow a nonclosing odd step. Initial boundary cases remain.
"""
from collections import Counter
import json

def require(ok,message):
    if not ok:raise ArithmeticError(message)

def compatible(past,future):
    # Phase is the index of the current state modulo four.
    good=[]
    for phase in range(4):
        counts=Counter()
        for i,e in enumerate(past+future,start=phase-len(past)):
            if e==3:counts[i//4]+=1
        if all(c<=1 for c in counts.values()):good.append(phase)
    return good

shifts=[-1459,-1155,-973,-649,-547,-433,-163,-131,-109,-91,-73,-67,-61,-55,-49,-45,-37,-33,-25,-19,-13,-9,-7,-3,23,35,53,61]
out=[]
for kap in shifts:
    bcases=[];x=kap;F=0;prefix=[]
    for j in range(200):
        if x==-1:
            # This is the already paid fixed-point-pair branch.
            break
        num=3*x+1;e=(abs(num)&-abs(num)).bit_length()-1
        for a in (1,3):
            if a!=e:bcases.append((F+min(a,e),prefix+[a]))
        if e not in (1,3):break
        F+=e;prefix.append(e);x=num//2**e
    else:raise ArithmeticError('unresolved binary chain')
    tcases=[];stack=[(kap,[])]
    while stack:
        x,back=stack.pop();r=len(back)
        require(r<200,'unresolved ternary chain')
        if x%3!=2:
            past=list(reversed(back));lead=(((-1)**r)*(2-x))%3
            tcases.append((r,lead,past));continue
        for e in (1,3):
            y=(2**e*x-1)//3
            require(3*y==2**e*x-1,'literal integral inverse')
            nb=back+[e]
            if compatible(list(reversed(nb)),[]):stack.append((y,nb))
    shapes=[]
    for v2,fut in bcases:
        for v3,lead,past in tcases:
            phases=compatible(past,fut)
            if phases:shapes.append(dict(v2=v2,v3=v3,lead3=lead,past=past,future=fut,phases=phases))
    pairs=[]
    for term in shapes:
        for initial in shapes:
            if initial['v2']<=term['v2']:continue
            ti,tt=initial['v3'],term['v3']
            # Both actual states have residue 2 modulo 3, so their pair
            # is divisible by 3. The shift must have the same residue.
            if not tt:continue
            if ti>tt or (ti==tt and initial['lead3']!=term['lead3']):
                pairs.append(dict(initial=initial,terminal=term))
    out.append(dict(kappa=kap,binary_cases=len(bcases),ternary_cases=len(tcases),
                    compatible_shapes=len(shapes),actual_unit_forks=len(pairs),
                    examples=pairs[:2]))
print(json.dumps(dict(interior_only=True,shifts=out),indent=2))
