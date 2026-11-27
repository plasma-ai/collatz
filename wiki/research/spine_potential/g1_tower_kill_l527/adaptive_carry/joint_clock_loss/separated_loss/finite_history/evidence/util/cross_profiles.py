"""Exact polynomial rearrangement controls and bounded one-edge diagnostics."""
import json
import math
from paths import HERE, ASSETS

from finite_horizon import (
    inverse_family, forward_family, access_box, one_return_box, lg, need,
)
from chain import out




def main():
    rows=[]
    for h in (1,2):
        for s in (2,3,4):
            base,banks=inverse_family(h,s)
            a=3**h
            for step in (0,1):
                k=base['K']+step*base['period']
                z=1 << k
                m=1
                for _ in range(s):
                    need((z*m-1)%a==0,'complete inverse prefix')
                    m=(z*m-1)//a
                for N in (h,h+5,h+11):
                    # A legal direct entry; all coefficients and every term retained.
                    C=(m << N)-a
                    if C<=0:
                        continue
                    terms=[(a**j*z**(s-1-j)) << N for j in range(s)]+[a**(s+1),a**s*C]
                    need(sum(terms)==1 << (N+s*k),'positive access substitution (1)')
                    need(all(t>0 for t in terms),'all access terms positive')
                    need(min((t & -t).bit_length()-1 for t in terms)==0,'binary minimum zero')
                    need(math.gcd(m*C,6)==1 and m>0,'original integer bank and full coefficient')
                    need(math.prod(out(t) for t in terms)==C,'complete access outside product')
                best=access_box(m,h,128)
                rows.append(dict(family='inverse_access',h=h,s=s,k=k,
                    source_log=lg(m),tested_access_cost=-best['score'],
                    cost_over_logM=-best['score']/lg(m),expected_limit=1.01,
                    cap_K=128,choice=best))
            f=forward_family(h,s)
            b=1 << h
            c=1 if h==1 else b-3
            for step in (0,1):
                d=f['D']+step*f['period']
                w=3**d
                u=1
                for _ in range(s):
                    need((w*u+c)%b==0,'complete forward prefix')
                    u=(w*u+c)//b
                for E in (h,h+3,h+7):
                    N=(3**E*u).bit_length()
                    C=(1 << N)-3**E*u
                    terms=[3**E*w**s]+[c*3**E*b**j*w**(s-1-j) for j in range(s)]+[b**s*C]
                    need(sum(terms)==1 << (N+h*s),'positive return substitution (2)')
                    need(all(t>0 for t in terms),'all return terms positive')
                    need(min((t & -t).bit_length()-1 for t in terms)==0,'binary minimum zero')
                    need(math.gcd(u*C,6)==1 and u>0,'original integer bank and full coefficient')
                    need(math.prod(out(t) for t in terms)==c**s*C,'complete return outside product')
                best=one_return_box(u,h,128)
                rows.append(dict(family='forward_return',h=h,s=s,d=d,
                    source_log=lg(u),tested_return_floor=max(0,best['score']),
                    floor_over_logU=max(0,best['score'])/lg(u),expected_limit=0,
                    cap_D=128,choice=best))
    (HERE/'cross_profiles.json').write_text(json.dumps(rows,indent=2)+'\n')
    for r in rows:
        print(json.dumps(r),flush=True)


if __name__=='__main__':
    main()
