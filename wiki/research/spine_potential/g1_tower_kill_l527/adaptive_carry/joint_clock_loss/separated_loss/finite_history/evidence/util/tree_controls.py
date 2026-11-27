"""Exact primewise matching obstruction and preserved seed-seven control."""
import json
import math
import random
from paths import HERE, ASSETS

from weighted_trees import cheaper, comparison_controls, need, out




def valuation(n,p):
    v=0
    while n%p==0:
        n//=p
        v+=1
    return v


def prime_tree(xs,p):
    """All leaves are p-units. Every proper internal packet is a p-unit."""
    need(all(x>0 and x%p for x in xs),'positive p-unit leaves')
    if len(xs)==1:
        return xs[0]
    S=sum(xs)%p
    if S==0:
        take=[0]
    else:
        different=[i for i,x in enumerate(xs) if x%p!=S]
        take=[different[0]] if different else [0,1]
    a=[x for i,x in enumerate(xs) if i in take]
    b=[x for i,x in enumerate(xs) if i not in take]
    need(a and b and sum(a)%p and sum(b)%p,'two nonzero residue child sums')
    return prime_tree(a,p),prime_tree(b,p)


def audit_prime(t,p):
    if isinstance(t,int):
        return t,0
    a,va=audit_prime(t[0],p)
    b,vb=audit_prime(t[1],p)
    need(a%p and b%p,'every child subtotal a p-unit')
    return a+b,va+vb+abs(valuation(a,p)-valuation(b,p))


def metrics(t):
    if isinstance(t,int):
        return t,1,1,1
    a,Ha,Va,Ga=metrics(t[0])
    b,Hb,Vb,Gb=metrics(t[1])
    g=math.gcd(a,b)
    og=out(g)
    Q=(out(a)//og)*(out(b)//og)
    return a+b,Ha*Hb*((a+b)//g),Va*Vb*Q,Ga*Gb*og


def main():
    comparison_controls()
    xs=[243,9,4]
    trees=[((243,9),4),((243,4),9),((9,4),243)]
    vals=[metrics(t) for t in trees]
    need(vals==[(256,1792,7,1),(256,63232,247,1),(256,3328,13,1)],'all three full ledgers')
    need(all(cheaper(vals[0][1:3],v[1:3]) for v in vals[1:]),'exact weighted global minimum')
    need((7 << 2)==3**3+1 and (1 << 6)==3**2*7+1,'h=2 source-one generalized cycle')
    # The first edge is seed seven's actual initial reset; no root is excluded.
    need(metrics((27,1))==(28,28,1,1),'actual seed-seven reset retained')
    rng=random.Random(3842)
    checks=0
    records=[]
    for p in (5,7,13,19,101):
        for sample in ([1]*(p+1),xs):
            t=prime_tree(sample,p)
            total,V=audit_prime(t,p)
            need(total==sum(sample) and V==0,'primewise zero cost')
            checks+=1
        records.append(dict(p=p,tree=prime_tree(xs,p)))
        for _ in range(50):
            sample=[rng.randrange(1,1000) for j in range(rng.randrange(2,18))]
            sample=[x if x%p else x+1 for x in sample]
            total,V=audit_prime(prime_tree(sample,p),p)
            need(total==sum(sample) and V==0,'general positive p-unit construction')
            checks+=1
    result=dict(checks=checks,leaves=xs,all_binary_trees=trees,exact_metrics=vals,
                outside_conflict_primes=[7,13],primewise=records,
                minimum_J='log2(7)',minimum_S='8+log2(7)',
                minimum_weighted='0.08+1.01*log2(7)')
    (HERE/'tree_controls.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result),flush=True)


if __name__=='__main__':
    main()
