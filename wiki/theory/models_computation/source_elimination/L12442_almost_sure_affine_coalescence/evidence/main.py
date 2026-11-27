"""Exact author evidence for L12442.

Run from the repository root:
  uv run --no-sync python -O wiki/theory/models_computation/source_elimination/L12442_almost_sure_affine_coalescence/evidence/main.py

Checks the native normalized transitions, 100000 explicit carry-decrease
words, 9184 exact holding-time identities and the complete controls. These
are finite interfaces of the prose hitting proof. Runtime below two seconds.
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


def step(d,c,b):
    if c%2==0:
        dd,cc=d,c//2 if b==0 else (3*c+1-3**d)//2
    elif b==0:
        dd,cc=d+1,(3*c+1)//2
    elif d:
        dd,cc=d-1,(c-3**(d-1))//2
    else:
        dd,cc=1,(1-3*c)//2
    return dd,abs(cc) if dd==0 else cc


def main():
    evidence_parser(__doc__,quick=False).parse_args()
    ck=Checker()
    count=0
    for d in range(7):
        for c in range(-100,101):
            if d==0 and c<0:continue
            for x in (200,201):
                y=3**d*x+c
                xx=(3*x+1)//2 if x%2 else x//2
                yy=(3*y+1)//2 if y%2 else y//2
                dd,cc=step(d,c,x%2)
                if d==0 and c%2 and x%2:xx,yy=yy,xx
                if dd==0 and yy<xx:xx,yy=yy,xx
                require(yy==3**dd*xx+cc,'native pair transition')
                count+=1
    ck.check('native_transition_domain',count==2614)
    for c in range(1,100001):
        if c%2==0:bits='0';expected=c//2
        elif c==1:bits='001';expected=0
        elif c%4==3:bits='01';expected=(3*c-1)//4
        else:bits='11';expected=(3*c+1)//4
        state=0,c
        for b in bits:state=step(*state,int(b))
        require(state==(0,expected) and expected<c,'explicit carry descent')
    ck.check('carry_descent_domain',c==100000)
    count=0
    for d in range(1,8):
        for c in range(-20,21):
            for x in range(32,64):
                y=3**d*x+c
                delta=y-x
                if delta==0:continue
                L=(abs(delta)&-abs(delta)).bit_length()-1
                xx,yy=x,y
                for _ in range(L):
                    require(xx%2==yy%2,'matching prefix before valuation expires')
                    xx=(3*xx+1)//2 if xx%2 else xx//2
                    yy=(3*yy+1)//2 if yy%2 else yy//2
                require(xx%2!=yy%2,'first mismatch at exact valuation')
                count+=1
    ck.check('holding_time_domain',count==9184)
    ck.check('centered_pair_interface',all((1+6561*u)//2==3**8*((1+u)//2)-3280
                                        for u in range(-9,10,2)))
    ck.check('complete_controls',controls()==4)
    return ck.finish()


if __name__=='__main__':raise SystemExit(main())
