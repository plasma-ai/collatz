"""First test of nonconstant integral boundary offsets.

At a same-class segment P -> Q, y=(p*x+b*t)/q changes t by
2^s*t' = 3^l*t + q*rho(Q)-p*rho(P).
Closed integer offset paths with gcd(q,D)=1 transfer ordinary admission.
The actual target map constructs the deterministic path from each bounded
source-derived seed; no target is assumed periodic or integral beforehand.
"""

from checks import require
from fractions import Fraction as F
from math import gcd
from pathlib import Path
import json
import random

from common import rho, rand_word, prim_period
from segment_checks import states, support

ROOT = Path(__file__).resolve().parents[1] / "output"
ROOT.mkdir(parents=True, exist_ok=True)
RATIOS=(F(1),F(3,4),F(4,3),F(9,16),F(16,9),F(121,81),F(175,81))


def ceil(x):
    return -((-x.numerator)//x.denominator)


def test(name,word,m=3,b=None,local_limit=4):
    word=list(word)
    D=2**sum(word)-m**len(word)
    if b is None:
        b=abs(D)//gcd(abs(D),rho(word,m))
        if D<0:
            b=-b
    xs=states(word,m,b)
    require((all(x.denominator==1 and x>0 for x in xs)), 'offsets: all((x.denominator == 1 and x > 0 for x in xs))')
    k=min(range(len(word)),key=lambda i:xs[i])
    word=word[k:]+word[:k]
    xs=xs[k:]+xs[:k]
    x0=int(xs[0]); M=max(xs)
    source_rank=(prim_period(word),M)
    S=[0]
    for e in word:S.append(S[-1]+e)
    rots={tuple(word[i:]+word[:i]) for i in range(len(word))}
    # With b<0 solve the same positivity and start-maximum interval exactly.
    records={}; starts=0; truncations=[]
    for ratio in RATIOS:
        p,q=ratio.numerator,ratio.denominator
        if gcd(q,abs(D))!=1 or gcd(b,q)!=1:
            continue
        a=F(-p*x0,b); z=F(q*M-p*x0,b)
        lo,hi=sorted((a,z))
        L=lo.numerator//lo.denominator+1
        H=ceil(hi)-1
        # Iterate only the admissible residue class. Its size is governed by
        # the source state interval, not by the denominator-scaled length of
        # [L,H], so no interval truncation is needed on these fixed inputs.
        residue=(-p*x0*pow(b,-1,q))%q if q>1 else 0
        t=L+(residue-L)%q
        for t0 in range(t,H+1,q):
            y=(p*x0+b*t0)//q
            if y<=0 or y%2==0:
                continue
            starts+=1
            cur=y; ys=[]; v=[]
            for i in range(len(word)):
                if cur<=0 or cur in ys:
                    break
                ys.append(cur)
                n=m*cur+b
                if n<=0:
                    break
                val=(n&-n).bit_length()-1
                if val<1:
                    break
                v.append(val); cur=n>>val
                if cur==y:
                    break
            if cur!=y or len(v)!=len(ys) or not v:
                continue
            if len(word)%len(v) or sum(v)*(len(word)//len(v))!=sum(word):
                continue
            v=v*(len(word)//len(v))
            if tuple(v) in rots or len(ys)<=1 or (len(ys),max(ys))>=source_rank:
                continue
            V=[0]
            for a in v:V.append(V[-1]+a)
            cuts=[i for i in range(len(word)+1) if S[i]==V[i]]
            largest=max(v-u for u,v in zip(cuts,cuts[1:]))
            yy=ys*(len(word)//len(ys))
            offsets=[F(q*yy[j%len(word)]-p*xs[j%len(word)],b) for j in cuts]
            require((all(t.denominator==1 for t in offsets)), 'offsets: all((t.denominator == 1 for t in offsets))')
            for j,h,tj,th in zip(cuts,cuts[1:],offsets,offsets[1:]):
                pp=word[j:h]; qq=v[j:h]
                require((2**sum(pp)*th==m**len(pp)*tj+q*rho(qq,m)-p*rho(pp,m)), 'offsets: 2 ** sum(pp) * th == m ** len(pp) * tj + q * rho(qq, m) - p * rho(pp, m)')
            common,rem,ok=support(word,v)
            key=tuple(min(v[i:]+v[:i] for i in range(len(v))))
            rec=dict(v=v,ratio=str(ratio),t0=t0,cuts=cuts,
                     offsets=list(map(str,offsets)),largest_segment=largest,
                     local=largest<=local_limit,
                     source_rank=list(map(str,source_rank)),
                     target_rank=[len(ys),max(ys)],support=bool(ok),
                     common=str(common),remainder=str(rem))
            if key not in records or largest<records[key]['largest_segment']:
                records[key]=rec
    result=dict(name=name,word=word,m=m,b=b,D=D,source=xs,starts=starts,
                truncated_ratios=truncations,targets=list(records.values()))
    print(name,'K',len(word),'starts',starts,'descents',len(records),
          'local',sum(r['local'] for r in records.values()),flush=True)
    return result


def main():
    rng=random.Random(13)
    cases=[('minus5',[1,2],3,-1),
           ('minus17',[1,1,1,2,1,1,4],3,-1),
           ('five13',[1,1,5],5,1),('five17',[1,3,3],5,1),
           ('E25',sum(([1,1]+[2]*t for t in [2,3,3,4,4]),[]),3,None),
           ('mixed_single',sum(([1,1]+[2]*t for t in [2,3,3]),[])+[1,2,2],3,None)]
    for k in (12,17,24,29):
        a=(3**k).bit_length()
        cases.append((f'generic{k}',rand_word(k,a,rng),3,None))
    out=[]
    for name,e,m,b in cases:
        out.append(test(name,e,m,b))
    (ROOT/'offsets.json').write_text(json.dumps(out,indent=2,default=str)+'\n')


if __name__=='__main__':
    main()
