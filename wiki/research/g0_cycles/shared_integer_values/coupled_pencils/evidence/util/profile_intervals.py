"""Rational-interval verification of the Green-kernel integer exclusions."""
from fractions import Fraction as F
from pathlib import Path
from math import prod
import json
import sys

HERE=Path(__file__).resolve().parent
OUT = HERE.parent / "output"
OUT.mkdir(exist_ok=True)
sys.path.insert(0,str(HERE))
from source_diagnostics import require
from lane_carries import A
source = A.ALGEBRA.source
prefixes = A.ALGEBRA.prefixes


def root_interval(q,k,bits=64):
    scale=2**bits
    goal=q*scale**k
    lo,hi=0,(q+1)*scale
    while hi-lo>1:
        mid=(lo+hi)//2
        if mid**k<=goal:lo=mid
        else:hi=mid
    return F(lo,scale),F(hi,scale)


def bounds(w,mult=3,force=1):
    k=len(w);Q=2**sum(w);D=Q-mult**k
    l,u=root_interval(Q,k)
    require((l-mult)*(u-mult)>0,'root interval avoids pole')
    s=prefixes(w)
    bl=[F(2**s[i])/u**i for i in range(k)]
    bu=[F(2**s[i])/l**i for i in range(k)]
    alpha=sorted((force/(l-mult),force/(u-mult)))
    require(alpha[0]>0,'positive physical source')
    ml,mu=alpha[0]*sum(bl)/k,alpha[1]*sum(bu)/k
    vv=[(ml/bu[i],mu/bl[i]) for i in range(k)]
    hm=sorted((1/(k*(l-mult)),1/(k*(u-mult))))
    total=F(0)
    for j in range(k):
        hs=sorted((l**(k-1-j)*mult**j/D,u**(k-1-j)*mult**j/D))
        total+=max(abs(hs[0]-hm[1]),abs(hs[1]-hm[0]))
    radius=abs(force)*(max(bu)-min(bl))*total/(2*min(bl))
    bands=[(a-radius,b+radius) for a,b in vv]
    allowed=[]
    for a,b in bands:
        aa=(a-1)/2;bb=(b-1)/2
        ka=-((-aa.numerator)//aa.denominator)
        kb=bb.numerator//bb.denominator
        allowed.append([2*z+1 for z in range(ka,kb+1)])
    empty=any(not a for a in allowed)
    unique=all(len(a)==1 for a in allowed)
    repeated=unique and len({a[0] for a in allowed})<k
    row_fail=unique and any(2**w[i]*allowed[(i+1)%k][0]-mult*allowed[i][0]!=force
                           for i in range(k))
    return dict(excluded=empty or repeated or row_fail,empty=empty,unique=unique,
                repeated=repeated,row_fail=row_fail,radius=radius,bands=bands,allowed=allowed)


def main():
    old=json.loads((OUT/'source_diagnostics.json').read_text())
    count=0
    for row in old['floating_profile_witnesses']:
        result=bounds(row['word'])
        require(result['excluded'],'every floating exclusion is exact')
        count+=1
    seventeen=[1,1,1,1,1,2,1,1,2,1,2,3,2,1,1,1,5]
    controls=[('unit trivial',[2],3,1),('minus through 5',[1,2],3,-1),
              ('minus through 17',[1,1,1,2,1,1,4],3,-1),
              ('five through 13',[1,1,5],5,1),('five through 17',[1,3,3],5,1),
              ('offset five short',[1,2,2],3,5),('offset five seventeen',seventeen,3,5),
              ('offset 59',[1,2,1,2,1,3],3,59),('offset 47',[1,1,1,4],3,47)]
    out=[]
    for name,w,m,c in controls:
        result=bounds(w,m,c)
        _,_,ys=source(w,m,c)
        require(all(y.denominator==1 and y.numerator%2==1 for y in ys),'physical odd integers')
        require(all(a<=y<=b for y,(a,b) in zip(ys,result['bands'])),'physical values in Green bands')
        require(not result['excluded'],'control survives Green exclusion')
        if c>0:
            a=min(ys)
            require(2**sum(w)<=prod(F(m)+F(c)/(a+2*j) for j in range(len(w))),
                    'physical control survives spacing')
        out.append(name)
    result=dict(exact_profile_exclusions=count,physical_controls=out,
                method='integer dyadic root enclosure at 64 bits, rational interval arithmetic')
    (OUT/'profile_intervals.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result,indent=2),flush=True)

    return result


if __name__=='__main__':
    main()
