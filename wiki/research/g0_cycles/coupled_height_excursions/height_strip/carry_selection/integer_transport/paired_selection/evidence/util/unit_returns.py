"""Explicit unit counterexamples; no search-generated success is consumed."""
from fractions import Fraction
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent.parent
EV = HERE.parent.parent / 'evidence'
sys.path.insert(0, str(EV))
from util.model import profile, replay, rho, compositions, valuation2


def need(condition, message):
    if not condition:
        raise ValueError(message)


alpha, H, S = [1, 1, 3], [5, 5, 6], [151, 243, 381]
p = dict(alpha=alpha, H=H, S=S)
need(all(2**alpha[i]*S[(i+1)%3]-3*S[i]==1+2**H[i] for i in range(3)), 'ordinary periodic S')
need([alpha[i]+H[(i+1)%3]-H[i] for i in range(3)]==[1,2,2], 'both boundary words legal')
need(replay(p,24)==(24,40,64,32), 'positive adjacent defect')
need(replay(p,25)==(25,38,58,22), 'negative adjacent defect')
need(not any((z:=replay(p,x)) is not None and z[-1]==x for x in range(1,151)), 'complete partial return has no fixed point')
values=[rho(v) for v in compositions(3,5)]
need(sorted(values)==[19,23,29,31,37,49] and all(n%5 for n in values), 'independent complete half-cell exclusion')

w=(1,1,1,5,3,1,1,1)
p=profile(w)
need(p['alpha']==[1,1,1,4] and p['H'][:4]==[1,3,3,3], 'actual sign-profile data')
need(p['S'][:4]==[9,15,27,45], 'ordinary S at forcing one')
need(p['U'][:4]==[Fraction(n,209) for n in (293,335,-229,-1075)], 'entire U premise fails')
paths=[z for x in range(1,9) if (z:=replay(p,x)) is not None]
need(paths==[(1,2,4,8,2),(7,11,17,26,5)], 'complete surviving domain straddles without a return')

v=(4,1,1,1,1,2,2,1,2,1,1,2,1,1,1,2,3)
base=(165,31,47,71,107,161,121,91,137,103,155,233,175,263,395,593,445,167)
D=2**27-3**17
need(D==5077565 and rho(v)==D*165+2**28==1106233681, 'unit branch coefficient')
for z in (0,1):
    x=165+2**28*z
    path=[x]
    for e in v:
        top=3*x+1
        need(valuation2(top)==e, 'exact branch exponent')
        x=top//2**e
        path.append(x)
    need(min(path)>1, 'every physical phase exceeds one')
    need(path[-1]-path[0]==2-2*D*z, 'exact branch defect jump')
    if z==0:
        need(tuple(path)==base, 'explicit unit path')
need(Fraction(rho(v),D).denominator==D, 'contracting branch has no ordinary fixed point')
need(sorted(rho(v) for v in compositions(4,5))==[65,73,85,103], 'L1078 attainable numerators')
need(2**5*193-3**4*75==101, 'L1078 required numerator remains absent')
print('Explicit ordinary-unit return and endpoint controls passed.')
