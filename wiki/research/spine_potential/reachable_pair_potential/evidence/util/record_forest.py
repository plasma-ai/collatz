"""Exact increasing record forest, built without global orbit completion.

A state n advances to its first orbit value greater than n, or to None if
its trajectory repeats inside [1,n]. Even states use previously computed
record edges; odd states advance immediately. Every edge retains both
integer affine coordinates: T^m(n)=(3^o*n+b)/2^m.
"""
from fractions import Fraction as F
from .record_clocks import step, require
from .record_demand import exits_at


def direct_edge(n):
    x,o,m,b=n,0,0,0
    seen=set()
    while x<=n and x not in seen:
        seen.add(x)
        odd=x&1
        if odd:
            b=3*b+(1<<m)
            o+=1
        m+=1
        x=step(x)
    return (x,o,m,b) if x>n else None

def forest(N):
    edges={}
    for n in range(1,N+1):
        if n&1:
            edge=(step(n),1,1,1)
        else:
            x,o,m,b=n//2,0,1,0
            while x<n and edges[x] is not None:
                z,a,l,d=edges[x]
                b=3**a*b+(1<<m)*d
                o+=a
                m+=l
                x=z
            edge=(x,o,m,b) if x>n else None
        edges[n]=edge
        if edge:
            z,o,m,b=edge
            require((1<<m)*z==3**o*n+b,'exact complete affine identity')
            require(n<z<=step(n if n&1 else n-1),'first-record physical interval')
    return edges

def record_polynomials(N,edges):
    # At z retain the coefficient h^2*s^y*t^R for each actual source y.
    polynomials={z:{z:(F(1),0)} for z in range(1,N+1)}
    for n in range(1,N+1):
        if edges[n] is None:
            continue
        z,o,m,b=edges[n]
        if z>N:
            continue
        factor=F(3**(2*o),1<<(2*m))
        for y,(h2,R) in polynomials[n].items():
            require(y not in polynomials[z],'deterministic source occurs once')
            polynomials[z][y]=(factor*h2,R+1)
    return polynomials

def certificate(N=512):
    edges=forest(N)
    for n in range(1,N+1):
        require(edges[n]==direct_edge(n), 'accelerated forest versus finite raw path')
    ps=record_polynomials(N,edges)
    rows=[]
    for x in (3,5,7,11,17,19,27,31,53,161):
        z=step(x)
        expected={}
        for y in range(1,z):
            e=exits_at(y,z)
            if e is not None:
                v,h,R,peak=e
                require(v==x,'full first-exit guard')
                expected[y]=(F(9,4)*h*h,R+1)
        actual={y:v for y,v in ps[z].items() if y<z}
        require(actual==expected,'polynomial equals every charged actual source')
        D=F(0)
        for y,(h2,R) in actual.items():
            A=1<<y
            D+=F(4,9)*h2*F(A,(A+R-1)*(A+R))
        J=sum((h2/F(1<<y) for y,(h2,R) in ps[z].items()),F(0))
        require(D<=F(4,9)*(J-F(1,1<<z)), 'exponential source majorant')
        rows.append({'input':x,'record_endpoint':z,'source_count':len(actual),
                     'demand':str(D),'demand_approx':float(D),
                     'exponential_boundary_majorant_J':str(J),'J_approx':float(J)})
    amplifications=[]
    for k in range(1,9):
        n=(1<<k)-1
        x=n
        for j in range(k):
            require(x&1 and step(x)>x,'guarded all-odd record segment')
            x=step(x)
        require(x==3**k-1,'actual all-odd endpoint')
        amplifications.append({'length':k,'source':n,'endpoint':x,
                               'resolvent_entry_lower':str(F(9,4)**k)})
    # Cycles are retained as absorbing record states, never called divergent.
    require(edges[1]==(2,1,1,1) and edges[2] is None,'ordinary cycle retained')
    # Recompute symbolic prefixes for the first 512 roots, including full
    # carry thresholds. Interior multiplicative clocks must be below one.
    carry_only=[]
    for n in range(1,N+1):
        e=edges[n]
        if e is None:
            continue
        z,o,m,b=e
        x,oi,bi=n,0,0
        for i in range(m):
            if i:
                require(3**oi < 1<<i,'proper record prefix clock is below one')
                require(F(bi,(1<<i)-3**oi)<=n,'exact proper-prefix carry guard')
            if x&1:
                bi=3*bi+(1<<i)
                oi+=1
            x=step(x)
        if 3**o < 1<<m:
            require(n < F(b,(1<<m)-3**o),'carry-only terminal upper guard')
            carry_only.append({'source':n,'record_endpoint':z,'odd_count':o,
                               'length':m,'carry':b,'clock':str(F(3**o,1<<m))})
    out={'finite_forest_sources':N,'edges_checked_against_finite_raw_path':N,
         'record_edges':sum(e is not None for e in edges.values()),
         'source_record_coefficients':sum(map(len,ps.values())),
         'exact_full_boundary_fixtures':rows,'uniform_resolvent_obstruction':amplifications,
         'carry_only_record_fixtures':carry_only}
    return out
