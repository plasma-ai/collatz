"""First tests of discarded-region fragments and actual concentrated pd drops."""
from fractions import Fraction as F

from . import capacity as m
check=m.check

def best_prefix(q,s,kind):
    best=F(0);at=0;retained=[]
    # All intervals are compatible, so include all of a phase before testing.
    for a in sorted(set(a for a,l,K in q)):
        chosen=[t for t in q if t[0]<=a]
        v=m.score(chosen,s,kind)
        if v>best:best=v;at=a;retained=chosen
    return dict(value=str(best),endpoint=at,profitable_intervals=sum(K-l>s for a,l,K in retained),
                top_lengths=sorted((K-l for a,l,K in retained),reverse=True)[:12])

def fragment_transport(rows,s,fill,terminal=False):
    Bfinal=3**rows[-1]["d"]*rows[-1]["m"]
    q=[(0,l,K) for l,K in m.runs(Bfinal-1)] if terminal else []
    result=[]
    for i,r in reversed(list(enumerate(rows))):
        B,o,k,toll,d=[r[z] for z in ('B','o','k','toll','d')]
        new=[];bottom=k-toll.bit_length()
        if bottom>0:new.append((o,toll.bit_length(),k))
        cache={}
        for a,l,K in q:
            a+=d+o
            if a not in cache:cache[a]=3**a*B-1
            mask=(cache[a]>>(k+l))&((1<<(K-l))-1)
            new.extend((a,k+l+u,k+l+V) for u,V in m.runs(mask))
        m.valid(B,new)
        if fill and new:
            # Complete within nonoverlapping phase regions. The split between
            # groups is the previous group's last endpoint. This retains every
            # transported bit, allows same-phase merging, and introduces no phase.
            phases=sorted(set(a for a,l,K in new));cuts=[1]
            for a in phases[:-1]:cuts.append(max(K for b,l,K in new if b==a))
            aa=phases[-1]
            if aa not in cache:cache[aa]=3**aa*B-1
            cuts.append(cache[aa].bit_length())
            filled=[]
            for a,L,U in zip(phases,cuts,cuts[1:]):
                if a not in cache:cache[a]=3**a*B-1
                mask=(cache[a]>>L)&((1<<(U-L))-1)
                filled.extend((a,L+l,L+K) for l,K in m.runs(mask))
            m.valid(B,filled)
            for kind in ('geometric','harmonic'):
                check(m.reward(filled,s,kind)>=m.reward(new,s,kind), 'filling cannot lose ranked reward')
            new=filled
        q=new
        result.append(dict(i=i,intervals=len(q),
                           geometric=best_prefix(q,s,'geometric'),
                           harmonic=best_prefix(q,s,'harmonic')))
    return result

def concentrated():
    result=[]
    for D,n,runs in [(256,16,6),(1024,24,6),(4096,32,6),(16384,40,6)]:
        word=[1]*D+[0]
        anchors=[0]
        for i in range(runs):
            anchors.append(len(word));word.extend([1]*n+[0])
        # Same exact cylinder construction as the retained deep fixture.
        carry=odds=0
        for t,b in enumerate(word):
            if b:carry=3*carry+(1<<t);odds+=1
        mod=1<<len(word)
        x=(-carry*pow(3**odds,-1,mod))%mod
        check(x>0 and m.base.v2(x+1)==D,'exact positive concentrated anchor')
        xs=[x]
        while xs[-1]!=1 and len(xs)<300000:
            y=xs[-1];xs.append((3*y+1)//2 if y&1 else y//2)
        check(xs[-1]==1,'complete finite concentrated orbit')
        xs.extend([2,1,2,1])
        check([v&1 for v in xs[:len(word)]]==word,'entire prescribed prefix')
        pds=set(m.tolls.pd_anchors(xs))
        selected=[c for c in anchors if c in pds]
        check(0 in pds and anchors[1] in pds,'first two anchors globally pd')
        check(all(c in pds for c in anchors[:-1]),'early flat-depth anchors globally pd')
        # Certify no missed pd anchor between the first two.
        check(not any(0<c<anchors[1] for c in pds),'next pd anchor is the small-depth anchor')
        pd_depths=[];best=-10**30
        for t in range(len(xs)-1,-1,-1):
            depth=m.base.v2(xs[t]+1);v=3*depth-2*t
            if v>=best and t<=anchors[-2]+n:pd_depths.append(depth)
            best=max(best,v)
        result.append(dict(D=D,next_depth=n,bank_bits=((x+1)>>D).bit_length(),
                           initial_y_bits=(x+1).bit_length(),depth_ratio=str(F(n,D)),
                           prescribed_pd=len(selected),total_prescribed=len(anchors),
                           min_pd_depth_through_window=min(pd_depths),orbit_length=len(xs)-4))
    return result

def maximality_cases():
    count=0;survivors=0;vanished=0
    for N in range(1,1025,2):
        for b in range(1,min(2*N,80)):
            z=2*N-1
            if b>z:continue
            y=z-b;h=b.bit_length()
            for L,U in m.runs(z):
                left=max(L,h)
                if left>=U:vanished+=1;continue
                if not (y>>left)&1:left+=1
                if left<U:
                    check((left,U) in m.runs(y),'surviving high suffix is already maximal')
                    survivors+=1
                count+=1
    return dict(tested=count,survivors=survivors,fully_below_cut=vanished)
