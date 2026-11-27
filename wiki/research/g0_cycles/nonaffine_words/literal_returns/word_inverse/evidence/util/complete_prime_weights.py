"""Complete reduced prime-cancelling family for the retained K=15 return test.

Each nonconstant target of denominator dividing 13 has odd period >=5;
therefore h<=v_3(X_i-X_j)+10 suffices. Enumerate every residue lift c,
not just the smallest positive representative modulo 186793.
"""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations
from pathlib import Path
import json
from first_tests import literal, require, json_ready, bits, rank
from weighted_returns import vp, inverse_check, bounded_return

p,b,K=186793,2428309,15
w=(1,)*12+(2,3,7)
X=literal(w)
N=[int(b*x) for x in X]
M=max(N)

def compositions(total,parts):
    if parts==1:
        yield (total,)
    else:
        for a in range(1,total-parts+2):
            for v in compositions(total-a,parts-1):
                yield (a,)+v

# Complete small-period check for exact denominator one and thirteen.
# Native denominator-13 phases >=1 give A<=4K; congruence mod13 or ordinary
# A<2K restricts the possibilities. Constant cycles are deliberately excluded.
small=[]
for k in range(1,5):
    for a in range(k,4*k+1):
        D=2**a-3**k
        if D<=0:
            continue
        if not (D%13==0 or a<2*k):
            continue
        for e in compositions(a,k):
            Y=literal(e)
            if 13%Y[0].denominator==0 and len(set(Y))>1:
                small.append((e,Y))
require(not small,'no nonconstant denominator-dividing-13 cycle below period five')

def fast_return(num,r):
    """The exact state is num/(13*3^r), with only powers of three reduced."""
    seen={}
    vals=[]
    exps=[]
    while (num,r) not in seen:
        if num<=0 or num*p>M*3**r:
            return 'leaves_source_maximum',None
        if len(vals)==K:
            return 'exceeds_K_visited_states',None
        seen[(num,r)]=len(vals)
        vals.append((num,r))
        if r:
            num+=13*3**(r-1)
            r-=1
        else:
            num=3*num+13
        e=(num&-num).bit_length()-1
        require(e>=1,'literal positive exponent')
        num>>=e
        exps.append(e)
    t=seen[(num,r)]
    target=vals[t:]
    require(all(rr==0 for nn,rr in target),'whole periodic conductor cleared')
    if len(target)<=1 or any(nn==13 for nn,rr in target):
        return 'trivial_return',None
    require(len(target)>=5,'certified target period floor')
    require((len(target),max(nn*p for nn,rr in target))<(K,M),'strict original rank')
    cyc=tuple(nn for nn,rr in target)
    key=min(cyc[i:]+cyc[:i] for i in range(len(cyc)))
    return 'accepted',(key,t,tuple(exps[:t]),tuple(exps[t:]))

counts=Counter()
level_counts=Counter()
outputs={}
pair_bounds=[]
for i,j in combinations(range(K),2):
    delta=N[i]-N[j]
    v=vp(delta,3)
    H=v+10
    pair_bounds.append((i,j,v,H))
    require(delta%p,'all phase pairs invertible at the retained prime')
    for h in range(1,H+1):
        q=3**h
        residue=(-q*N[j]*pow(delta,-1,p))%p
        for c in range(residue,q,p):
            if c<=0 or c%3==0:
                continue
            u=(c*N[i]+(q-c)*N[j])
            require(u%p==0,'entire source p factor cancelled')
            u//=p
            r=h
            while r and u%3==0:
                u//=3
                r-=1
            require(r==max(0,h-v),'exact denominator depth')
            reason,result=fast_return(u,r)
            counts[reason]+=1
            level_counts[h]+=1
            if result:
                key,t,pre,tail=result
                if key not in outputs:
                    seed=(c*X[i]+(q-c)*X[j])/q
                    why,slow=bounded_return(seed,w,X)
                    require(why=='accepted','independent Fraction traversal of retained witness')
                    inverse_check(seed,X,w,i,j,c,q,slow)
                    require(tuple(slow['transient_word'])==pre and tuple(slow['target_word'])==tail,'identical actual clocks')
                    outputs[key]=dict(pair=(i,j),h=h,weight=c,least_residue=residue,residue_lift=(c-residue)//p,
                                      seed=seed,transient=t,transient_word=pre,target_word=tail,
                                      target=slow['target'],canonical_numerators=key)
    print('pair',i,j,'v',v,'total checked',sum(counts.values()),'targets',len(outputs),flush=True)

out=dict(source_word=w,prime=p,denominator=b,K=K,minimum_nonconstant_target_period=5,
         pair_bounds=pair_bounds,counts=dict(counts),level_counts=dict(level_counts),outputs=list(outputs.values()))
(Path(__file__).resolve().parents[1]/'output'/'complete_prime_weights.json').write_text(json.dumps(json_ready(out),indent=2)+'\n')
print('FINAL',dict(counts),'targets',[(len(k),max(k)) for k in outputs],flush=True)
