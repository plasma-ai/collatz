"""Exact source-retaining trace envelope on a certified finite return graph."""
from fractions import Fraction

from .return_graph import T, affine, forest, require, returning


def solve(N,H):
    roots,root,_,_,_=forest(N)
    physical_maximum=N
    dest={}
    factor={}
    lengths={}
    for p in roots:
        kind,r,t,peak=returning(p,N,cap=H)
        if kind=='unknown':
            dest[p]=-1
            factor[p]=Fraction(1)
            continue
        physical_maximum=max(physical_maximum,peak)
        if kind=='exterior_cycle' or root[r]==0:
            dest[p]=0
            factor[p]=Fraction(0)
            continue
        q=root[r]
        x=r
        while x!=q:
            require(x<=N,'internal suffix guard')
            x=T(x)
            t+=1
        cert=affine(p,t)
        require(cert['states'][-1]==q,'exact next exit root')
        factor[p]=Fraction(cert['A']*p,cert['Q']*q)**2
        require(0<factor[p]<=1,'positive carry')
        dest[p]=q
        lengths[p]=t
    price={0:Fraction(0),-1:Fraction(1)}
    for p in roots:
        trail=[]
        seen={}
        q=p
        while q not in price and q not in seen:
            seen[q]=len(trail)
            trail.append(q)
            q=dest[q]
        if q in seen:
            cycle=trail[seen[q]:]
            product=Fraction(1)
            for z in cycle: product*=factor[z]
            require(product<1,'positive cycle normalized trace decay')
            for z in cycle: price[z]=Fraction(0)
            trail=trail[:seen[q]]
        for z in reversed(trail):
            price[z]=factor[z]*price[dest[z]]
    terms={}
    for y in range(1,N+1):
        p=root[y]
        if p==0:
            terms[y]=Fraction(0)
            continue
        x,t=y,0
        while x!=p:
            require(x<=N,'complete original source guard')
            x=T(x)
            t+=1
        cert=affine(y,t)
        terms[y]=Fraction(cert['A'],cert['Q']*p)**2*price[p]
        # Independently flatten the entire known component chain, preserving
        # this original source. A successful return is never a new birth.
        x=p
        seen=set()
        while x not in seen and x and dest[x]!=-1:
            seen.add(x)
            if dest[x]==0:
                x=0
                break
            t+=lengths[x]
            x=dest[x]
        if x==0 or x in seen:
            direct=Fraction(0)
        else:
            check=affine(y,t)
            require(check['states'][-1]==x,'flattened physical endpoint')
            direct=Fraction(check['A'],check['Q']*x)**2
        require(direct==terms[y],'sourcewise flattening and trace transfer')
    if N==32 and H==4:
        require(terms[27]==Fraction(81,61504),'return retains source 27')
        require(price[27]==Fraction(59049,61504),'full return multiplier')
    # L7828 charges at the preceding RECORD, not at the exit predecessor.
    # Leave one maximum-step buffer so any crossing of this larger boundary
    # has a previous record occurring after the unresolved root was reached.
    boundary=(3*physical_maximum+2)//2
    record_charge=Fraction(0)
    for y in range(1,N+1):
        x,A,Q=y,1,1
        record=y
        saved=Fraction(1,y*y)
        seen=set()
        while x<=boundary and x not in seen:
            seen.add(x)
            if x>record:
                record=x
                saved=Fraction(A,Q*x)**2
            A*=3 if x&1 else 1
            Q*=2
            x=T(x)
        if x>boundary:
            record_charge+=saved
    require(record_charge<=sum(terms.values()),'buffered pre-exit record bridge')
    return dict(N=N,H=H,cohort_escape_upper=str(sum(terms.values())),
                original_tail_upper=str(Fraction(1,N)),
                certified_physical_maximum=physical_maximum,
                buffered_record_boundary=boundary,
                unaged_cohort_record_charge=str(record_charge),
                source27=str(terms.get(27,0)),
                positive_source_terms=sum(v>0 for v in terms.values()),
                max_price=str(max(price.values())))
