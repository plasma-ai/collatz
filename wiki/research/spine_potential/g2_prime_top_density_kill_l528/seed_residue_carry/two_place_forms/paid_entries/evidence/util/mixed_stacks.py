"""First tests of boundedly many changing inverse-word powers.

The proof is uniform in the powers and applies to any finite fixed bank.
These tests use all positive integral powers of the six words at each of
three successive stack slots on the unchanged retained GE heads.
"""
import json
from entry_states import CASES

WORDS=('1','10','11101','11111010111100','1110110','1101110')
def affine(w,a=3,c=1):
    P=1;C=0
    for t,b in enumerate(w):
        if b=='1':P*=a;C=a*C+c*2**t
    return P,C,2**len(w)
def literal(y,w,a=3,c=1):
    for b in w:
        if y<=0 or y%2!=int(b):raise RuntimeError('nonliteral stack')
        y=(a*y+c)//2 if y%2 else y//2
    return y
def stack_sources(X,w,a=3,c=1):
    P,C,H=affine(w,a,c);D=P-H;W=D*X+C
    if W==0:raise RuntimeError('test fixture needs an explicit fixed-point power scope')
    v=abs(W);hmax=0
    while v%P==0:v//=P;hmax+=1
    ans=[]
    for h in range(hmax+1):
        top=H**h*(W//P**h)-C
        if top%D:raise RuntimeError('secondary denominator was not cancelled')
        Y=top//D
        if Y<=0:continue
        if literal(Y,w*h,a,c)!=X:raise RuntimeError('literal inverse-power assertion failed')
        if P**h*(D*Y+C)!=H**h*W:raise RuntimeError('stack identity failed')
        if P>H:
            if not (W>0 and P**h<=W):raise RuntimeError('positive stack integrality budget failed')
            if H*H>=P and (D*Y+C)**2<W:
                raise RuntimeError('exact square consequence of the height bound failed')
        elif X*(H-P)>=C and Y<X:
            raise RuntimeError('contracting-word inverse decreased a large input')
        ans.append((h,Y))
    return ans

checks=0;nonzero=0;originals=0;by_case=[]
for K,m0,_ in CASES:
    m=m0;rows=[]
    for j in range(K+1):
        X=36*m+31;originals+=1;levels=[{X}];cases=0;actual=0
        for _ in range(3):
            nxt=set()
            for x in levels[-1]:
                for w in WORDS:
                    for h,y in stack_sources(x,w):
                        checks+=1;cases+=1;nonzero+=bool(h);actual+=bool(h);nxt.add(y)
            levels.append(nxt)
        rows.append(dict(j=j,checks=cases,nonzero_powers=actual,level_sizes=[len(s) for s in levels]))
        if j<K:
            if m%128 not in (18,87):raise RuntimeError('changed original GE history')
            e=0 if m%128==18 else 1;m=(243*m+106+e)//128
    by_case.append(dict(K=K,heads=rows))
native_five=0
for X in range(1,201):
    for w in WORDS:
        native_five+=len(stack_sources(X,w,5,1))
P,C,H=affine('110',3,-1)
if (P-H)*5+C!=0 or literal(5,'110',3,-1)!=5:
    raise RuntimeError('signed zero-budget cycle control failed')
print(json.dumps(dict(words=WORDS,stack_slots=3,heads=originals,
                     checks=checks,nonzero_powers=nonzero,cases=by_case,
                     native_five_cases=native_five,signed_control=dict(P=P,C=C,H=H,W=0)),indent=2))
