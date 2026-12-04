"""Exact tests of canonical coefficient-sensitive prime content and PS x+1 bounds."""
import json
import random
import sys
from pathlib import Path
from itertools import product
from collections import Counter
import gmpy2 as g

HERE=Path(__file__).resolve().parent
from inputs import OUTPUT, PS, records, has_records, src
from forms import canonical, val


def need(ok,msg):
    if not ok:
        raise ArithmeticError(msg)


def numerator(word):
    S=g.mpz(0); A=0
    for a in word:
        S=3*S+(g.mpz(1)<<A); A+=a
    return S,(g.mpz(1)<<A)-g.mpz(3)**len(word)


def shift_bounds(word,n0,D):
    mod3=3**10
    x=int(n0%mod3)*pow(int(D%mod3),-1,mod3)%mod3
    x0=x; max3=0
    for a in word:
        z=(x+1)%mod3
        need(z!=0,'v3(x+1)<10')
        max3=max(max3,val(z,3))
        x=(3*x+1)*pow(2**a,-1,mod3)%mod3
    need(x==x0,'closed ternary state replay')
    mod2=2**8
    x=int(n0%mod2)*pow(int(D%mod2),-1,mod2)%mod2
    x0=x; max2=0
    for a in reversed(word):
        z=(x+1)%mod2
        need(z!=0,'v2(x+1)<8')
        max2=max(max2,val(z,2))
        x=((2**a)*x-1)*pow(3,-1,mod2)%mod2
    need(x==x0,'closed binary state replay')
    run=best=0
    ones=onebest=0
    for a in word+word:
        run=max(0,run+a-3); best=max(best,run)
        ones=ones+1 if a==1 else 0; onebest=max(onebest,ones)
    need(best<=8,'every cyclic arc has exponent sum <=3*rows+8')
    need(onebest<=6,'cyclic one-runs at most six')
    return dict(v2=max2,v3=max3,max_exponent_excess=best,max_one_run=onebest)


report=dict(closing_sweep=Counter(),sources=[],forms=Counter(),examples=[])
climbs=[[3,1,1,1],[1,3,1,1],[1,1,3,1],[1,1,1,3]]
descents=[[2,4],[4,2]]
closings=[[r] for r in range(1,7)]+[[1,r-1] for r in range(2,8)]
for c1,c2,d1,d2,closing in product(climbs,climbs,descents,descents,closings):
    word=c1+c2+d1+d2+closing
    S,D=numerator(word)
    bb=shift_bounds(word,S,D)
    report['closing_sweep']['words']+=1
    for key,value in bb.items():
        report['closing_sweep'][key]=max(report['closing_sweep'][key],value)

rng=random.Random(128603)
for K,E,seed in [(15601,24727,1),(15601,24727,5),(190537,301994,1)]:
    s=src(K,E,seed,0)
    word=s['w']; D=s['D']; n0=s['n'][0]
    bb=shift_bounds(word,n0,D)
    labels=sorted(set([0,1,2,3,K-1,K-2]+rng.sample(range(K),74)))
    ns={}; hs={}; A=[0]; z=n0
    for t,a in enumerate(word):
        if t in labels:
            ns[t]=z
            h=z.bit_length()-D.bit_length()
            if z<(D<<h): h-=1
            hs[t]=h
        z=(3*z+D)>>a
        A.append(A[-1]+a)
    need(z==n0,'closed full word replay')
    data=dict(n=ns,h=hs)
    def cumulative(t):
        return A[t%K]+(t//K)*E
    local=Counter()
    for _ in range(240):
        pair=[rng.sample(labels,3),rng.sample(labels,3)]
        union=sorted(set(pair[0])|set(pair[1]))
        gaps=[(union[(j+1)%len(union)]-union[j])%K for j in range(len(union))]
        j=max(range(len(gaps)),key=lambda j:gaps[j])
        cut=union[(j+1)%len(union)]
        need(gaps[j]*6>=K,'six-label largest-gap supply')
        for presentation in pair:
            cs0={t:int(c) for t,c in canonical(data,presentation).items() if c}
            cs={t if t>=cut else t+K:c for t,c in cs0.items()}
            labs=sorted(cs); f,l=labs[0],labs[-1]
            b=max(1,(max(abs(c) for c in cs.values())-1).bit_length())
            R=sum((c*(g.mpz(1)<<(cumulative(l)-cumulative(t)))*g.mpz(3)**(t-f)
                   for t,c in cs.items()),g.mpz(0))
            z=sum((c*ns[t%K] for t,c in cs.items()),g.mpz(0))
            if not z:
                local['actual_zero']+=1; continue
            if not R:
                local['formal_constant']+=1; continue
            local['nonconstant_forms']+=1
            k2=val(R,2); k3=val(R,3)
            bad2=k2>6*b+8
            bad3=g.mpz(3)**k3>(g.mpz(1)<<(7*b+32))
            if bad2 or bad3:
                need(len(labs)==3,'exception requires a triangle')
                if bad2:
                    i,j=labs[-2:]
                    H=cs[i]*(g.mpz(1)<<(cumulative(j)-cumulative(i)))+cs[j]*g.mpz(3)**(j-i)
                    need(H==0,'binary exception is an exact terminal constant piece')
                    local['binary_constant_piece']+=1
                if bad3:
                    i,j=labs[:2]
                    H=cs[i]*(g.mpz(1)<<(cumulative(j)-cumulative(i)))+cs[j]*g.mpz(3)**(j-i)
                    need(H==0,'ternary exception is an exact initial constant piece')
                    local['ternary_constant_piece']+=1
                k=next(t for t in labs if t not in [i,j])
                need(abs(cs[k])==1 and z==cs[k]*(ns[k%K]+D),'exception collapses to signed x+1')
                need(val(z,2)<=7 and val(z,3)<=9,'exception has bounded actual valuations')
            else:
                local['ordinary_content_bound']+=1
    report['sources'].append(dict(K=K,seed=seed,shift_bounds=bb,counts=dict(local)))
    report['forms'].update(local)
    print(json.dumps(report['sources'][-1]),flush=True)
report['forms']=dict(report['forms']);report['closing_sweep']=dict(report['closing_sweep'])
(OUTPUT/'content.json').write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps(dict(total=report['forms'],closing_sweep=report['closing_sweep'])),flush=True)
