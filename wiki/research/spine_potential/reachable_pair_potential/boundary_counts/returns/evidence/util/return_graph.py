"""Finite first-return tests; unknown paths stay unknown at the explicit cap.

All counts, return decisions and sampled affine certificates are exact.
The full inverse-square sums and logarithmic-bank values printed as floats
are diagnostics, not certified inequalities. The fixed prefix weights are
exact fractions, with original-source tail <= 1/R.
"""
from array import array
from collections import Counter
from fractions import Fraction


def require(value, label):
    if not value:
        raise RuntimeError(label)


def T(x, a=3, b=1):
    return (a*x+b)//2 if x & 1 else x//2


def forest(N, a=3, b=1):
    parent = array('I', [0])*(N+1)
    degree = array('I', [0])*(N+1)
    size = array('I', [1])*(N+1)
    minimum = array('I', range(N+1))
    weight = array('d', [0.0]+[1/(y*y) for y in range(1, N+1)])
    roots = []
    for y in range(1, N+1):
        z = T(y,a,b)
        if z <= N:
            parent[y] = z
            degree[z] += 1
        else:
            roots.append(y)
    order = array('I', (y for y in range(1,N+1) if degree[y] == 0))
    i = 0
    while i < len(order):
        y = order[i]
        z = parent[y]
        if z:
            size[z] += size[y]
            minimum[z] = min(minimum[z],minimum[y])
            weight[z] += weight[y]
            degree[z] -= 1
            if not degree[z]:
                order.append(z)
        i += 1
    root = array('I', [0])*(N+1)
    for y in reversed(order):
        root[y] = root[parent[y]] if parent[y] else y
    require(all(root[p] == p for p in roots), 'root labels')
    return roots, root, size, minimum, weight


def returning(p,N,a=3,b=1,cap=4096):
    x, peak, seen = p,p,set()
    for t in range(1,cap+1):
        x = T(x,a,b)
        peak = max(peak,x)
        if x <= N:
            require(t>=2,'exit was above boundary')
            return ('return',x,t,peak)
        if x in seen:
            return ('exterior_cycle',x,t,peak)
        seen.add(x)
    return ('unknown',x,cap,peak)


def affine(start,length,a=3,b=1):
    x,A,B,Q = start,1,0,1
    path=[x]
    for _ in range(length):
        if x & 1:
            A,B = a*A,a*B+b*Q
        Q*=2
        x=T(x,a,b)
        require(Q*x==A*start+B,'full affine coordinate identity')
        path.append(x)
    return dict(source=start,states=path,A=A,B=B,Q=Q,
                normalized_trace=str(Fraction(A*A,Q*Q*x*x)))


def census(k,a=3,b=1):
    N=1<<k
    roots,root,size,minimum,weight=forest(N,a,b)
    rows={p:returning(p,N,a,b) for p in roots}
    total=sum(size[p] for p in roots)
    total_weight=sum(weight[p] for p in roots)
    hist=Counter()
    for p,v in rows.items():
        if v[0]=='return':
            hist[v[2]]+=size[p]
    horizons=[2,4,8,16,32,64,128,256,512,4096]
    prefix=128
    prefixes={p:Fraction(0) for p in roots}
    for y in range(1,min(N,prefix)+1):
        if root[y]: prefixes[root[y]]+=Fraction(1,y*y)
    return_dest={p:(root[v[1]] if v[0]=='return' else -1)
                 for p,v in rows.items()}
    # Following only certified compressed edges; a repeated root is a real cycle.
    depths={0:0,-1:None}
    quotient_cycles=[]
    for p in roots:
        trail=[]
        seen={}
        q=p
        while q not in depths and q not in seen:
            seen[q]=len(trail)
            trail.append(q)
            q=return_dest[q]
        if q in seen:
            cyc=trail[seen[q]:]
            quotient_cycles.append(cyc)
            for r in cyc: depths[r]=0
            trail=trail[:seen[q]]
        d=depths[q]
        for r in reversed(trail):
            d=None if d is None else d+1
            depths[r]=d
    best=max(roots,key=lambda p:size[p],default=0)
    result=dict(N=N,a=a,b=b,open_sources=total,
                S=sum(size[p]**2 for p in roots),
                initial_weight_diagnostic=total_weight,
                exact_prefix_open_mass=str(sum(prefixes.values())),prefix=prefix,
                states=Counter(v[0] for v in rows.values()),
                return_max=max((v[2] for v in rows.values() if v[0]=='return'),default=0),
                return_max_root=max((p for p in roots if rows[p][0]=='return'),
                                    key=lambda p:rows[p][2],default=0),
                largest_component=dict(root=best,size=size[best] if best else 0,
                                       minimum=minimum[best]),
                quotient_cycles=quotient_cycles,
                quotient_max_depth=max((d for d in depths.values() if d is not None),default=0),
                unknown_roots=sum(depths[p] is None for p in roots),
                direct_closed_after_return=sum(size[p] for p in roots if return_dest[p]==0),
                survives_first_return=sum(size[p] for p in roots if return_dest[p]>0),
                profiles=[])
    for H in horizons:
        selected=[p for p,v in rows.items() if v[0]=='return' and v[2]<=H]
        # A known return is a transfer, not absorption. Propagate the unresolved
        # boundary backwards through every known return, keeping labels fixed.
        dest={p:(return_dest[p] if rows[p][0]=='return' and rows[p][2]<=H
                 else (0 if rows[p][0]=='exterior_cycle' else -1)) for p in roots}
        unresolved={0:False,-1:True}
        for p in roots:
            trail=[]
            seen=set()
            q=p
            while q not in unresolved and q not in seen:
                trail.append(q)
                seen.add(q)
                q=dest[q]
            # A finite repeated-root certificate proves boundedness; this does
            # not assert normalized-trace decay for the minus-sign map.
            value=unresolved[q] if q in unresolved else False
            for q in trail:
                unresolved[q]=value
        remaining=[p for p in roots if unresolved[p]]
        result['profiles'].append(dict(H=H,sources_returning=sum(size[p] for p in selected),
            initial_weight_returning_diagnostic=sum(weight[p] for p in selected),
            exact_prefix_returning=str(sum((prefixes[p] for p in selected),Fraction(0))),
            unresolved_after_all_known_returns=sum(size[p] for p in remaining),
            unresolved_weight_diagnostic=sum(weight[p] for p in remaining),
            exact_prefix_unresolved=str(sum((prefixes[p] for p in remaining),Fraction(0)))))
    return result


def small_exact():
    roots,root,_,_,_=forest(32)
    p=root[27]
    r=returning(p,32)
    require(p==27 and r[:3]==('return',31,3),'27 returns at 31')
    require(root[r[1]]==31,'returned source remains in open component')
    cert=affine(27,3)
    require(cert['normalized_trace']=='81/61504','nonzero source trace on reentry')
    return dict(return_counterexample=cert,next_root=31,
                relative_mass=str(Fraction(81,61504)*27*27))
