"""Rebuild the complete ratio bank and test native-rescaled source fibres.

All edges at cuts71..148 are enclosed by one exact height/price bank.
Pure native ratios are INCLUDED: a unit-divisor edge need not plant a prime.
This first test asks whether a fixed prime-to-six part of the initial
evaluation survives every possible ratio in that bank, and whether canonical
source fibres can then be reached even through arbitrary intermediate blocks.
"""
from fractions import Fraction as F
from math import gcd, isqrt
from pathlib import Path
import json
import sys
import time

HERE = Path(__file__).resolve().parent
OUT = HERE.parent / 'output'
OUT.mkdir(exist_ok=True)
ROOT = HERE.parents[5]
UTIL = ROOT/'wiki/theory/g2_divergence/L12992_paid_source_supported_exchange_paths/evidence/util'
sys.path.insert(0,str(UTIL))
import support_bank as sb


def need(ok, msg):
    if not ok:
        raise RuntimeError(msg)


def strip(z, d):
    while (g:=gcd(z,d))>1:
        z//=g
    return z


def main():
    started=time.monotonic()
    n=sb.N0
    xx,ss=[n],[0]
    for t in range(150):
        x=xx[-1]
        xx.append((3*x+1)//2 if x % 2 else x//2)
        ss.append(ss[-1]+x % 2)
    A,B=sb.INIT
    need(n==59718906902231428199135911 and
         (A,B)==(133734320049626216811,308396621495008988467),'fixed source and original')
    q0=F(A*n+B,A)
    qA=q0*F(8388603,8388608)
    qB=qA*F(1487503360,1487503359)
    pp=[F(3**s,2**t) for t,s in enumerate(ss)]
    need(q0==F(xx[60]-xx[56])/(pp[60]-pp[56]),'actual initial return difference')
    U0,V0=sb.unit(q0.numerator),sb.unit(q0.denominator)
    cuts=range(71,149)
    Xmin=min(xx[t] for t in cuts)
    Hmax=max(2*isqrt(xx[t]**3)**2*xx[t] for t in cuts)
    cap=isqrt((Hmax+2*Xmin-1)//(2*Xmin))+1
    need(2*cap*cap*Xmin>=Hmax,'complete union height')
    print('building complete union bank',flush=True)
    trs=sb.triples(Xmin,cap)
    D=U0
    for M,Q,W,*_ in trs:
        D=strip(D,M*Q*W)
    need(len(trs)==45305,'declared enclosing bank size')
    need(D==621823867857481403 and U0//D==21757933 and gcd(D,11)==1,
         'nontrivial protected content of the unchanged initial original')
    need(all(gcd(D,M*Q*W)==1 for M,Q,W,*_ in trs),'protected content avoids every coordinate')
    print('triples',len(trs),'protected',D,flush=True)
    canonical=[]
    for s in range(149):
        for shift in (0,1):
            u=sb.unit(xx[s]+shift)
            canonical.append(dict(s=s,shift=shift,core=str(u),
                                  gcd_with_protected=str(gcd(u,D)),contains_protected=(u % D ==0)))
    need(all(int(row['gcd_with_protected'])==1 for row in canonical),
         'every zero/plus-one fibre is coprime to the protected content')

    # All ratios, unlike outgoing(..., kinds=('plant','exchange')), include
    # pure native ratios. Check the two tested fixed incoming rows at every cut.
    idx=sb.index(trs)
    rows=[]
    for name,q,first in (('qA',qA,72),('qB',qB,105)):
        U,V=sb.unit(q.numerator),sb.unit(q.denominator)
        denominators=[d for d in idx if U%d==0]
        occurrences=0
        outputs={}
        pure={}
        for t in range(first,149):
            X=xx[t]
            y=q*pp[t]
            if y.denominator**2>X**3 or y>2*X:
                continue
            for d in denominators:
                for top,bottom,M,CS,face in idx[d]:
                    ratio=F(top,bottom)
                    qp=q*ratio
                    yp=qp*pp[t]
                    if yp.denominator**2>X**3 or yp>2*X or 2*max(y,yp)<X:
                        continue
                    J=max(y,yp)*F(CS,M)
                    if 4*J>=X or J**16>X**15:
                        continue
                    # No support or terminal filter yet: this contains both.
                    need(V%sb.unit(qp.denominator)==0,'source denominator')
                    need(sb.unit(qp.numerator)%D==0,'all paid outputs retain protected content')
                    occurrences+=1
                    rec=outputs.setdefault(str(qp),dict(first=t,ratio=str(ratio),
                               V=str(sb.unit(qp.denominator)),U=str(sb.unit(qp.numerator)),
                               pure=(sb.unit(top)==sb.unit(bottom)==1)))
                    if rec['pure']:
                        pure.setdefault(str(ratio),dict(first=t,face=face,Jstar=str(J),qout=str(qp)))
        rows.append(dict(incoming=name,occurrences=occurrences,distinct_outputs=len(outputs),
                         outputs=outputs,pure=pure))
        print(name,'outputs',len(outputs),'pure',len(pure),'occurrences',occurrences,flush=True)
    result=dict(source=str(n),initial=[A,B],first_payment=71,interval=[71,148],
                Xmin=str(Xmin),Hmax=str(Hmax),union_cap=str(cap),
                triple_count=len(trs),initial_U=str(U0),initial_V=str(V0),
                protected=str(D),canonical_fibres=canonical,incoming_slices=rows,
                elapsed=time.monotonic()-started)
    (OUT/'fibre_bank.json').write_text(json.dumps(result,indent=2)+'\n')
    # Exact fresh triples are retained only as disposable output for additional
    # probes in this check; they must be regenerated when certifying the result.
    (OUT/'triples.json').write_text(json.dumps(trs)+'\n')
    print('canonical fibres containing protected',sum(v['contains_protected'] for v in canonical),
          'of',len(canonical),'elapsed',result['elapsed'],flush=True)


if __name__=='__main__':
    main()
