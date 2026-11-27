"""First test: impose the source's mod-5 image before logarithmic matching.

Search is finite. Float arithmetic proposes permutations and laps; all claims
are checked by exact matrix rows, conductor admission and literal cycles.
"""
from pathlib import Path
from fractions import Fraction as Q
from itertools import product
from math import exp, floor, gcd, log, log1p
import json
import sys

OUT=Path(__file__).resolve().parents[1] / 'output'
sys.path.insert(0,str(Path(__file__).resolve().parent))
from checks import Cone, orbit, prefixes, primitive, require


def proposals(cone,w,f):
    K,A,H=len(w),sum(w),prefixes(f)
    logrho=A*log(2)-K*log(3)
    phases=[(H(i)*log(2)-i*log(3))/logrho for i in range(K)]
    kind=[((H(i)+i)//2)%2 for i in range(K)]
    require(all((H(i)+i)%2==0 for i in range(K)), 'odd target letters')
    require(kind.count(0)==K//2, 'balanced residue label counts')
    seen=set()
    for eps in (None,0,1/32,1/8,1/2,2,8):
        if eps is None:
            anchors=[j/K for j in range(K)]
        else:
            anchors=[(cone.S(j)*log(2)-j*log(3)+
                      log1p(eps*exp(j*A*log(2)/K-cone.S(j)*log(2))))/logrho
                     for j in range(K)]
        source=[sorted((j for j in range(K) if j%2==b),key=lambda j:anchors[j]%1)
                for b in (0,1)]
        for offset in (0,1):
            target=[sorted((i for i in range(K) if kind[i]==(b^offset)),
                           key=lambda i:phases[i]%1) for b in (0,1)]
            for rots in product(range(K//2),repeat=2):
                perm=[None]*K
                for b,rot in enumerate(rots):
                    order=target[b][rot:]+target[b][:rot]
                    for j,i in zip(source[b],order):
                        perm[j]=i
                diffs=[phases[i]-anchors[j] for j,i in enumerate(perm)]
                cuts=sorted({0.,1.}|{(x+.5)%1 for x in diffs})
                for left,right in zip(cuts,cuts[1:]):
                    center=(left+right)/2
                    laps=[floor(x-center+.5) for x in diffs]
                    cs=tuple(j-i+K*n for j,(i,n) in enumerate(zip(perm,laps)))
                    shift=-(min(cs)//K)*K
                    cs=tuple(c+shift for c in cs)
                    if cs in seen:
                        continue
                    seen.add(cs)
                    residues={pow(3,c,5)*pow(2,H(j-c)-j,5)%5 for j,c in enumerate(cs)}
                    require(len(residues)==1, 'rank-one mod-5 image')
                    yield cs


def main():
    w=(5,5,5)+(1,)*17
    f=(3,1,1,3,1,1,3,1,1,1)*2
    cone=Cone(w)
    v=0; q=cone.scale
    while q%5==0:
        q//=5; v+=1
    require(gcd(cone.scale,cone.D)==5 and v==1,'single shared inverse denominator digit')
    H=prefixes(f)
    counts=dict(proposals=0,positive=0,unit=0)
    witnesses=[]
    for cs in proposals(cone,w,f):
        counts['proposals']+=1
        hs=[H(j-c) for j,c in enumerate(cs)]
        off=max(0,-min(hs))
        rhs=[3**c*2**(h+off) for c,h in zip(cs,hs)]
        ns=[sum(x*y for x,y in zip(row,rhs)) for row in cone.integer_inverse]
        den=cone.scale*2**off
        require(all(gcd(den//gcd(x,den),cone.D)==1 for x in ns),'full D-unit cancellation from mod-5 image')
        counts['unit']+=1
        if min(ns)<0 or not any(ns):
            continue
        counts['positive']+=1
        beta,lam,X,Y=cone.admit(f,cs)
        require(max(Y)<max(X),'actual whole maximum decrease')
        if len(witnesses)<3:
            witnesses.append(dict(carries=cs,beta=[str(b) for b in beta],multiplier=lam,
                                  source_max=str(max(X)),target_max=str(max(Y)),
                                  source_denominator=X[0].denominator,
                                  target_denominator=Y[0].denominator,
                                  target_period=len(primitive(f))))
    result=dict(word=w,target=f,inverse_scale=cone.scale,counts=counts,witnesses=witnesses)
    (OUT/'residue_carries.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(dict(counts=counts,witnesses=len(witnesses))),flush=True)
    if witnesses:
        print('first',json.dumps({k:v for k,v in witnesses[0].items() if k!='beta'}),flush=True)


if __name__=='__main__':
    main()
