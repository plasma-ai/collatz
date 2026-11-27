"""Complete two-short-diamond incidence enumeration and exact refutations.

No solver, floating bounds, coordinate cap, or network is used.
"""
from itertools import combinations, permutations

def key(a):
    return tuple(sorted(a))


def det_small(mat):
    n=len(mat)
    if n==1:
        return mat[0][0]
    return sum((-1)**j * mat[0][j] * det_small([r[:j]+r[j+1:] for r in mat[1:]]) for j in range(n))


def interval_refutation(fixed, relations, allsets,lower=None):
    """Replay integer interval consequences; None means no proof found.

    The only initial unfixed bound is p>=1. A returned contradiction is
    independent of SMT, real optimization, and any coordinate ceiling.
    """
    bounds={a:[fixed.get(a,1),fixed.get(a,None)] for a in allsets}
    for a,v in (lower or {}).items():
        bounds[a][0]=max(bounds[a][0],v)
    steps=[]
    def pairlo(a,b): return bounds[a][0]*bounds[b][0]
    def pairhi(a,b):
        aa,bb=bounds[a][1],bounds[b][1]
        return None if aa is None or bb is None else aa*bb
    def tighten(v,lo=None,hi=None,why=None):
        oldlo,oldhi=bounds[v]
        newlo=oldlo if lo is None else max(oldlo,lo)
        newhi=oldhi if hi is None else hi if oldhi is None else min(oldhi,hi)
        if (newlo,newhi)!=(oldlo,oldhi):
            bounds[v]=[newlo,newhi]
            steps.append((v,newlo,newhi,why))
            return True
        return False
    changed=True
    while changed:
        changed=False
        for idx,(u,v,a,b,c,d) in enumerate(relations):
            lh=pairhi(u,v);rl=pairlo(a,b)+pairlo(c,d)
            rh1,rh2=pairhi(a,b),pairhi(c,d)
            rh=None if rh1 is None or rh2 is None else rh1+rh2
            ll=pairlo(u,v)
            if (lh is not None and lh<rl) or (rh is not None and rh<ll):
                return {'last_relation':idx,'bounds':(ll,lh,rl,rh),'steps':steps}
            if rh is not None:
                changed |= tighten(u,hi=rh//bounds[v][0],why=idx)
                changed |= tighten(v,hi=rh//bounds[u][0],why=idx)
            for t,other in ((u,v),(v,u)):
                if bounds[other][1] is not None:
                    changed |= tighten(t,lo=(rl+bounds[other][1]-1)//bounds[other][1],why=idx)
            if lh is not None:
                for t,other,e,f in ((a,b,c,d),(b,a,c,d),(c,d,a,b),(d,c,a,b)):
                    changed |= tighten(t,hi=(lh-pairlo(e,f))//bounds[other][0],why=idx)
            for vv,(low,high) in bounds.items():
                if high is not None and low>high:
                    return {'last_variable':vv,'bounds':(low,high),'steps':steps}
    return None


def search(k, x, y, q, z, r, m=3, new_count=2, min_x=1):
    n = k+2+new_count
    core = tuple(range(k-2))
    outer = tuple(range(k-2, k+2))
    new = tuple(range(k+2, n))
    allsets = list(combinations(range(n), k))
    relations = []
    for I in combinations(range(n), k-2):
        rest = [a for a in range(n) if a not in I]
        for a,b,c,d in combinations(rest, 4):
            relations.append(tuple(key(I+v) for v in
                ((a,c),(b,d),(a,b),(c,d),(a,d),(b,c))))
    seen=set(); count=0; statuses={}; conflicts=0
    # Cyclic rotation fixes the first old column. Remaining old columns
    # can be in any order; use the original core first only as an abstract
    # label list, not as an imposed cyclic-order restriction.
    # For k=3, the first centre is at zero and the four outer vertices
    # are in increasing order. For k=4 interleave the second core column
    # freely among those four; no common-column placement is excluded.
    old=tuple(range(k+2))
    orders=[]
    for ordertail in permutations(range(1,n)):
        order=(0,)+ordertail
        op=[order.index(a) for a in outer]
        if op != sorted(op):
            continue
        # Swap names of the two new vertices freely; retain both since
        # no numeric labels have been attached to them.
        if len(new)==2 and order.index(new[0])>order.index(new[1]):
            continue
        orders.append(order)
    for order in orders:
        position={a:i for i,a in enumerate(order)}
        def ordered(sub):
            return tuple(sorted(position[a] for a in sub))
        a,b,c,d=outer
        sides=[(a,b),(b,c),(c,d),(a,d)]
        diags=[(a,c),(b,d)]
        for side3 in range(4):
            for ydiag in (0,1):
                vals={ordered(core+side): (m if j==side3 else x if j==(side3+2)%4 else 1)
                      for j,side in enumerate(sides)}
                vals[ordered(core+diags[ydiag])]=y
                vals[ordered(core+diags[1-ydiag])]=q
                xslot=ordered(core+sides[(side3+2)%4])
                vals={a:v for a,v in vals.items() if v is not None}
                shared=core+diags[ydiag]
                cores2=[C for C in combinations(shared,k-2) if len(set(C)&set(core))==0]
                for core2, extra in ((C,E) for C in cores2 for E in combinations([t for t in range(n) if t not in shared],2)
                                     if set(new)<=set(E)):
                    rem=tuple(t for t in shared if t not in core2)
                    out2=sorted(rem+extra,key=lambda t:position[t])
                    aa,bb,cc,dd=out2
                    sides2=[(aa,bb),(bb,cc),(cc,dd),(aa,dd)]
                    side_y=next((j for j,side in enumerate(sides2) if set(side)==set(rem)),None)
                    if side_y is None:
                        continue
                    for zd in (0,1):
                        fixed=dict(vals);good=True
                        def put(sub,v):
                            nonlocal good
                            if v is None:
                                return
                            t=ordered(sub)
                            if t in fixed and fixed[t]!=v:
                                good=False
                            fixed[t]=v
                        for j,side in enumerate(sides2):
                            put(core2+side,y if j==side_y else m if j==(side_y+2)%4 else 1)
                        ds=[(aa,cc),(bb,dd)]
                        put(core2+ds[zd],z);put(core2+ds[1-zd],r)
                        if not good:
                            conflicts+=1
                            continue
                        sig=(tuple(sorted(fixed.items())),xslot if min_x>1 else None)
                        if sig in seen:
                            continue
                        seen.add(sig);count+=1
                        certificate=interval_refutation(fixed,relations,allsets,{xslot:min_x})
                        if certificate is not None:
                            statuses['interval_refuted']=statuses.get('interval_refuted',0)+1
                            continue
                        raise ValueError(('unrefuted incidence', k, new_count, fixed))
    return count, conflicts, statuses
