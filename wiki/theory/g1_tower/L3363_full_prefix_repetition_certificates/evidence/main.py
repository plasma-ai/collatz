"""Exact full-prefix repetition forms, endpoint gcds and parity shadows.

Fixed schedules: eight repeats through depth 17; exponential repeats through
depth 8; two stages of each signed-three/five control. Integer/Fraction checks;
floating logarithms are displays only. Full run takes a few seconds.
"""
from fractions import Fraction as F
from math import gcd,log2
from pathlib import Path
import json
from tools import Checker, evidence_parser
CHECKER = Checker(quiet=True)

def check(ok, message):
    if not CHECKER.check(message, bool(ok)):
        raise RuntimeError(message)

def require(ok,message):
    check(ok,message)

def bitlog(x):
    x=F(x)
    return log2(x.numerator)-log2(x.denominator)

ROWS=[]
def emit(out):
    ROWS.append(out)

def repetition(schedule,a=3,eta=1,Y=4):
    # Prefix chart map is R_t=(A*Y+B)/2^t; only current node data used.
    A=1;B=0;t=0
    for d,r in schedule:
        D=a**d-2**(d+1)
        u=D*A;v=D*B+eta*2**(t+d)
        g=gcd(u,v);u//=g;v//=g
        K=t+(d+1)*r
        require(g%2==1,'complete content odd')
        require(g==(1 if d==2 else a**(d-1)), 'exact whole-prefix content on consecutive depth stages')
        # Exact cycle bank pulled all the way back through the prefix.
        root=F(-v,u)
        tailbank=F(A*root+B,2**t)
        require(tailbank==F(-eta*2**d,D),'full-prefix rational root')
        xx=(root-eta)/(a-2)
        cyc=[]
        for j in range(K):
            bit=xx.numerator%2
            xx=(a*xx+eta)/2 if bit else xx/2
            cyc.append(bit)
        expected=[]
        for dd,rr in schedule:
            if len(expected)==t: break
            expected+=([1]*dd+[0])*rr
        expected+=([1]*d+[0])*r
        require(cyc==expected,'pulled-back exact parity shadow')
        S=F(B,A)+F(eta*2**(t+d),A*a**d)
        source_price=abs(Y)+abs(S)
        lift_price=F(A*(a**d+2**(d+1)),g)
        val=abs(u*Y+v)
        require(val<=lift_price*source_price, 'paid original-source coefficient bound')
        emit(dict(label='repetition',a=a,eta=eta,d=d,r=r,prefix_time=t,K=K,
                  root_sign=(1 if root>0 else -1),complete_content_bits=g.bit_length(),
                  direct_margin=(None if not val else K-log2(val)),
                  paid_source_margin=K-bitlog(lift_price)-bitlog(source_price),
                  full_coefficient_margin=K-log2(abs(u)+abs(v))-log2(max(1,abs(Y)))))
        for _ in range(r):
            for _ in range(d):
                A*=a;B*=a;t+=1
            B+=eta*2**t;t+=1


def main():
    evidence_parser(__doc__,quick=False).parse_args()
    repetition([(d,8) for d in range(2,18)])
    repetition([(d,2**(d+1)) for d in range(2,9)])
    repetition([(2,8),(3,8)],a=5)
    repetition([(2,8),(3,8)],eta=-1,Y=8)
    check(len(ROWS)==27,'all twenty-seven declared repetition stages')
    output=Path(__file__).parent/'output'
    output.mkdir(exist_ok=True)
    (output/'repetition.json').write_text(json.dumps(ROWS,indent=2)+'\n')
    return CHECKER.finish()

if __name__=='__main__':
    raise SystemExit(main())
