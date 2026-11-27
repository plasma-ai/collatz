"""Test pure-native assistance into an actual return-difference fibre.

Fixed source, initial original, payment71 and constants. Three fully charged
fresh steps are followed by the exhaustive enclosing-bank fibre interfaces
U0/11 -> 43*U0/V or 1417*U0/V, V in {1,11}, with all native powers.
"""
from fractions import Fraction as F
from functools import lru_cache
from math import gcd
from pathlib import Path
import json
import sys
import time

HERE=Path(__file__).resolve().parent
OUT=HERE.parent/'output'
OUT.mkdir(exist_ok=True)
sys.path.insert(0,str(HERE))
import fibre_bank as fb
sb,need=fb.sb,fb.need


def main():
    started=time.monotonic()
    n=sb.N0
    xx,ss=[n],[0]
    for t in range(150):
        x=xx[-1]
        xx.append((3*x+1)//2 if x%2 else x//2)
        ss.append(ss[-1]+x%2)
    P=[F(3**s,2**t) for t,s in enumerate(ss)]
    A,B=sb.INIT
    q0=F(A*n+B,A)
    qA=q0*F(8388603,8388608)
    qB=qA*F(1487503360,1487503359)
    U0=sb.unit(q0.numerator)
    scale=F(2**19,3**12)
    triples=json.loads((OUT/'triples.json').read_text())
    differences=[(j,i,abs(xx[j]-xx[i])) for j in range(1,149) for i in range(j) if xx[j]!=xx[i]]

    @lru_cache(None)
    def residual(z,t,den=False):
        z=sb.unit(z)
        if den:
            z=fb.strip(z,11)
        z=fb.strip(z,U0)
        for j,i,d in differences:
            if j>t or z==1:
                break
            z=fb.strip(z,d)
        return z

    def body(q,t):
        y=q*P[t]
        return 0<y<=2*xx[t] and y.denominator**2<=xx[t]**3

    def edge(q,r,t,terminal):
        ratio=r/q
        R,S=ratio.as_integer_ratio()
        y,yp=q*P[t],r*P[t]
        CS=sb.unit(R*S*(R-S))
        J=y*CS/S
        N,a=y.as_integer_ratio(); M,c=yp.as_integer_ratio(); G=gcd(c*N,a*M)
        need(J==F(G,a*c)*sb.unit(c*N//G)*sb.unit(a*M//G)*sb.unit((a*M-c*N)//G),'independent price')
        lam=2*(1-ratio)
        outputs=residual(r.numerator,t)
        defects=residual(lam.numerator,t)
        denoms=residual(lam.denominator,t,True)
        paid=(body(q,t) and body(r,t) and body(r,terminal) and body(q/2,t)
              and 2*max(y,yp)>=xx[t] and 4*J<xx[t] and J**16<=xx[t]**15
              and sb.unit(q.numerator)%sb.unit(S)==0)
        return dict(t=t,terminal=terminal,q_in=str(q),q_out=str(r),ratio=str(ratio),
                    Jstar=str(J),leadings=[a,c],terminal_leading=(r*P[terminal]).denominator,
                    fully_paid=paid,supported=(outputs==defects==denoms==1),
                    residuals=[str(outputs),str(defects),str(denoms)],
                    U=str(sb.unit(r.numerator)),V=str(sb.unit(r.denominator)))

    chain=[(q0,qA,71,104),(qA,qB,104,105),(qB,qB*scale,105,106),
           (qB*scale,qA*scale,106,107),(qA*scale,q0*scale,107,108)]
    prefix=[edge(*e) for e in chain]
    need(all(e['fully_paid'] and e['supported'] for e in prefix),'same-root native-assisted prefix pays fully')
    need(len({e['q_out'] for e in prefix}|{str(q0)})==6,'six distinct acquired originals')
    need(q0*scale!=q0 and sb.unit((q0*scale).numerator)==U0,'new point in old observed fibre')
    direct=q0*scale/qB
    need(direct==F(134217728,136048815),'direct block multiplier')
    direct_price_factor=F(sb.unit(direct.numerator*direct.denominator*
                                 (direct.numerator-direct.denominator)),direct.denominator)
    need(direct_price_factor==F(1831087,81),'complete unpayable composed price')
    need(all(not edge(qB,q0*scale,t,t+1)['fully_paid'] for t in range(105,149)),
         'the composed comparison fails everywhere in the declared window')
    print('five complete edges and six distinct originals',flush=True)
    out=[]
    for k in (43,1417):
        candidates={}
        for M,Q,D,CS,*_ in triples:
            for R,S in ((Q,M),(M,Q),(D,M),(M,D)):
                for V in (1,11):
                    if F(sb.unit(R),sb.unit(S))==F(k*11,V):
                        candidates.setdefault((R,S,V),CS)
        results=[]
        for (R,S,V),CS in candidates.items():
            r=q0*scale*F(R,S)
            need(sb.unit(r.numerator)==k*U0 and sb.unit(r.denominator)==V,'exact source fibre')
            paid=[]
            supported=[]
            for t in range(108,149):
                e=edge(q0*scale,r,t,t+1)
                if e['fully_paid']:
                    paid.append(e)
                    if e['supported']:
                        supported.append(e)
            results.append(dict(ratio=str(F(R,S)),V=V,paid_count=len(paid),supported_count=len(supported),
                                first_paid=paid[0] if paid else None,last_paid=paid[-1] if paid else None,
                                unsupported_at148=str(residual(R-S,148)),
                                ratio_defect=str(abs(R-S))))
        summary=dict(target_multiple=k,bank_ratios=len(candidates),
                     paid_occurrences=sum(x['paid_count'] for x in results),
                     supported_occurrences=sum(x['supported_count'] for x in results))
        need((summary['bank_ratios'],summary['paid_occurrences'],summary['supported_occurrences'])
             == ((5,41,0) if k==43 else (0,0,0)), 'complete direct fibre interface')
        out.append(dict(summary=summary,results=results))
        print(summary,flush=True)
    result=dict(source=str(n),initial=[A,B],first_payment=71,native_ratio=str(scale),
                prefix=prefix,direct_ratio=str(direct),direct_price_factor=str(direct_price_factor),
                source_fibre_interfaces=out,elapsed=time.monotonic()-started)
    (OUT/'native_bridge.json').write_text(json.dumps(result,indent=2)+'\n')
    print('elapsed',result['elapsed'],flush=True)


if __name__=='__main__':
    main()
