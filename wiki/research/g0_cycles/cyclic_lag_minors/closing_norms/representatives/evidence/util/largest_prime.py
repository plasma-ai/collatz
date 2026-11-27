"""Target largest closing-prime collisions at K<=12; finite X-form test only."""
from pathlib import Path
import itertools
import json
import math
import random
import sys

HERE=Path(__file__).resolve().parent
from arithmetic import CORE, OUTPUT
sys.path.insert(0,str(CORE))
import sympy as sp
from flint import nmod_poly,fmpz_poly
from support import require
from depth_audit import S,primitive


def arrays(w,mu=3):
    K,A=len(w),sum(w); b=0
    R2=[0]*K;Rm=[0]*A
    for j,e in enumerate(w):
        R2[K-1-j]=2**b;Rm[b]=mu**(K-1-j);b+=e
    return R2,Rm


def collide(w,p):
    K,A=len(w),sum(w);R2,Rm=arrays(w)
    g2=nmod_poly([-pow(2,A,p)]+[0]*(K-1)+[1],p).gcd(nmod_poly([v%p for v in R2],p))
    if g2.degree()==0:return None
    gm=nmod_poly([-pow(3,K,p)]+[0]*(A-1)+[1],p).gcd(nmod_poly([v%p for v in Rm],p))
    if gm.degree()==0:return None
    return [str(g2),str(gm)]


def exact(w):
    K,A=len(w),sum(w);R2,Rm=arrays(w)
    n2=abs(int(fmpz_poly([-2**A]+[0]*(K-1)+[1]).resultant(fmpz_poly(R2))))
    nm=abs(int(fmpz_poly([-3**K]+[0]*(A-1)+[1]).resultant(fmpz_poly(Rm))))
    require(n2 and nm,'coprime irreducible full orders')
    for p in (2,3):
        while n2%p==0:n2//=p
        while nm%p==0:nm//=p
    D=2**A-3**K
    return dict(word=w,D=D,S=S(w),N2=n2,Nmu=nm,G=math.gcd(n2,nm),
                false_positive=math.gcd(n2,nm)%D==0 and S(w)%D!=0)


def sample(K,A):
    count=math.comb(A-1,K-1)
    if count<=20000:
        cuts=itertools.combinations(range(1,A),K-1)
    else:
        rng=random.Random(1000*K+A)
        cuts=sorted({tuple(sorted(rng.sample(range(1,A),K-1))) for _ in range(10000)})
    for cs in cuts:
        t=(0,)+cs+(A,)
        w=tuple(t[i+1]-t[i] for i in range(K))
        # Exhaustive domains are reduced to a necklace. Random samples are
        # canonicalized so a deterministic sample is not reduced a second time.
        w=min(w[j:]+w[:j] for j in range(K))
        if primitive(w):yield w


def main():
    out=dict(scope='2<=K<=12, K<A<=2K+6, gcd(A,K)=1, D>0, largest prime of D<3000',
             pairs=[],collisions=[],false_positives=[])
    for K in range(2,13):
        for A in range(K+1,2*K+7):
            D=2**A-3**K
            if D<=0 or math.gcd(K,A)!=1:continue
            factors=sp.factorint(D);p=int(max(factors))
            if p>=3000:continue
            count=0;closing=0;common=0;seen=set()
            for w in sample(K,A):
                if w in seen:continue
                seen.add(w);count+=1
                if S(w)%p==0:closing+=1;continue
                witness=collide(w,p)
                if witness is None:continue
                common+=1;r=exact(w);r.update(prime=p,modular_factors=witness)
                out['collisions'].append(r)
                if r['false_positive']:out['false_positives'].append(r)
            out['pairs'].append(dict(K=K,A=A,D=D,P=p,compositions=math.comb(A-1,K-1),
                                     exhaustive_compositions=math.comb(A-1,K-1)<=20000,
                                     necklaces_tested=count,closing=closing,nonclosing_collisions=common))
            print(K,A,'necklaces',count,'nonclosing collisions',common,flush=True)
    # The known nonlargest-prime collision confirms that the filter can see one.
    w=(2,3,3,2,1,2,1,1)
    require(collide(w,73) is not None and S(w)%73,'known different-place collision')
    out['known_73']=exact(w)
    out['summary']=dict(tested=sum(r['necklaces_tested'] for r in out['pairs']),
                        collisions=len(out['collisions']),false_positives=len(out['false_positives']))
    (OUTPUT/'largest_prime.json').write_text(json.dumps(out,indent=2)+'\n')
    print('SUMMARY',out['summary'],flush=True)


if __name__=='__main__':main()
