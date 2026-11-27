"""Exact grade descent of the full image kernel, with inherited tail price."""
import positive_minimum as X
import tail_image as P
from pathlib import Path
import json


def independent_rows(M):
    rr=[r for r in P.rows(M.hnf()) if any(r)]
    return P.fmpz_mat(rr)


def run(name,cs,n,N,t):
    B,E,alpha=P.prepare(cs,n,N)
    B0,E0,_=P.prepare(cs,n-1,N)
    factor=P.fmpq_poly([2,-3])
    products=[]
    for row in P.rows(B0):
        U=P.H.pair(row,n-1)
        products.append((factor*U[0],factor*U[1]))
    M=P.fmpz_mat(P.H.rows(products,n))
    hh,uu=E.hnf(transform=True)
    ix=[i for i in range(hh.nrows()) if not hh[i,0] and not hh[i,1]]
    K=P.fmpz_mat([P.rows(uu*B)[i] for i in ix])
    P.check(independent_rows(K)==independent_rows(M),
            'entire integer image kernel equals (2-3z) times lower-grade contacts')
    Z=P.impose(P.fmpz_mat([[int(i==j) for j in range(B.nrows())]
                         for i in range(B.nrows())]), B,alpha,t,n)
    he,ue=(Z*E).hnf(transform=True)
    iz=[i for i in range(he.nrows()) if not he[i,0] and not he[i,1]]
    direct=P.fmpz_mat([P.rows(ue*Z*B)[i] for i in iz])
    W=P.impose(P.fmpz_mat([[int(i==j) for j in range(M.nrows())]
                         for i in range(M.nrows())]), M,alpha,t,n)
    inherited=W*M
    P.check(independent_rows(direct)==independent_rows(inherited),
            'full tail-restricted kernel retains all transported coefficient constraints')
    for row in P.rows(W*B0):
        q=P.H.pair(row,n-1)[0]
        for j in range(n+1):
            uj=q[j] if j<n else 0
            prev=q[j-1] if j else 0
            value=2*uj-3*prev
            P.check(int(value) % (1<<max(0,t-alpha[j])) == 0,
                    'each inherited binary recurrence inequality')
    # Compare a tempting free restart at the old raw tail level. No claim
    # of equality is assumed; this is the relevant first adverse test.
    al0=P.prepare(cs,n-1,N)[2]
    W0=P.impose(P.fmpz_mat([[int(i==j) for j in range(B0.nrows())]
                          for i in range(B0.nrows())]),B0,al0,t,n-1)
    free=W0*M
    rec=dict(name=name,n=n,N=N,t=t,rank=B.nrows(),kernel_rank=M.nrows(),
             transported_index_bits=abs(int(W.det())).bit_length(),
             free_lower_grade_index_bits=abs(int(W0.det())).bit_length(),
             free_restart_equal=independent_rows(free)==independent_rows(inherited))
    print(json.dumps(rec),flush=True)
    return rec
