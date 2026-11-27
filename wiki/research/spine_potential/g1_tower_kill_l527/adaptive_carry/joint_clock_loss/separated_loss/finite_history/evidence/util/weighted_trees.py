"""Exact full-history positive-tree controls; no infinite-orbit inference.

At epsilon=1/100 minimize product_v H_v*Q_v**100, where
Q_v=out(a_v)out(b_v)/out(gcd(a_v,b_v))**2 is an INTEGER.
This is exactly S_T+100*(J_T+L). All minimization is integer based.
"""
import json
import math
import sys
import random
from functools import lru_cache
from pathlib import Path

from paths import HERE, ASSETS
from checks import require as need
from chain import chain, realizer, word_from_blocks, lg, v2, v3





def out(n):
    """Remove the 3-part by binary powering, not thousands of divisions."""
    n=abs(n)
    need(n>0,'nonzero outside part')
    n >>= (n & -n).bit_length()-1
    powers=[]
    p=3
    while n%p==0:
        powers.append(p)
        p*=p
    for p in reversed(powers):
        if n%p==0:
            n//=p
    return n


def bounds(H,V):
    """Rigorous 64-leading-bit integer enclosure of H*V**100."""
    sh,sv=max(0,H.bit_length()-64),max(0,V.bit_length()-64)
    h,v=H >> sh,V >> sv
    return h*v**100,(h+bool(sh))*(v+bool(sv))**100,sh+100*sv


def scaled_cmp(a,sa,b,sb):
    la,lb=a.bit_length()+sa,b.bit_length()+sb
    if la != lb:
        return (la > lb)-(la < lb)
    if sa >= sb:
        a <<= sa-sb
    else:
        b <<= sb-sa
    return (a > b)-(a < b)


def cheaper(new,old):
    if new==old:
        return False
    if new[0]<=old[0] and new[1]<=old[1]:
        return True
    if new[0]>=old[0] and new[1]>=old[1]:
        return False
    nlo,nhi,ns=bounds(*new)
    olo,ohi,os=bounds(*old)
    if scaled_cmp(nhi,ns,olo,os) < 0:
        return True
    if scaled_cmp(nlo,ns,ohi,os) > 0:
        return False
    gh=math.gcd(new[0],old[0])
    gv=math.gcd(new[1],old[1])
    new=(new[0]//gh,new[1]//gv)
    old=(old[0]//gh,old[1]//gv)
    return new[0]*new[1]**100 < old[0]*old[1]**100


def comparison_controls():
    rng=random.Random(3792)
    for a in (0,1,17,128):
        for b in (0,1,2,3,31,100,1024):
            for c in (1,5,35,637):
                need(out((3**b*c) << a)==c,'fast outside part')
    for j in range(120):
        n=(rng.getrandbits(30+7*j)+1,rng.getrandbits(40+13*j)+1)
        o=(rng.getrandbits(40+6*j)+1,rng.getrandbits(39+13*j)+1)
        need(cheaper(n,o)==(n[0]*n[1]**100 < o[0]*o[1]**100),'rigorous comparison')
        need(not cheaper(n,n),'equal score')
        near=(n[0]+1,n[1])
        need(cheaper(n,near) and not cheaper(near,n),'near tie fallback')


def normalized(xs, h=2):
    """Full paid positive adjacent normalization; keep every original term."""
    stack = []
    for x in xs:
        stack.append(x)
        while len(stack) > 1 and v3(stack[-2])-v3(stack[-1]) < h:
            stack[-2:] = [stack[-2]+stack[-1]]
    g = math.gcd(*stack)
    ys = [x//g for x in stack]
    if len(ys) > 1:
        need(v2(ys[0]) == v2(ys[1]) == 0, 'initial binary phases')
        need(all(v3(x)-v3(y) >= h for x,y in zip(ys,ys[1:])), 'ternary gaps')
        bs = [v2(x) for x in ys[1:]] + [v2(sum(ys))]
        need(all(b-a >= h for a,b in zip(bs,bs[1:])), 'binary gaps')
    return ys, g


def optimize(xs, mode='interval'):
    xs, g0 = normalized(xs)
    n = len(xs)
    need(n >= 2, 'at least two leaves')
    X, Lprod = sum(xs), math.prod(out(x) for x in xs)
    N, logH = v2(X), lg(X)
    allkey = (1 << n)-1 if mode == 'all' else (0,n)
    choices = {}
    evaluations = 0

    @lru_cache(None)
    def total(key):
        if mode == 'all':
            return sum(xs[i] for i in range(n) if key >> i & 1)
        i,j = key
        return sum(xs[i:j])

    @lru_cache(None)
    def outside(key):
        return out(total(key))

    def leaf(key):
        return key & (key-1) == 0 if mode == 'all' else key[1]-key[0] == 1

    def children(key):
        if mode == 'all':
            bit = key & -key
            a = (key-1) & key
            while a:
                b = key ^ a
                if b and a & bit:
                    yield a,b
                a = (a-1) & key
        else:
            i,j = key
            for k in range(i+1,j):
                yield (i,k),(k,j)

    @lru_cache(None)
    def solve(key):
        nonlocal evaluations
        if leaf(key):
            return 1,1
        s = total(key)
        best = None
        for a,b in children(key):
            g = math.gcd(total(a),total(b))
            og = out(g)
            Q = (outside(a)//og)*(outside(b)//og)
            Ha,Va=solve(a)
            Hb,Vb=solve(b)
            cost = (Ha*Hb*(s//g),Va*Vb*Q)
            evaluations += 1
            if best is None or cheaper(cost,best):
                best = cost
                choices[key] = (a,b)
        return best

    score = solve(allkey)

    def replay(key):
        if leaf(key):
            return 1,1,1,[],key
        a,b = choices[key]
        Ha,Va,Ga,la,ta = replay(a)
        Hb,Vb,Gb,lb,tb = replay(b)
        g = math.gcd(total(a),total(b))
        og = out(g)
        Q = (outside(a)//og)*(outside(b)//og)
        H = total(key)//g
        nodes = la+lb+[dict(key=str(key),logH=lg(H),mismatch=lg(Q),gcd_credit=lg(og))]
        return Ha*Hb*H,Va*Vb*Q,Ga*Gb*og,nodes,[ta,tb]

    Hprod,Vprod,Gprod,nodes,tree = replay(allkey)
    need(score == (Hprod,Vprod), 'exact chosen objective factors')
    need(Hprod*Lprod == X*Vprod*Gprod, 'T2 and T4 exactly, every gcd retained')
    S, J, G = lg(Hprod), lg(Vprod)-lg(Lprod), lg(Gprod)
    return dict(mode=mode,n=n,N=N,global_gcd_bits=lg(g0),source_bits=lg(out(xs[0])),
                Phi=N-lg(Lprod),logH=logH,S=S,J=J,G=G,V=lg(Vprod),L=lg(Lprod),
                weighted=.01*S+J,weighted_over_N=(.01*S+J)/N,
                candidates=evaluations,tree=tree,nodes=nodes)


def actual_row(kind,k,source=None):
    ds = list(range(5,6+k)) if kind == 'regular' else [7+6*i for i in range(k+1)]
    sts = [[0]]*k if kind == 'regular' else [[0]+[1,1,0]*((ds[i+1]-1)//3) for i in range(k)]
    if source is None:
        x = realizer(word_from_blocks(ds,sts+[[0]]))
        source = (x+1) >> ds[0]
    return chain(ds,sts,source)


def main():
    comparison_controls()
    rows=[]
    for kind in ('regular','burst'):
        # The first four rows of each family share ONE finite original source.
        # Its height is paid and no infinite extension is asserted.
        full = actual_row(kind,32)
        for k in (4,8,16,32):
            ch = actual_row(kind,k,full['banks'][0])
            for mode in (('interval','all') if k <= 8 else ('interval',)):
                r=optimize(ch['terms'],mode)
                r.update(kind=kind,k=k,original_source_log=lg(ch['banks'][0]))
                rows.append(r)
                print(json.dumps({a:b for a,b in r.items() if a not in ('nodes','tree')}),flush=True)
    # Repeat one actual generalized cycle without changing source one.
    cycle = json.loads((ASSETS/'beam_64.json').read_text())['cycle']
    for repeats in (1,2):
        seq=cycle*repeats
        D=sum(e['D'] for e in seq)
        N=0
        xs=[3**D]
        for e in seq:
            D-=e['D']
            xs.append((3**D*int(e['C'])) << N)
            N+=e['K']
        need(sum(xs)==1 << N,'closed cycle exact endpoint')
        r=optimize(xs)
        r.update(kind='beam_cycle',repeats=repeats)
        rows.append(r)
        print(json.dumps({a:b for a,b in r.items() if a not in ('nodes','tree')}),flush=True)
    (HERE/'weighted_trees.json').write_text(json.dumps(rows,indent=2)+'\n')


if __name__=='__main__':
    main()
