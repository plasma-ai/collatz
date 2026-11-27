"""Exact author evidence for L12445.

Run from the repository root:
  uv run --no-sync python -O wiki/theory/models_computation/source_elimination/L12445_prepeak_shadow_decomposition/evidence/main.py

Completely classifies the shadow inputs up to 10352, exhausts all
6331 retained low-precision suffix nodes at 481 cuts, and recomputes the
44-cut exact mass with its omitted tails. Includes all four full controls.
Expected runtime below thirty seconds; no infinite-cut mass is claimed.
All arithmetic is integer/rational, with no external inputs. Required assets
are read relative to this file. Every failed obligation exits nonzero under
Python -O. The infinite mathematical statements are proved in _proof.md;
these finite checks confer no independent review tier.
"""

from pathlib import Path
from fractions import Fraction
import json

from tools import Checker, evidence_parser

HERE=Path(__file__).resolve().parent

def require(ok, message):
    if not ok:
        raise RuntimeError(message)


def literal(x, length=None, m=3, kappa=1):
    initial=x
    s=a=beta=0
    letters=[]
    values=[x]
    while (length is None and x!=1) or (length is not None and s<length):
        bit=x%2
        if bit:
            x=(m*x+kappa)//2
            beta=m*beta+kappa*2**s
            a+=1
        else:
            x//=2
        letters.append('O' if bit else 'E')
        s+=1
        values.append(x)
        require(2**s*x==m**a*initial+beta, 'native affine identity')
        require(s<100000, 'literal replay cap exhausted')
    return dict(s=s,a=a,beta=beta,word=''.join(letters),endpoint=x,values=values)


def controls():
    for m,kappa,seed,L in ((3,-1,5,3),(3,-1,17,11),(5,1,13,7),(5,1,17,7)):
        r=literal(seed,L,m,kappa)
        require(r['endpoint']==seed and 1 not in r['values'], 'complete control cycle')
    return 4


from collections import defaultdict

N0=181549864782
D=3**23
C0=452462283127
MOD=3**24


def first_arrival(u):
    x=u;l=b=0;seen=set()
    while x!=10:
        if x in seen:return None
        require(l<100000,'shadow classification cap exhausted')
        seen.add(x)
        if x%2:x=(3*x-1)//2;b+=1
        else:x//=2
        l+=1
    return l,b


def mass(u,F,limit=46):
    moduli=[3**(24-b) for b in range(25)]
    root=(pow(2,N0+3-F,MOD)+1-u)%MOD
    states={(0,root):1};total=Fraction(0)
    def weight(l,b):return Fraction(2)**(66+2*F-2*l)*Fraction(3)**(2*b-46)
    for length in range(limit+1):
        live=defaultdict(int)
        for (b,h),count in states.items():
            if b==24:total+=count*weight(length,b);continue
            if h%3==1:continue
            if length==limit:live[b,h]+=count;continue
            live[b,(2*h-1)%moduli[b]]+=count
            if h%3==0:live[b+1,(2*h//3)%moduli[b+1]]+=count
        states=live
    total+=sum((count*weight(limit,b)*Fraction(12,5)**(24-b)
                for (b,h),count in states.items()),Fraction(0))
    return total


def main():
    evidence_parser(__doc__,quick=False).parse_args()
    ck=Checker();cuts=[]
    for u in range(5,10353,2):
        result=first_arrival(u)
        if result is None:continue
        l,b=result
        F2=3*b-2*l
        require(Fraction(u*u)*Fraction(2)**F2<=Fraction(5000,49),
                'shadow excess diagnostic')
        if b%2:continue
        F=F2//2
        if F>=-10:cuts.append((u,F,l,b))
    ck.check('complete_cut_domain',len(cuts)==481 and max(c[0] for c in cuts)==9131 and
             max(c[3] for c in cuts)<121033243190 and 1011**2*49>5000*10000)
    ck.check('fixed_trit_period',pow(2,2*D,MOD)==1)
    nodes=0;cheap=[];equal=[]
    for u,F,_,_ in cuts:
        root=(pow(2,N0+3-F,MOD)+1-u)%MOD
        stack=[(root,0,0,0)]
        while stack:
            r,b,l,K=stack.pop();nodes+=1
            require(nodes<1000000,'suffix exhaustion cap reached')
            lam=Fraction(2)**(l-33-F)*Fraction(3)**(23-b)
            if lam<1:cheap.append((u,F,b,l));continue
            if lam==1 and l:
                remainder=Fraction(2**l*(1-u)-K,3**b)+Fraction(C0,D)-1
                equal.append((u,F,b,l,remainder))
            best=lam*Fraction(2,3)**(24-b)
            require(best!=1,'exact pruning boundary must be impossible')
            if best>1:continue
            modulus=3**(24-b)
            stack.append(((2*r-1)%modulus,b,l+1,2*K+3**b))
            if b<24 and r%3==0:
                stack.append(((2*r//3)%(3**(23-b)),b+1,l+1,2*K))
    ck.check('complete_suffix_exclusion',nodes==6331 and not cheap and
             equal==[(5,1,23,34,Fraction(0))])
    low=[(u,F) for u,F,_,_ in cuts if F>=-6]
    total=sum((mass(u,F) for u,F in low),Fraction(0))
    expected=Fraction(65811773128466422059529680120281156819,
                      257073640316928000000000000000000000000)
    ck.check('finite_44_cut_mass_only',len(low)==44 and total==expected and
             total<Fraction(25600359,100000000))
    ck.check('complete_controls',controls()==4)
    return ck.finish()


if __name__=='__main__':raise SystemExit(main())
