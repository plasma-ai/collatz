"""Complete finite evaluated residuals and original image lifts.

The construction uses the source coefficients, not a hypothetical ordinary
seed. A separate source residue checks each selected value. The L>=t limit
is checked against the complete image-value congruence preimage.
"""
import positive_minimum as X
import tail_image as P
from pathlib import Path
import json


def eye(r):
    return P.fmpz_mat([[int(i == j) for j in range(r)] for i in range(r)])


def alpha_at(cs, n, L):
    nz = [(k, P.valuation(c)) for k, c in enumerate(cs) if c]
    # For all sources here, k+v2(c_k) strictly increases on support.
    P.check(all(k+v < l+w for (k,v),(l,w) in zip(nz,nz[1:])),
            'monotone full binary coefficient orders')
    return [j+next(k+v for k,v in nz if k >= L-j) for j in range(n+1)]


def residual_column(B, cs, n, N, L, t):
    modulus = 1 << t
    w = 2*pow(3,-1,modulus) % modulus
    powers = [pow(w,k,modulus) for k in range(L)]
    col = []
    for row in P.rows(B):
        Q, R = P.H.pair(row,n)
        residual = Q*P.fmpq_poly(cs[:L])-R
        P.check(all(residual[k] == 0 for k in range(N)),
                'entire contact before evaluated head')
        value = sum(int(residual[k])*powers[k] for k in range(N,L)) % modulus
        col.append([value])
    return P.fmpz_mat(col)


def constrain(B, E, cs, n, N, L, t):
    alpha = alpha_at(cs,n,L)
    Z = P.impose(eye(B.nrows()),B,alpha,t,n)
    head = residual_column(B,cs,n,N,L,t)
    Z = P.impose(Z,head,[0],t,0)
    if L >= t:
        modulus = 1 << t
        w = 2*pow(3,-1,modulus) % modulus
        c = -sum(cs[k]*pow(w,k,modulus) for k in range(L)) % modulus
        col = P.fmpz_mat([[(int(E[i,0])*c+int(E[i,1]))%modulus]
                         for i in range(E.nrows())])
        direct = P.impose(eye(B.nrows()),col,[0],t,0)
        P.check(Z.hnf() == direct.hnf(),
                'full evaluated-head certificate equals value-congruence preimage')
    return Z, alpha, head


def run(name,cs,n,N,parameters):
    B,E,_ = P.prepare(cs,n,N)
    out = []
    for L,t in parameters:
        P.check(L >= N and L < len(cs) and 0 < t < P.BITS,
                'complete head and tail available')
        Z,alpha,head = constrain(B,E,cs,n,N,L,t)
        ans = X.minimum_at(B,E,Z,n,N,t,cs)
        if ans is None:
            out.append(dict(name=name,n=n,N=N,L=L,t=t,positive=False))
            continue
        co = P.rows(ans['lift']*B)[0]
        U = P.H.pair(co,n)
        P.H.contact(U,P.fmpq_poly(cs),n,N)
        P.check(P.original_image(U,n,3) == tuple(ans['original']),
                'complete original integer lift')
        P.check(min(alpha[j]+P.valuation(co[j]) for j in range(n+1) if co[j]) >= t,
                'every infinite-tail coordinate paid')
        hv = int((ans['lift']*head)[0,0])
        P.check(hv % (1 << t) == 0, 'complete evaluated residual head')
        g = P.math.gcd(*ans['original'])
        a,b = [v//g for v in ans['original']]
        actual = P.valuation((a*P.residue(cs,P.BITS)+b) % (1 << P.BITS))
        P.check(t-P.valuation(g) <= actual < P.BITS,
                'independent full source evaluation confirms nonzero primitive value')
        rec = dict(name=name,n=n,N=N,L=L,t=t,
                   guaranteed=ans['guaranteed'],content_v2=P.valuation(g),
                   primitive_height_bits=(a+b).bit_length(),value_v2=actual,
                   full_residue_equivalence=L>=t)
        print(json.dumps(rec),flush=True)
        out.append(rec)
    return out


def boundary(cs,C,n,N):
    B,E,_ = P.prepare(cs,n,N)
    gs=[];prev=0
    for k,c in enumerate(cs[:N]):
        num=(C if k==0 else 3*prev)+c
        P.check(num%2==0 and num>0,'single ordinary positive integral quotient')
        prev=num//2;gs.append(prev)
    for i,co in enumerate(P.rows(B)):
        Q,R = P.H.pair(co,n)
        S = Q*P.fmpq_poly(gs)
        S = P.fmpq_poly([S[k] for k in range(N)])
        b = int(S[N-1])
        expected = P.fmpq_poly([0]*N+[-3*b])
        P.check(P.fmpq_poly([2,-3])*S-C*Q-R == expected,
                'exact full polynomial boundary identity')
        v = int(E[i,0])*C+int(E[i,1])
        P.check(v*3**(N-n-1) == (1<<N)*b,
                'full ordinary image is exact integral boundary coefficient')
        P.check(b%3**(N-n-1)==0,'complete ternary divisibility paid')
    rec=dict(name='boundary',C=C,n=n,N=N,full_basis_rows=B.nrows())
    print(json.dumps(rec),flush=True)
    return rec
