"""Divisor-directed alternative to the unsupported direct 43-fibre edge.

The unique complete-source-supported bank triple containing43 requires a
small incoming carrier divisible by240973=73*3301, or a near step. Test one
provisioning edge followed by its recovery, after the retained 48 block,
and after the native bridge. Both paths retain the original payment71.
"""
from fractions import Fraction as F
from functools import lru_cache
from pathlib import Path
from math import gcd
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
    n=sb.N0;xx,ss=[n],[0]
    for _ in range(150):
        x=xx[-1];xx.append((3*x+1)//2 if x%2 else x//2);ss.append(ss[-1]+x%2)
    P=[F(3**s,2**t) for t,s in enumerate(ss)]
    A,B=sb.INIT;q0=F(A*n+B,A);qA=q0*F(8388603,8388608);qB=qA*F(1487503360,1487503359)
    U0=sb.unit(q0.numerator)
    diffs=[(j,abs(xx[j]-xx[i])) for j in range(1,149) for i in range(j) if xx[j]!=xx[i]]
    trs=json.loads((OUT/'triples.json').read_text());idx=sb.index(trs)
    M,Q,D,CS=10460594176,10460353203,240973,300493331
    need(M-Q==D and sb.unit(M)*sb.unit(Q)*sb.unit(D)==CS,'unique supported43 triple')
    need(sb.unit(M)==29*43 and D==73*3301,'exact recovery demand')

    @lru_cache(None)
    def supported_from(z,den=False):
        z=sb.unit(z)
        if den:z=fb.strip(z,11)
        z=fb.strip(z,U0)
        if z==1:return 0
        for j,d in diffs:
            z=fb.strip(z,d)
            if z==1:return j
        return 149

    def body(q,t):
        y=q*P[t]
        return 0<y<=2*xx[t] and y.denominator**2<=xx[t]**3

    def admissible(q,r,t,terminal=None):
        R,S=(r/q).as_integer_ratio();y,yp=q*P[t],r*P[t]
        if R==S:return None
        J=y*sb.unit(R*S*(R-S))/S
        N,a=y.as_integer_ratio();N2,a2=yp.as_integer_ratio();g=gcd(a2*N,a*N2)
        need(J==F(g,a*a2)*sb.unit(a2*N//g)*sb.unit(a*N2//g)*sb.unit((a*N2-a2*N)//g),'full native price')
        if not(body(q,t) and body(r,t) and body(q/2,t) and 2*max(y,yp)>=xx[t]
               and 4*J<xx[t] and J**16<=xx[t]**15 and sb.unit(q.numerator)%sb.unit(S)==0):return None
        if terminal is not None and not body(r,terminal):return None
        if max(supported_from(r.numerator),supported_from(R-S),supported_from(S,True))>t:return None
        return dict(t=t,terminal=terminal,q_in=str(q),q_out=str(r),ratio=str(F(R,S)),J=str(J),
                    leadings=[a,a2],terminal_leading=(r*P[terminal]).denominator if terminal else None)

    summaries=[]
    for name,q in [('retained48',qB*F(3**48-1,3**48)),('native_bridge',q0*F(2**19,3**12))]:
        U=sb.unit(q.numerator)
        need(U%73==0 if name=='retained48' else True,'73 already supplied')
        near=[admissible(q,q*F(M,Q),t,t+1) for t in range(108,149)]
        need(all(e is None for e in near),'direct unit-divisor introduction does not pay')
        need(all((q*P[t]*F(CS,Q))**16>xx[t]**15 for t in range(108,149)),
             'the direct near-up introduction fails the power price at every tested cut')
        options={}
        for s in idx:
            if U%s:continue
            for top,bottom,_,_,_ in idx[s]:
                r=q*F(top,bottom)
                if sb.unit(r.numerator)%D==0:options.setdefault(r,(top,bottom))
        first=[];blocks=[]
        for r in options:
            R1,S1=(r/q).as_integer_ratio()
            CS1=sb.unit(R1*S1*(R1-S1))
            if name=='retained48':
                need(all(r*P[t]>2*xx[t] for t in range(108,148)),
                     'the sole provisioning candidate exceeds every current value cap')
                need(all((q*P[t]*CS1/S1)**16>xx[t]**15 and
                         4*q*P[t]*CS1/S1>=xx[t] for t in range(108,148)),
                     'the sole provisioning candidate fails both complete prices')
                need(supported_from(r.numerator)==149 and supported_from(R1-S1)==149,
                     'the sole provisioning candidate lacks both output and defect support')
            born=None
            for t in range(108,148):
                e=admissible(q,r,t)
                if e is not None:
                    born=e;break
            if born is None:continue
            first.append(born)
            w=r*F(M,D)
            for v in range(born['t']+1,149):
                f=admissible(r,w,v,v+1)
                if f is not None:
                    e=admissible(q,r,born['t'],v)
                    need(e is not None,'first edge transported to actual second cut')
                    blocks.append(dict(first=e,recovery=f))
        summary=dict(source_stage=name,incoming_U=str(U),bank_candidates_with_full_recovery_divisor=len(options),
                     complete_supported_first_edges=len(first),complete_two_edge_blocks=len(blocks),
                     direct_near_up_paid=sum(e is not None for e in near),
                     support_cut_73=supported_from(73),support_cut_3301=supported_from(3301))
        need((len(options),len(first),len(blocks))==((1,0,0) if name=='retained48' else (0,0,0)),
             'complete finite divisor-provisioning test')
        summaries.append(dict(summary=summary,first_edges=first,blocks=blocks))
        print(summary,flush=True)
    out=dict(source=str(n),first_payment=71,triple=[M,Q,D,CS],summaries=summaries,
             elapsed=time.monotonic()-started)
    (OUT/'provision_43.json').write_text(json.dumps(out,indent=2)+'\n')
    print('elapsed',out['elapsed'],flush=True)


if __name__=='__main__':main()
