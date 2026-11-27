"""Exhaustive two-comparison positive source paths on complete unit rows.

The ratio optimum is compared by exact integers. Summed heights and the
full defect are reported separately; no comparison-constant upper bound
or cofinal conclusion is inferred.
"""
from support import pc, require
import argparse
import json
import math
import os
import sys
import time
from fractions import Fraction as F
from pathlib import Path
from flint import fmpz

sys.set_int_max_str_digits(0)
from norm_lifts import norm, outside


def norm_ratio(ns,q=3):
    ns=[int(n) for n in ns]
    G=math.gcd(*ns);ns=[n//G for n in ns]
    require(all(ns) and sum(ns)==0, 'all(ns) and sum(ns)==0')
    return F(max(map(abs,ns)),math.prod(outside(n,q) for n in ns))


def search(name,rows):
    require(all(int(r['C'])==1 for r in rows), "all(int(r['C'])==1 for r in rows)")
    start=time.monotonic();n=len(rows);full=(1<<n)-1
    u=int(rows[0]['u']);v=int(rows[-1]['v']);P=sum(r['D'] for r in rows)
    phase=P;K=0;ts=[];bs=[];ps=[]
    for r in rows:
        require(3**r['D']*int(r['u'])+1==int(r['v'])<<r['k'], "3**r['D']*int(r['u'])+1==int(r['v'])<<r['k']")
        phase-=r['D'];bs.append(K);ps.append(phase)
        ts.append((1<<K)*3**phase);K+=r['k']
    source=3**P*u;total=sum(ts);z=source+total
    require(z==v<<K and v%3, 'z==v<<K and v%3')
    U=outside(u,3);powers=[3**p for p in ps]
    old=norm([source]+ts+[-z],3)
    direct=norm([source,total,-z],3)
    source,total,z,U,v=map(fmpz,(source,total,z,U,v))
    ts=list(map(fmpz,ts));powers=list(map(fmpz,powers))
    best_num=fmpz(0);best_den=fmpz(1);best=None;g=fmpz(0);previous_mask=0;checked=0;strict_compares=0
    for index in range(1,1<<n):
        if index%65536==0:
            print(name,'processed',index,'of',1<<n,'seconds',round(time.monotonic()-start,2),
                  'best Phi',round(best['Phi_sum'],6),flush=True)
        mask=index^(index>>1)
        changed=mask^previous_mask;j=changed.bit_length()-1
        g+=ts[j] if mask&changed else -ts[j]
        previous_mask=mask
        if mask==full:
            continue
        complement=full^mask
        imin=(mask&-mask).bit_length()-1;imax=mask.bit_length()-1
        jmin=(complement&-complement).bit_length()-1;jmax=complement.bit_length()-1
        s=source+g;rest=total-g;b=bs[jmin]
        gout=(g>>bs[imin])//powers[imax]
        sout=(s>>b)//powers[imax]
        rout=(rest>>b)//powers[jmax]
        require(all(x%6 in (1,5) for x in (gout,sout,rout)), 'all(x%6 in (1,5) for x in (gout,sout,rout))')
        G1=U.gcd(gout);G2=sout.gcd(v)
        num=(G1*G2)**2
        den_bits_lower=(gout.bit_length()-1)+(sout.bit_length()-1)+(rout.bit_length()-1)
        # num*best_den < 2^(its bit length sum), whereas best_num*den
        # is at least the following power of two. This rejection is exact.
        if best_num and num.bit_length()+best_den.bit_length() <= best_num.bit_length()-1+den_bits_lower:
            continue
        den=gout*sout*rout;strict_compares+=1
        if checked<32:
            actual=norm_ratio([source,g,-s])*norm_ratio([s,rest,-z])
            require(actual==F(int((1<<K)*num),int(U*den)), 'actual==F(int((1<<K)*num),int(U*den))')
            checked+=1
        if num*best_den>best_num*den:
            common=num.gcd(den);best_num=num//common;best_den=den//common
            phi=K+math.log2(int(best_num))-math.log2(int(U))-math.log2(int(best_den))
            H1=s//(powers[imax]*G1);H2=z//((1<<b)*G2)
            best=dict(mask=mask,selected=[j for j in range(n) if mask>>j&1],
                 group=str(g),sum=str(s),complement=str(rest),G1=str(G1),G2=str(G2),
                 Phi_sum=phi,S=math.log2(int(H1))+math.log2(int(H2)),D=old['Phi']-phi,
                 normalized_numerator=str(best_num),normalized_denominator=str(best_den))
    require(best is not None, 'best is not None')
    # Exact final comparison against the one-comparison path.
    best_ratio=F(int((1<<K)*best_num),int(U*best_den))
    direct_ratio=norm_ratio([source,total,-z])
    result=dict(name=name,n=n,K=K,source=str(u),endpoint=str(v),old=old,direct=direct,
        best=best,ratio_vs_direct=str(best_ratio/direct_ratio),
        candidates=(1<<n)-2,exact_comparisons=strict_compares,seconds=time.monotonic()-start)
    print('DONE',name,'n',n,'seconds',round(result['seconds'],2),'old',old['Phi'],
          'direct',direct['Phi'],'best',best['Phi_sum'],'S',best['S'],flush=True)
    return result
