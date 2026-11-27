"""Exact overlap-lift recurrence, signed-forcing control, and window projection test."""
from itertools import product
from math import gcd

P=(16,32,64); Q=(9,27,81); T=(0,1,5)


def req(b, s):
    if not b: raise ValueError(s)


def affine(w):
    p=q=1; t=0
    for j in w:
        t=Q[j]*t+p*T[j]
        p*=P[j]; q*=Q[j]
    return p,q,t


def residue(past, future):
    pp,qp,tp=affine(past); pf,qf,tf=affine(future)
    a=(-tf*pow(qf,-1,pf))%pf
    b=(tp*pow(pp,-1,qp))%qp
    h=pf*qp
    return (a+pf*((b-a)*pow(pf,-1,qp)%qp)),h


def edge(context,L):
    # context indexes -L,...,0,...,L, including the edge at zero.
    r,h=residue(context[:L],context[L:2*L])
    rr,hh=residue(context[1:L+1],context[L+1:])
    pf=affine(context[L:2*L])[0]
    qb=affine(context[1:L+1])[1]
    m=pf*qb; j=context[L]
    v=P[j]*rr-Q[j]*r-T[j]
    req(v%m==0,'nonintegral overlap defect')
    k=v//m
    req(P[j]*hh==m*P[context[-1]],'forward lift coefficient')
    req(Q[j]*h==m*Q[context[0]],'backward lift coefficient')
    req(-Q[context[0]]<=k<P[context[-1]],'exact forcing range')
    return r,rr,h,hh,k



def check_graphs():
    word_checks=0
    for n in range(1,8):
        for w in product(range(3),repeat=n):
            p,q,t=affine(w); D=p-q
            for L in (1,2,3):
                r0,h0=residue(tuple(w[(i-L)%n] for i in range(L)),tuple(w[i%n] for i in range(L)))
                pl=ql=1; tl=0
                for i in range(n):
                    context=tuple(w[(i+j)%n] for j in range(-L,L+1))
                    _,_,_,_,k0=edge(context,L)
                    pnew,qold=P[w[(i+L)%n]],Q[w[(i-L)%n]]
                    tl=qold*tl-pl*k0
                    pl*=pnew; ql*=qold
                req((pl,ql)==(p,q),'conductor changed')
                req(t-D*r0==h0*tl,'full source numerator identity')
                req(gcd(t,D)==gcd(tl,D),'reduced denominator changed')
                word_checks+=1

    # The relaxed forcing ranges admit a positive integer cycle at D>0.
    w=(1,2,1); n=(2,1,1); forces=[]; actual=[]
    for i in range(3):
        jold,jnew=w[(i-1)%3],w[(i+1)%3]
        k=Q[jold]*n[i]-P[jnew]*n[(i+1)%3]
        req(-Q[jold]<=k<P[jnew],'relaxed cycle left forcing range')
        forces.append(k)
        actual.append(edge(tuple(w[(i+j)%3] for j in (-1,0,1)),1)[-1])
    req(forces!=actual,'relaxed control unexpectedly uses true forcing')
    req(affine(w)[0]>affine(w)[1],'relaxed positive conductor failed')

    # At n_i=0, exact k=0 edges are a finite graph on 2L-letter contexts.
    # Compute strongly connected residue-free components by removing indegree-zero
    # vertices in the full graph. A surviving graph can contain feeders out of a
    # cycle; any nonbase survivor is reported and checked separately.
    results=[]; projection=None
    for L in range(1,7):
        size=3**(2*L)
        out=[[] for _ in range(size)]; indegree=[0]*size
        edges=positive=0
        types=[0,0,0]
        for code, context in enumerate(product(range(3),repeat=2*L+1)):
            r,rr,h,hh,k=edge(context,L)
            if k: continue
            start=code//3; end=code%size
            out[start].append(end); indegree[end]+=1
            edges+=1; positive+=r>0
            types[context[L]]+=1
            if L>1 and projection is None:
                shorter=context[1:-1]
                lower=edge(shorter,L-1)
                if lower[-1]:
                    projection=dict(L=L,context=''.join(map(str,context)),
                                    native_start=r,native_end=rr,lower_start=lower[0],
                                    lower_end=lower[1],lower_defect=lower[-1])
        queue=[v for v in range(size) if indegree[v]==0]
        distance=[0]*size
        parent=[-1]*size
        for v in queue:
            for u in out[v]:
                if distance[v]+1>distance[u]:
                    distance[u]=distance[v]+1
                    parent[u]=v
                indegree[u]-=1
                if indegree[u]==0: queue.append(u)
        surviving=[v for v in range(size) if indegree[v]>0]
        req(surviving==[0],'nonbase graph survivor requires examination')
        path_counterexample=None
        if max(distance)>L:
            v=max(range(size),key=lambda j:distance[j]); path=[]
            while v>=0:
                digits=[]; code=v
                for _ in range(2*L):
                    digits.append(code%3); code//=3
                digits=tuple(reversed(digits))
                path.append(dict(context=''.join(map(str,digits)),state=residue(digits[:L],digits[L:])[0]))
                v=parent[v]
            path_counterexample=list(reversed(path))
        results.append(dict(L=L,vertices=size,zero_defect_edges=edges,
                            positive_edges=positive,edges_by_label=types,
                            longest_acyclic_path=max(distance),path_length_le_L=max(distance)<=L,
                            path_counterexample=path_counterexample,cycle_survivors=surviving))
    req(projection is not None,'no failure of bare projection found')
    summary=dict(full_conductor_checks=word_checks,
                 relaxed_cycle=dict(word='121',lift_states=n,
                                    relaxed_forcing=forces,actual_forcing=actual,
                                    D=affine(w)[0]-affine(w)[1]),
                 graph_tests=results,projection_failure=projection,
                 standing='exact finite tests and algebraic identities; no uniform acyclicity proof')
    return summary
