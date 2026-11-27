"""Exact finite test of a three-run paired-word residual.

The identity is re-derived by
geometric series for 22, 122, 1122.  The finite box is only a calibration,
not the proposed all-parameter ordinary exclusion.
"""
from pathlib import Path
from profile_locations import ROOT, OUTPUT
from math import gcd
import json

HERE=OUTPUT


def need(ok,label):
    if not ok:raise RuntimeError(label)


def numerator(word):
    n=A=0
    for e in word:n=3*n+(1<<A);A+=e
    return n


def values(p,s,r):
    bp,ap=16**p,9**p
    bc,ac=32**(2*s),27**(2*s)
    be,ae=64**r,81**r
    D=bp*bc*be-ap*ac*ae
    rho=(bp-ap)*ac*ae+bp*(23*(bc-ac)//5)*ae+bp*bc*(73*(ae-be)//17)
    J=42*bp*bc-17*bp*ac-25*ap*ac
    M=(1<<(2*p+5*s+3*r))+3**(p+3*s+2*r)
    need(85*rho+365*D==18*ae*J,'three-run exact identity')
    need(D%M==0 and J>0,'positive residual and actual half factor')
    return D,rho,J,M


def main():
    count=direct=necessary_hits=ho=ordinary=bad85=0;hits=[];small=[]
    for p in range(1,25):
        for s in range(1,25):
            r=1
            while True:
                D,rho,J,M=values(p,s,r)
                if D<=0:break
                count+=1
                if p<=6 and s<=6:
                    w=[2,2]*p+[1,2,2]*(2*s)+[1,1,2,2]*r
                    need(numerator(w)==rho,'direct physical-word numerator')
                    direct+=1
                if gcd(85,M)>1:bad85+=1
                if J%M==0:
                    necessary_hits+=1
                    hits.append(dict(p=p,s=s,r=r,D=D,rho=rho,J=J,M=M,
                                     half_ordinary=rho%M==0,ordinary=rho%D==0,
                                     gcd85=gcd(85,M)))
                if rho%M==0:ho+=1;need(J%M==0,'HO necessary residual')
                if rho%D==0:ordinary+=1;need(J%D==0,'ordinary necessary residual')
                if len(small)<4:small.append(dict(p=p,s=s,r=r,D=D,rho=rho,J=J,M=M))
                r+=1;need(r<10000,'finite-box positive range completes')
    out=dict(domain='1<=p,s<=24; every positive-D r>=1',positive_words=count,
             direct_physical_checks=direct,half_residual_hits=necessary_hits,
             half_ordinary=ho,ordinary=ordinary,nonunit85_cases=bad85,
             examples=small,hits=hits)
    (HERE/'three_run_residual_first_test.json').write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps(out,indent=2),flush=True)


if __name__=='__main__':main()
