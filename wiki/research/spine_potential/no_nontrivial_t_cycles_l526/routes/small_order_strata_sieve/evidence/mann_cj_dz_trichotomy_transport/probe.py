#!/usr/bin/env python3
# evidence: entry
"""Exhaustive exact support-5/6 rational relation classifier at d=6,18,28."""
from itertools import combinations
import json, math

# Low-to-high coefficients of the monic cyclotomic polynomial.
PHI = {6:[1,-1,1], 18:[1,0,0,-1,0,0,1],
       28:[1,0,-1,0,1,0,-1,0,1,0,-1,0,1]}
P = 1_000_003

def powers_mod(d):
    f, n = PHI[d], len(PHI[d])-1
    out, v = [], [1]+[0]*(n-1)
    for _ in range(d):
        out.append(v)
        w = [0]+v
        lead = w.pop()
        for i in range(n): w[i] -= lead*f[i]
        v = w
    return out

def rank_mod(rows):
    if not rows: return 0
    a=[[(x%P) for x in r] for r in rows]; m,n=len(a),len(a[0]); r=0
    for c in range(n):
        q=next((i for i in range(r,m) if a[i][c]),None)
        if q is None: continue
        a[r],a[q]=a[q],a[r]; z=pow(a[r][c],-1,P)
        a[r]=[(x*z)%P for x in a[r]]
        for i in range(m):
            if i!=r and a[i][c]:
                z=a[i][c]; a[i]=[(x-z*y)%P for x,y in zip(a[i],a[r])]
        r+=1
    return r

def signed_polygons(d, primes):
    """Prime polygons after absorbing a negative coefficient as zeta^(d/2)."""
    out=set()
    for p in primes:
        if p>6: continue
        gap=d//p
        for a in range(gap):
            roots=[(a+j*gap)%d for j in range(p)]
            for mask in range(1<<p):
                v=[0]*d
                for j,u in enumerate(roots):
                    neg=(mask>>j)&1
                    i=(u-d//2)%d if neg else u
                    v[i] += -1 if neg else 1
                if any(v): out.add(tuple(v))
    return [(frozenset(i for i,x in enumerate(v) if x),v) for v in out]

results=[]; exceptions=[]; max_entry=0
for d in (6,18,28):
    vec=powers_mod(d); deg=len(vec[0]); counts={}
    max_entry=max(max_entry,max(abs(x) for v in vec for x in v))
    primes=[p for p in (2,3,5,7) if d%p==0]
    polygons=signed_polygons(d,primes)
    max_entry=max(max_entry,max(abs(x) for _,v in polygons for x in v))
    for s in (5,6):
        total=nonzero=0
        for tail in combinations(range(1,d),s-1):
            S=(0,)+tail; pos={e:i for i,e in enumerate(S)}; total+=1
            rows=[[vec[e][i] for e in S] for i in range(deg)]
            ker=s-rank_mod(rows)
            gens=[[v[e] for e in S] for supp,v in polygons if supp.issubset(pos)]
            span=rank_mod(gens)
            nonzero += bool(ker)
            if ker!=span and len(exceptions)<20:
                exceptions.append({"d":d,"support":S,"kernel_dim":ker,
                                   "polygon_span_dim":span})
        counts[str(s)]={"supports_with_zero":total,"relation_supports":nonzero}
    results.append({"d":d,"phi_degree":deg,"prime_polygons":primes,"counts":counts})

# Every relevant minor has order <=6 and entries bounded by max_entry, so
# Hadamard gives |det| <= (sqrt(6)*B)^6 = 216*B^6 < P.  Thus modular rank=P
# rank is exactly rational rank, not a probabilistic test.
bound=216*max_entry**6
out={"arithmetic":"integer cyclotomic reduction; exact rank via certified prime",
     "prime":P,"max_matrix_entry":max_entry,"hadamard_minor_bound":bound,
     "prime_exceeds_bound":P>bound,"translation_reduction":"support contains 0",
     "results":results,"exceptions":exceptions}
print(json.dumps(out,indent=2,sort_keys=True))
raise SystemExit(0 if P>bound and not exceptions else 1)
