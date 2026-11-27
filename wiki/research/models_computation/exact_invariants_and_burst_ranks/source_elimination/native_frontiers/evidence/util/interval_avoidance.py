"""Independent bigint affine residue cover for all smaller originals.

Adaptive binary classes certify first descent and exclusion of target hits.
This does not read output from the scalar C++ sieve.
"""
import json
import time
from pathlib import Path

OUT=Path(__file__).resolve().parents[1]/"output"
OUT.mkdir(exist_ok=True)
from frontier_probe import layer_at, prune, need


def cover(bound,targets):
    targets=sorted(targets)
    target_set=set(targets)
    need(bound>2 and min(targets)>=bound,'scope of first-descent induction')
    stack=[(0,1,1,0,0)] # residue, modulus, affine A, affine B, clocks
    covered=2 # starts 1,2, checked two-cycle
    need(not ({1,2}&target_set),'base two-cycle avoids targets')
    nodes=leaves=singletons=tail_steps=max_depth=0
    maximum=2
    while stack:
        c,d,a,b,r=stack.pop()
        lo=c+max(0,(3-c+d-1)//d)*d
        if lo>=bound:continue
        hi=lo+(bound-1-lo)//d*d
        nodes+=1;max_depth=max(max_depth,r)
        need((a*lo+b)%d==0,'affine numerator integral on whole class')
        vmin=(a*lo+b)//d;vmax=(a*hi+b)//d
        maximum=max(maximum,vmax)
        for target in targets:
            if vmin<=target<=vmax:
                candidate_num=d*target-b
                if candidate_num%a==0:
                    candidate=candidate_num//a
                    if lo<=candidate<=hi and (candidate-c)%d==0:
                        return {'outcome':'hit','start':candidate,'target':target,'clock':r}
        if r and a<d and vmin<lo:
            covered+=(hi-lo)//d+1;leaves+=1
            continue
        if lo==hi:
            q=lo;x=vmin;t=0
            while x>=q:
                need(x not in target_set,'singleton hits target')
                t+=1;need(t<1000000,'singleton clock not exhausted')
                x=(3*x+1)//2 if x%2 else x//2
                maximum=max(maximum,x)
                need(x!=q,'singleton cycle not certified')
            covered+=1;singletons+=1;tail_steps+=t
            continue
        for bit in (0,1):
            cc=c+bit*d
            value=(a*cc+b)//d
            need((a*cc+b)%d==0,'exact binary branch')
            if value%2:
                stack.append((cc,2*d,3*a,3*b+d,r+1))
            else:
                stack.append((cc,2*d,a,b,r+1))
    need(covered==bound-1,'complete disjoint coverage')
    return {'outcome':'all_avoid','exclusive_bound':bound,'covered':covered,
            'affine_nodes':nodes,'multistart_leaves':leaves,'singletons':singletons,
            'singleton_tail_steps':tail_steps,'max_affine_depth':max_depth,
            'maximum_state':maximum}


if __name__=='__main__':
    started=time.monotonic()
    targets=prune(layer_at(59273317,8),1,3)
    out=cover(59273317,targets)
    out['seconds']=time.monotonic()-started
    (OUT/(Path(__file__).stem+'.json')).write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps(out),flush=True)
