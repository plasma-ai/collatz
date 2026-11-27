"""Exact cylinders 1^j,2,1^k,ell>H, with no period assumption.

Test SD for all such words of length at most M and every height at which
SD can fail. Use c=2^H-1; actual three-free seeds are precisely the
recorded seeds divisible by the three-part of c. A finite word bound is
not a uniform theorem.
"""
import json
import sys
from pathlib import Path

def require(ok, msg):
    if not ok:
        raise RuntimeError(msg)

M = 256
rows=[];bad=[];bad_unrestricted=[];tested=0;admitted=0
for m in range(2,M+1):
    N=3**m;P=m
    # R<2N and s<R/2^(P+1). If s>v, B*k=N*v+R<N*s+R,
    # with integer k>=1. Hence B<2N*(1+N/2^(P+1)).
    max_B=(2*N*((1<<(P+1))+N))>>(P+1)
    max_H=max_B.bit_length()
    invN=pow(N,-1,1<<(P+max_H+1))
    for j in range(m-1):
        k=m-2-j
        R=N+(1<<(j+1))*3**(k+1)-(1<<(m+1))
        require(0<R<2*N,'sparse R bound')
        for H in range(3,max_H+1):
            n=(1<<H)-1
            if j+1>=H:continue  # first ones-run cannot extend this far
            q=1<<(P+H+1)
            v=(n*R*invN)&(q-1)
            tested+=1
            if not 0<3*v<n:continue
            num=n*R-N*v
            require(num>0 and num%q==0,'candidate sign and divisibility')
            A=(num&-num).bit_length()-1;ell=A-P;s=num>>A
            require(ell>H and v%2==1 and s%2==1,'exact terminal parity')
            b=1
            while n%(3*b)==0:b*=3
            row={'m':m,'j':j,'k':k,'H':H,'ell':ell,'v':v,'s':s,
                 'three_part':b,'source_denominator_compatible':v%b==0,
                 'seed_comparison':s<=v,'eligible':3*s>=n}
            admitted+=1
            if s>v:
                bad_unrestricted.append(row)
                if v%b==0:bad.append(row)
            if len(rows)<100 or s>v:rows.append(row)
    if m%32==0:print('m',m,'tested',tested,'admitted',admitted,'bad',len(bad),'bad_unrestricted',len(bad_unrestricted),flush=True)
out={'max_m':M,'tested':tested,'admitted':admitted,'bad':bad,'bad_unrestricted':bad_unrestricted,'sample':rows}
require(tested == 9354687, 'complete bounded-word cylinder domain')
require(not bad_unrestricted, 'bounded-word SD conclusion')

print(json.dumps({k:v for k,v in out.items() if k!='sample'},indent=2),flush=True)
