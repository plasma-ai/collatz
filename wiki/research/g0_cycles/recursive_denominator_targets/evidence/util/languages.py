"""Whole-source rank and full-divisor checks, repeated presentations, native controls.
Finite word checks supplement the bridge coefficient identities, not replace them.
"""
import json,itertools
from math import gcd
from .literal import N,D,F,decode,require,root,rank,smoothpart
from .bridges import certify
from .core import SOURCE_ASSET


def check_languages():
    maps={'U':('1',('21/32','25/32')),'S':('11',('21/16','29/16')),'G':('121',('63/32','91/32')),'H':('1211',('63/64','91/64'))}
    certs={(s,t):certify(tuple(map(int,p)),fi,fo) for s,(p,fi) in maps.items() for t,(_,fo) in maps.items()}
    require(all(certs.values()),'sixteen symbolic certificates')
    def image(ce,n):
        if n<ce['threshold']:return None
        if n<ce['shift']:return ce['small'][n]
        return ce['prefix']+(2,)*(n-ce['shift'])+ce['suffix']

    def check(w,t,al,be,prime):
        require(len(w)==len(t) and sum(w)==sum(t),'complete counts')
        require(N(t)==al*N(w)+be*D(w),'complete identity')
        g=gcd(N(w),abs(D(w)));gg=gcd(N(t),abs(D(t)))
        require(gg==g*gcd(prime,abs(D(w))//g),'entire gcd factor')
        if D(w)>0:
            require(max(t)>=3,'nonbinary whole positive target')
            if root(w)==w:require(rank(t)<rank(w),'original primitive rank')

    usgh=0;usgh_positive=0;usgh_primitive=0
    for m in range(1,4):
     for specs in itertools.product([(s,n) for s in maps for n in range(1,6)],repeat=m):
        imgs=[]
        for i,(s,n) in enumerate(specs):
            ce=certs[s,specs[(i+1)%m][0]];im=image(ce,n)
            if im is None:break
            imgs.append(im)
        else:
            w=sum((tuple(map(int,maps[s][0]))+(2,)*n for s,n in specs),());t=sum(imgs,())
            al,be=map(F,maps[specs[0][0]][1]);check(w,t,al,be,7);usgh+=1
            if D(w)>0:usgh_positive+=1;usgh_primitive+=(root(w)==w)
            if root(w)==w and D(w)>0:
                for h in (2,3):
                    check(w*h,t*h,al,be,7)
                    require(rank(t*h)<rank(w),'repeated presentation charged to source root')

    scalar=(F(37,18),F(-1,18));pcerts={r:certify((1,)*r,scalar,scalar) for r in (1,2,3)}
    require(all(pcerts.values()),'three scalar certificates')
    cc=0
    for m in range(1,4):
     for specs in itertools.product([(r,n) for r in (1,2,3) for n in range(3,7)],repeat=m):
        if any(n<pcerts[r]['threshold'] for r,n in specs):continue
        w=sum(((1,)*r+(2,)*n for r,n in specs),());t=sum((image(pcerts[r],n) for r,n in specs),())
        check(w,t,*scalar,37);cc+=1
        if root(w)==w and D(w)>0:
          for h in (2,3):check(w*h,t*h,*scalar,37);require(rank(t*h)<rank(w),'scalar repeated charge')

    # Every retained class is tested on its primitive root, then lifted to its original presentation.
    fixed=[('M-U',F(21,32),F(25,32)),('M-S',F(21,16),F(29,16)),('G',F(63,32),F(91,32)),('H',F(63,64),F(91,64)),('mixed37',*scalar),('long3',F(391,81),F(-310,81))]
    coverage=[]; repeated=0
    for cellrow in json.loads(SOURCE_ASSET.read_text()):
     for row in cellrow['classes']:
        presented=tuple(row['source']);w=root(presented);h=len(presented)//len(w);repeated+=(h>1);hits=[]
        for rot in range(len(w)):
          u=w[rot:]+w[:rot]
          for name,al,be in fixed:
            t=decode(al*N(u)+be*D(u),len(u),sum(u))
            if t is None or max(t)<3:continue
            check(u,t,al,be,smoothpart(al.numerator));require(rank(t)<rank(w),'retained source rank')
            gg=gcd(N(t*h),D(t*h));g0=gcd(N(u*h),D(u*h))
            require(gg%g0==0,'full original presentation divisor')
            hits.append(dict(name=name,rotation=rot,target=t,source_gcd=g0,target_gcd=gg,source_rank=rank(w),target_rank=rank(t)))
        coverage.append(dict(K=cellrow['K'],A=cellrow['A'],g=row['g'],source=presented,multiplicity=h,hits=hits))
    require(len(coverage)==206,'retained census size')
    # A=2K positive-one boundary: no nonbinary target at full divisor.
    require(D((2,2))==N((2,2))==7,'word22 boundary')
    require(all(N(t)%7 for t in ((1,3),(3,1))),'excluded boundary remains excluded')

    def odd_orbit(start,m,c,steps=100):
        x=start;seen={};vals=[];es=[]
        while x not in seen and len(vals)<steps:
            seen[x]=len(vals);vals.append(x);v=m*x+c;require(v!=0,'nonzero control')
            a=(abs(v)&-abs(v)).bit_length()-1;require(a>0,'odd control integral next')
            es.append(a);x=v//2**a
        require(x in seen,'finite control orbit closed')
        j=seen[x];return dict(start=start,m=m,c=c,prefix=vals[:j],cycle=vals[j:],word=es[j:])
    controls=[odd_orbit(x,3,-1) for x in (1,5,17)]+[odd_orbit(x,3,1) for x in (-1,-5,-17,1)]+[odd_orbit(x,5,1) for x in (13,17)]+[odd_orbit(x,3,5) for x in (1,3,5)]
    for c in controls:
        w=tuple(c['word']);m,off=c['m'],c['c'];require(F(off*N(w,m),D(w,m))==c['cycle'][0],'native control fixed point')
    # The smallest literal M block is not a multiplier-5 identity.
    u=(1,2,2);t=(1,1,3)
    require(32*N(t,5)!=21*N(u,5)+25*D(u,5),'unit-three coefficient control')
    summary=dict(usgh=usgh,usgh_positive=usgh_positive,usgh_primitive=usgh_primitive,mixed37=cc,retained_classes=206,repeated_presentations=repeated,retained_accepted=sum(bool(c['hits']) for c in coverage),retained_exact=sum(any(h['source_gcd']==h['target_gcd'] for h in c['hits']) for c in coverage),controls=controls)
    return dict(summary=summary, coverage=coverage, certificates=certs)
