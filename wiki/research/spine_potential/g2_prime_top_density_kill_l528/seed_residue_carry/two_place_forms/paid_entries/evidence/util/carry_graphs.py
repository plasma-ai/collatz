"""Exact author probes; no inference from finite absence to GE exclusion."""
from fractions import Fraction as F
from math import gcd
import json

CASES = [(12, 2920730981538732438103),
         (24, 20127668544328291988181674056598127396565591),
         (36, 174224152747756474283323988432649966342519024263431618650347791831)]
BLOCK = {0: "1110110", 1: "1101110"}
R = {0: 18, 1: 87}
failures = []
def need(ok, label):
    if not ok:
        failures.append(label)
def T(x, a=3, b=1):
    return (a*x+b)//2 if x % 2 else x//2
def odd_replay(y, exps, endpoint):
    for a in exps:
        z = 3*y+1
        need(z % (1 << a) == 0 and (z >> a) % 2 == 1, "actual valuation")
        y = z >> a
    need(y == endpoint, "inverse endpoint")
def scan(x, target, depth):
    """All inverse odd words with <=depth odds and Q>target; finite exact pruning."""
    hits = []
    nodes = 0
    def visit(y, k, length, rev):
        nonlocal nodes
        nodes += 1
        q = F(3**k, 2**length)
        if q > target:
            hits.append((y, q, tuple(reversed(rev))))
        if k == depth or y % 3 == 0:
            return
        # All remaining exponents are at least one.
        a = 1
        while F(3**depth, 2**(length+a+depth-k-1)) > target:
            num = (y << a)-1
            if num % 3 == 0:
                z = num//3
                if z > 0 and z % 2:
                    visit(z, k+1, length+a, rev+(a,))
            a += 1
    visit(x, 0, 0, ())
    for y,q,exps in hits:
        odd_replay(y,exps,x)
        need(q == F(3**len(exps), 2**sum(exps)), "price")
    return sorted(hits, key=lambda z:(-z[1], z[0])), nodes

def inverse_tests():
    out=[]
    for K,m0 in CASES:
        n=36*m0+31
        hist=[n]
        while hist[-1] != 1 and len(hist)<10000:
            hist.append(T(hist[-1]))
        need(hist[-1]==1,"complete history")
        a0=32*m0+27
        need(a0%3==2,"inherited origin extra branch")
        b0=(2*a0-1)//3
        odd_replay(b0,(1,1,2),n)
        origins=[]
        for j in (0,1,2):
            x=hist[7*j]
            target=F(9,8)*F(243,128)**j
            hits,nodes=scan(x,target,14)
            sampled=[]
            for y,q,exps in hits[:8]:
                z=y; past=[z]
                for _ in range(sum(exps)):
                    z=T(z);past.append(z)
                sampled.append(dict(source=y,Q=str(q),over_baseline=str(q/target),
                                    exps=exps,passes_origin=n in past,
                                    passes_inherited=a0 in past))
            off=[v for v in hits if n not in path(v[0],sum(v[2]))]
            origins.append(dict(j=j,nodes=nodes,hits=len(hits),sample=sampled,
                                off_origin_count=len(off),
                                off_origin_best=None if not off else
                                dict(source=off[0][0],Q=str(off[0][1]),exps=off[0][2])))
        out.append(dict(K=K,n=n,a0=a0,b0=b0,first_one=len(hist)-1,anchors=origins))
    # Small fully exposed later branch, selected by a finite discovery scan.
    small=[]
    for m in range(0,2048):
        if m%128 not in R.values(): continue
        n=36*m+31
        hist=path(n,7)
        x=hist[-1]
        hits,_=scan(x,F(9,8)*F(243,128),10)
        for y,q,exps in hits:
            past=path(y,sum(exps))
            if n not in past:
                small.append(dict(m=m,n=n,x=x,y=y,Q=str(q),
                                  Q_over_original=str(q/F(243,128)),
                                  exps=exps,original=hist,competitor=past))
                break
        if len(small)==3:break
    return dict(retained=out,small_offpath=small)

def path(n,length):
    vals=[n]
    for _ in range(length):vals.append(T(vals[-1]))
    return vals

def prefix(e,r):
    exps=([1,1,2,1,2] if e==0 else [1,2,1,1,2])
    total=0;c=0
    for a in exps[:r]:
        c=3*c+2**total;total+=a
    return total,c

def reduce_scale(h,r):
    # Shift the second head sequence q blocks forward.
    q=h//7
    ratio=F(2)**(h-7*q)/F(3)**(r-5*q)
    return q,ratio.numerator,ratio.denominator

def graph(a,b):
    lo=-(-(106*a-107*b)//115)
    hi=(107*a-106*b)//115
    # Use the four residue progressions; never scan the empty 127/128.
    verts=[]
    for e in (0,1):
        for ep in (0,1):
            residue=(b*R[ep]-a*R[e])%128
            first=lo+(residue-lo)%128
            verts += [(f,e,ep) for f in range(first,hi+1,128)]
    vs=set(verts)
    succ={}
    for f,e,ep in verts:
        num=243*f+b*(106+ep)-a*(106+e)
        need(num%128==0,"carry graph divisibility")
        g=num//128
        succ[(f,e,ep)]=[z for z in ((g,c,d) for c in (0,1) for d in (0,1)) if z in vs]
    # Linear-time removal of all vertices that cannot reach a directed cycle.
    from collections import deque,defaultdict
    incoming=defaultdict(list)
    remaining={v:len(succ[v]) for v in verts}
    for v,ws in succ.items():
        for w in ws: incoming[w].append(v)
    todo=deque(v for v in verts if remaining[v]==0)
    alive=set(verts)
    while todo:
        v=todo.popleft()
        if v not in alive:continue
        alive.remove(v)
        for u in incoming[v]:
            remaining[u]-=1
            if remaining[u]==0:todo.append(u)
    core={v:[w for w in succ[v] if w in alive] for v in alive}
    return dict(a=a,b=b,vertices=len(verts),core=len(core),
                branching=sum(len(ws)>1 for ws in core.values()),
                fixed=sum(v in ws for v,ws in core.items()),sample=sorted(core)[:6])

def offset_tests():
    examples=[]
    for K,m in CASES:
        n=36*m+31
        # The actual finite prefixes validate all odd-clock prefix formulas.
        for j in range(K):
            e=0 if m%128==18 else 1
            need(m%128==R[e],"GE selection")
            head=36*m+31
            for r in range(5):
                length,c=prefix(e,r)
                val=F(3**r*head+c,2**length)
                need(val.denominator==1 and val.numerator==path(head,length)[-1],"offset prefix")
            m=(243*m+106+e)//128
    criteria=[]
    for h in range(-26,27):
        for r in range(5):
            q,a,b=reduce_scale(h,r)
            residues=[(b*R[ep]-a*R[e])%128 for e in (0,1) for ep in (0,1)]
            deterministic=len(set(residues))==4
            need(deterministic or (h,r)==(0,0),"offset deterministic criterion")
            criteria.append(dict(h=h,r=r,q=q,a=a,b=b,deterministic=deterministic))
    # Exact graph first tests at affordable original scales, then duality covers h<0.
    for h in range(-12,13):
        for r in range(5):
            if h==0 and r==0:continue
            rat=F(2)**h/F(3)**r
            examples.append(dict(h=h,r=r,**graph(rat.numerator,rat.denominator)))
    # At a nonresonant scale graph determinism after shifting proves eventual
    # periodicity for any bounded integer carry, without graph enumeration.
    return dict(prefix_checks="passed",criterion_count=len(criteria),
                exceptional=[v for v in criteria if not v['deterministic']],
                graph_count=len(examples),nonempty=[x for x in examples if x['core']],
                branching=[x for x in examples if x['branching']])

if __name__ == "__main__":
    result=dict(inverse=inverse_tests(),offset=offset_tests())
    result['failures']=failures
    print(json.dumps(result,indent=2))
    raise SystemExit(bool(failures))
