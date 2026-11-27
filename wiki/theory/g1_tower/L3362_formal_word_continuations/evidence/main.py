"""Whole-prefix envelope continuation and delayed mismatch controls."""

from fractions import Fraction as F
from pathlib import Path
import json

HERE=Path(__file__).parent/'output'
from tools import Checker, evidence_parser
CHECKER = Checker(quiet=True)

def check(ok, message):
    if not CHECKER.check(message, bool(ok)):
        raise RuntimeError(message)


def actual(seed,steps,a,eta):
    x=seed
    word=[]
    states=[x]
    for _ in range(steps):
        bit=x%2
        word.append(bit)
        x=(a*x+eta)//2 if bit else x//2
        states.append(x)
    return word,states


def suffix(last=12):
    return [bit for d in range(2,last+1) for _ in range(8)
            for bit in ([1]*d+[0])]


def source_bank(word,e,a,eta):
    carry=0
    A=1
    for t,bit in enumerate(word[:e]):
        if bit:
            carry=a*carry+eta*2**t
            A*=a
    mod=2**e
    return ((a-2)*(-carry)*pow(A,-1,mod)+eta)%mod


def inspect(label,seed,prefix,a,eta,expected_first_mismatch):
    Y=(a-2)*seed+eta
    word=prefix+suffix()
    check(not prefix or prefix[-1]==0,"a continuation starts after an even step")
    depths=[0]*len(word)
    for i in range(len(word)-1,-1,-1):
        if word[i]:
            depths[i]=1+(depths[i+1] if i+1<len(word) else 0)
    R=F(Y)
    A=1
    B=0
    min_R=R
    max_source=F(0)
    for t,bit in enumerate(word):
        check(R>=2**depths[t],"full original-bank real envelope")
        check(R==F(A*Y+B,2**t),"whole-prefix affine identity")
        S=F(B,A)
        check(Y+S>0,"positive real source bank at every time")
        if eta==-1:
            check(Y+abs(S)<2*Y,"uniform signed-source price on the delayed control")
        max_source=max(max_source,abs(S))
        min_R=min(min_R,R)
        if bit:
            R=a*R/2
            A*=a
            B*=a
        else:
            R=(R+eta)/2
            B+=eta*2**t

    real_word,_=actual(seed,expected_first_mismatch+1,a,eta)
    s=next(i for i,(b,c) in enumerate(zip(word,real_word)) if b!=c)
    check(s==expected_first_mismatch,"first actual parity disagreement")
    rho0=source_bank(word,s,a,eta)
    rho1=source_bank(word,s+1,a,eta)
    check((Y-rho0)%2**s==0,"bank remains exactly compatible below first mismatch")
    check((Y-rho1)%2**(s+1)!=0,"next source bit detects the mismatch")
    if a==5:
        check(Y%3==1,"original five-chart admissibility")
    return dict(label=label,a=a,eta=eta,Y=Y,prefix_length=len(prefix),
                first_mismatch=s,bank_difference_v2=s,
                minimum_real_state=str(min_R),max_abs_source=str(max_source),
                rho_at_first_failure=str(rho1),finite_word=''.join(map(str,word)))


def main():
    evidence_parser(__doc__,quick=False).parse_args()
    HERE.mkdir(exist_ok=True)
    rows=[]
    # Genuine positive 3x-1 cycle: 17,25,37,55,82,41,61,91,136,68,34,17.
    # Its end is even, so the new 11 0 run cannot lengthen an old odd run.
    w,states=actual(17,11,3,-1)
    check(states[-1]==17 and ''.join(map(str,w))=='11110111000',"signed control cycle")
    for r in (0,1,2,4,8,16):
        rows.append(inspect('signed_cycle_delay',17,w*r,3,-1,11*r+2))

    # Positive 5x+1 cycle with an admissible original chart.
    w,states=actual(1,5,5,1)
    check(states[-1]==1 and ''.join(map(str,w))=='11000',"five control cycle")
    for r in (0,1,2,4,8):
        # The first 110 of the suffix agrees, but the following 1 disagrees
        # with the second zero in the actual cycle.
        rows.append(inspect('five_cycle_delay',1,w*r,5,1,5*r+3))

    # Actual positive 3x+1 prefixes are retained only at even endings whose
    # current state still lies above the small invariant trap.
    w,states=actual(27,110,3,1)
    for t in (20,40,60):
        while w[t-1] or states[t]<3:
            t+=1
        candidate=w[:t]+suffix()
        real,_=actual(27,len(candidate),3,1)
        s=next(i for i,(b,c) in enumerate(zip(candidate,real)) if b!=c)
        rows.append(inspect('positive_27_prefix',27,w[:t],3,1,s))

    # Analytic invariant for R<4 in the positive three chart: every odd run
    # has length at most one, and its complete run map stays below four.
    for numerator in range(4,160):
        R=F(numerator,40)
        if R<1 or R>=4:
            continue
        check((R+1)/2<4,"even step preserves the small trap")
        if R>=2:
            check((3*R+2)/4<4,"one-odd run preserves the small trap")
    out=dict(rows=rows)
    HERE.joinpath('word_continuations.json').write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps(dict(rows=[{k:r[k] for k in
        ('label','a','eta','Y','prefix_length','first_mismatch')} for r in rows])))

    return CHECKER.finish()

if __name__=='__main__':
    raise SystemExit(main())
