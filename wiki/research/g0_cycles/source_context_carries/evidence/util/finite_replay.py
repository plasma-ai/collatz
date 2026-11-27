"""Replay exact selected witnesses without repeating relation searches."""
from collections import defaultdict
from fractions import Fraction as F
from math import factorial
import json
from pathlib import Path

from core import excursion,need,row,source,strip
from raw_refinement import refine

HERE = Path(__file__).resolve().parent.parent


def signature_check(w,supp,signs):
    """Check the complete proposed code on two displayed subsets."""
    K=len(w)
    for t in range(1,K+1):
        counts=defaultdict(lambda:[0,0])
        for i,e in zip(supp,signs):
            v=tuple(w[(i+k)%K] for k in range(t))
            counts[v][e<0]+=1
        if t==1:
            need(all(a==b for a,b in counts.values()),'exact first-letter code')
        else:
            M=2*3**t
            need(all(a//M==b//M for a,b in counts.values()),'context count-band code')


def main():
    need(F(2,3)+F(2,81)>F(69,100),'lower ln2 certificate')
    need(sum(F(7,10)**k/factorial(k) for k in range(6))>2,'upper ln2 certificate')
    need(sum(F(11,10)**k/factorial(k) for k in range(8))>3,'upper ln3 certificate')
    coeff=F(23,12)*F(69,100)-F(11,10)
    need(coeff>F(1,5),'entropy slope')
    K=8192
    upper=(15+16*13+129*15)*F(7,10)
    need(F(K,5)>upper,'large-K threshold')
    deriv=F(17,K)+(15*F(7,10)+2)/128
    need(deriv<F(1,5),'monotone threshold margin')
    print('exact constant certificate: K>=8192, margin',F(K,5)-upper,flush=True)

    out={}
    # Forty distinct ordinary starts give a concrete affine-charge exit
    # if the depth-two count bands are omitted. They are not one cycle.
    end1=[17+18*k for k in range(19)]
    end2=[13+18*k for k in range(19)]
    layer1=[((2*y-1)//3,1) for y in end1]+[((2*sum(end1)-1)//3,-1)]
    layer1 += [((4*y-1)//3,-1) for y in end2]+[((4*sum(end2)-1)//3,1)]
    starts=[((2*y-1)//3,s) for y,s in layer1]
    need(len({x for x,s in starts})==40,'distinct charge-test starts')
    need(sum(s for x,s in starts)==0 and sum(s*x for x,s in starts)==0,
         'charge-test root balance')
    counts=defaultdict(int);sums=defaultdict(int);bands=defaultdict(lambda:[0,0])
    for x,s in starts:
        y,e=row(x,1);need(e==1,'charge-test common first row')
        z,e=row(y,1);counts[e]+=s;sums[e]+=s*z;bands[e][s<0]+=1
    need(dict(counts)=={1:18,2:-18} and not any(sums.values()),'nonzero affine charge')
    need(any(a//18!=b//18 for a,b in bands.values()),'count bands reject charge loss')
    out['charge_test']=dict(starts=starts,counts=dict(counts),sums=dict(sums))
    print('count-band guard retains the explicit plus/minus 18 charge',flush=True)
    words=json.loads((HERE/'assets'/'words.json').read_text())
    w=words['tall1224'];supp=[3,309,615,921];sgn=[1,-1,1,-1]
    signature_check(w,supp,sgn)
    out['raw_tall']=refine(w,supp,sgn)
    print('tall source first raw carry depth',out['raw_tall']['first_depth'],
          'ratio',[float(F(v)) for v in out['raw_tall']['core_ratios']],flush=True)

    w=list(map(int,'2222112211222122211122221112212221122121'))
    supp=[0,10,20,30]
    signature_check(w,supp,sgn)
    r=refine(w,supp,sgn)
    need(r['cores']==[911499921524701] and r['c']==50480223258439,'raw large-carry witness')
    need(F(r['cores'][0],r['c'])==F(117133,6487),'large-carry ratio')
    fate=excursion(r['cores'][0],r['c'],tuple(r['source_rank']),100)
    need(fate['kind']=='subunit' and fate['time']==19,'nineteen-row repair')
    need(fate['word']==[1,2,1,3,2,1,2,2,2,1,1,1,1,1,3,2,1,4,7],
         'actual repaired word')
    out['large_carry']=dict(source=r,fate=fate)
    print('closed source carry >18c; nineteen-row subunit repair',flush=True)

    x=1789722051;xs=[];es=[]
    while x!=1:
        need(len(xs)<200,'finite ordinary path')
        xs.append(x);x,e=row(x,1);es.append(e)
    xs.append(1)
    need(len(es)==94,'ordinary path length')
    inds=[59,43,41,20];signs=[1,-1,1,-1]
    need(sum(s*xs[i] for i,s in zip(inds,signs))==0,'raw ordinary relation')
    need(all(es[i]==1 for i in inds),'first raw letter')
    need(sum(s*xs[i+1] for i,s in zip(inds,signs))==0,'common first row')
    W=defaultdict(int);N=defaultdict(int)
    for i,s in zip(inds,signs):
        W[es[i+1]]+=s*xs[i+2];N[es[i+1]]+=s
    need(dict(W)=={2:4860,1:-9720} and not any(N.values()),'ordinary carry charges')
    h=W[1]//2
    need(h==-4860 and strip(h)==(5,2,5),'raw stripped carry five')
    need(row(5,1)==(1,4),'literal base exit')
    out['ordinary_open']=dict(start=1789722051,indices=inds,signs=signs,
                              W=dict(W),h=h,core=5,endpoint=1)
    print('ordinary open-orbit first carry is 5, then base 1',flush=True)

    r=refine([1,1,1,2,1,1,4],[0,5,2,4],[1,1,-1,-1],sign=-1)
    need(r['cores']==[1,17,17],'signed-cycle carry control')
    need(row(1,-1)==(1,1),'signed base')
    out['signed']=r
    for mult,c,start in [(3,-1,5),(3,-1,17),(5,1,13),(5,1,17)]:
        x=start;seen=[]
        while x not in seen:
            need(len(seen)<100,'control closes')
            seen.append(x);x,e=row(x,c,mult)
        need(x==start,'primitive positive control seam')
    print('signed and multiplier-five cycles retained',flush=True)
    return out
