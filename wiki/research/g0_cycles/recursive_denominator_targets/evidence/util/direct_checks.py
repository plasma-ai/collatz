"""Direct numerator-set, complete presentation and native control checks."""
import json
from math import gcd,comb
from .literal import N,D,F,cell,root,rank,require
from .quotients import describe
from .core import ASSETS, SOURCE_ASSET

def direct_n(w,m=3):
    a=0;out=0
    for j,e in enumerate(w):out+=m**(len(w)-1-j)*2**a;a+=e
    return out
def src(runs):return sum(((1,1)+(2,)*n for n in runs),())


def check_direct(record, selected):
    # Independent direct-set test: no numerator decoder is used here.
    groups=[src(c) for k in range(1,5) for c in cell(k,4)]
    sets={(len(u),sum(u)):{direct_n(t) for t in cell(len(u),sum(u))} for u in groups}
    u,v=src((4,)),src((1,3));nu,du,nv,dv=direct_n(u),D(u),direct_n(v),D(v);det=nu*dv-nv*du
    found=set()
    for nt in sets[len(u),sum(u)]:
     for nv2 in sets[len(v),sum(v)]:
        al=F(nt*dv-nv2*du,det);be=F(nu*nv2-nv*nt,det)
        if not al:continue
        if all(al*direct_n(w)+be*D(w) in sets[len(w),sum(w)] for w in groups):found.add((str(al),str(be)))
    expected={(r['alpha'],r['beta']) for r in record['group_maps']['survivors']}
    require(found==expected and len(found)==15,'all rational common-map classification')

    retained=[];repeated=0
    for cr in json.loads(SOURCE_ASSET.read_text()):
     for row in cr['classes']:
        w=tuple(row['source']);v=root(w);h=len(w)//len(v);desc=describe(v);repeated+=h>1
        require(gcd(direct_n(w),D(w))==row['g'],'original retained gcd')
        for valley in desc['valleys']:
            i=valley['index'];z=v[i:]+v[:i];n=valley['previous_n'];r=valley['r']
            for mult in {h,2,3}:
                zz=z*mult;dd=D(zz);gg=gcd(direct_n(zz),dd);cc=direct_n(zz[:-n])-D(zz[:-n])
                require(direct_n(zz)-dd==3**n*cc,'original intermediate divisor transport')
                require(gcd(cc//2,dd)==gg,'original complete gcd')
                require(F(cc,2*dd)==F(valley['t']),'repeated normalized tail quotient')
                require(F(direct_n(zz)+dd,2**(r+1)*dd)==F(valley['h']),'repeated normalized one-run quotient')
        retained.append(dict(source=w,multiplicity=h,weak=desc['passes_size'],strong=desc['passes_strong_size']))
    require(len(retained)==206 and repeated==38,'all retained classes and repeats')

    inputs=json.loads((ASSETS / 'selector_sources.json').read_text())
    guard=tuple(map(int,inputs['donor_guard_source']));gd=describe(guard)
    gv=min(gd['valleys'],key=lambda v:F(v['t']))
    require(gd['G']==71 and gd['delta']==71515 and F(gv['t'])==F(12821,71515),'guarded donor fails the weak full-source size bound')
    for h in (2,3):
        j=gv['index'];z=(guard[j:]+guard[:j])*h;n=gv['previous_n'];c=direct_n(z[:-n])-D(z[:-n])
        require(F(c,2*D(z))==F(gv['t']),'guard repeated full-source quotient')

    require(selected['primitive_necklaces']==comb(17,10)//17==1144,'complete cell necklace count')
    for row in selected['rows']:
        w=tuple(row['source']);j=row['rotation'];w=w[j:]+w[:j];t=tuple(row['target']);g=gcd(direct_n(w),D(w))
        for h in (1,2,3):
            gg=gcd(direct_n(w*h),D(w*h))
            require(direct_n(t*h)%gg==0 and rank(t*h)<rank(w),'complete presentation admission and original rank')
        require(gcd(direct_n(t),D(t))==row['target_gcd'],'reported complete target gcd')
        if row['exact_target'] is not None:
            tt=tuple(row['exact_target'])
            for h in (1,2,3):
                require(gcd(direct_n(tt*h),D(tt*h))==gcd(direct_n(w*h),D(w*h)) and rank(tt*h)<rank(w),'exact original gcd and primitive rank')

    # This refutes unrestricted monotonicity on fixed-count open paths only.
    mon=[]
    for start in (2037,2039):
        x=start;w=[]
        for _ in range(6):
            b=3*x+1;e=(b&-b).bit_length()-1;w.append(e);x=b//2**e
        require(sum(w)==10 and D(w)>0,'contracting common counts')
        mon.append(dict(start=start,end=x,word=w,N=direct_n(w),D=D(w)))
    require(mon[0]['end']>mon[1]['end'],'explicit monotonicity counterexample')

    controls=[]
    for m,c,start in ((3,-1,1),(3,-1,5),(3,-1,17),(3,1,-1),(3,1,-5),(3,1,-17),(5,1,13),(5,1,17),(3,1,1)):
        x=start;states=[];w=[]
        while x not in states:
            states.append(x);b=m*x+c;require(b!=0,'nonzero native control')
            e=(abs(b)&-abs(b)).bit_length()-1;require(e>0,'native valuation');w.append(e);x=b//2**e
        require(x==start and (2**sum(w)-m**len(w))*start==c*direct_n(w,m),'native full cycle')
        controls.append(dict(multiplier=m,forcing=c,states=states,word=w))
    require(N((2,2))==D((2,2))==7 and all(N(t)%7 for t in ((1,3),(3,1))),'excluded positive-one boundary')
    for q,order in ((7,6),(25,10),(37,36)):
        a=3*pow(2,-1,q)%q
        require(pow(a,order,q)==1 and all(pow(a,j,q)!=1 for j in range(1,order)),'balanced substitution source resonance')

    out=dict(common_maps=len(found),retained_classes=len(retained),repeated_presentations=repeated,retained_weak=sum(r['weak'] for r in retained),retained_strong=sum(r['strong'] for r in retained),size_sources=len(selected['rows']),size_strong=sum(r['strong'] for r in selected['rows']),size_first_exact_gcd=sum(r['G']==r['target_gcd'] for r in selected['rows']),size_repaired_exact_gcd=sum(r['exact_target'] is not None for r in selected['rows']),monotonicity_counterexample=mon,controls=controls,retained=retained)
    return out
