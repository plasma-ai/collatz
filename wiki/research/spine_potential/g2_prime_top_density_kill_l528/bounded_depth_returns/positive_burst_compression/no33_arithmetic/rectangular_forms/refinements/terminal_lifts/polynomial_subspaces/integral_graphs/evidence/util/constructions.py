"""Exact corner frames, nonunit-core lifts, cofactors, and dual tests."""
import math

import flint

from util.kernel import P, Y, budget, exponents, free_columns, lead, module_basis, relations, require, specialize


def gaussian(n):
    out = [P([1])]
    for a in range(1,n+1):
        out = [out[k] if k == 0 else out[k-1] if k == a else
               out[k]+Y**(a-k)*out[k-1] for k in range(a+1)]
    return out


def corner(n):
    g = gaussian(n)
    vectors = []
    for j in range(n+1):
        r = [P() for _ in range(2*n+1)]
        for m in range(n+1):
            r[j+m] = (-1)**m*Y**(j*(n-m))*g[m]
        vectors.append(r)
    b = [P() for _ in range(2*n+1)]
    for m,p in enumerate(gaussian(n-1)):
        b[n+m] = (-1)**m*Y**(m+n*(n-1-m))*p
    d = P([1])
    for a in range(2,n):
        d *= 1-Y**a
    e = (n*n+n)//2-1
    w = [d*vectors[n][k]-(-1)**n*Y**e*b[k] for k in range(2*n+1)]
    rows = vectors[:n]+[w]
    ee = exponents([1]+[0]*(3*n-2), n)
    relations(n,ee,rows)
    L = (3*n*n-n)//2-1
    H = 2**(2*n-2)+2**(n-1)
    require(max(lead(r)[0] for r in rows) <= L, 'corner degree')
    require(max(abs(int(a)) for r in rows for p in r for a in p) <= H, 'corner coefficient price')
    require((L+1)*9**L*H < 2**(8*n*n) < budget(n), 'corner complete price')
    _,free = free_columns(n,ee)
    heads = flint.fmpz_mat([[int(row[k][0]) for k in free] for row in rows])
    require(abs(heads.det()) == 1, 'corner integral constant frame')
    require(flint.fmpz_mat([specialize(r,L) for r in rows]).rank() == n+1, 'corner specialization')


def core(d):
    n,L = d['n'],d['L']
    ee = exponents(d['bits'],n)
    nv = (2*n+1)*(L+1)
    require(nv == d['variables'], 'core variable coverage')
    free = d['free']
    records = [(k,{int(j):a for j,a in other.items()}) for k,other in d['record']]
    require(len(set(free)) == len(free), 'distinct residual variables')
    require(set(free).isdisjoint(k for k,_ in records), 'disjoint eliminated variables')
    require(sorted(free+[k for k,_ in records]) == list(range(nv)), 'complete substitution partition')
    lift = [[0]*len(free) for _ in range(nv)]
    for j,k in enumerate(free):
        lift[k][j] = 1
    done = set(free)
    for k,other in reversed(records):
        require(set(other) <= done, 'acyclic integral substitutions')
        for a,c in other.items():
            for j,x in enumerate(lift[a]):
                lift[k][j] -= c*x
        done.add(k)
    A = flint.fmpz_mat(d['core'])
    H,U = A.transpose().hnf(transform=True)
    require(H == U*A.transpose(), 'Hermite transform identity')
    inds = [i for i in range(H.nrows()) if all(H[i,j] == 0 for j in range(H.ncols()))]
    K = flint.fmpz_mat([[U[i,j] for j in range(U.ncols())] for i in inds]).lll()
    require(K*A.transpose() == flint.fmpz_mat(K.nrows(),A.nrows()), 'core kernel')
    full = K*flint.fmpz_mat(lift).transpose()
    rows = [[P([int(full[i,k*(L+1)+a]) for a in range(L+1)]) for k in range(2*n+1)]
            for i in range(full.nrows())]
    relations(n,ee,rows)
    basis,_ = module_basis(n,ee,1073741827)
    dimension_bound = sum(max(0,L-lead(r)[0]+1) for r in basis)
    require(K.rank() == K.nrows() == dimension_bound, 'complete rational coefficient space')
    T = max(sum(abs(a) for a in r) for r in lift)
    HC = max(abs(int(K[i,j])) for i in range(K.nrows()) for j in range(K.ncols()))
    price = (L+1)*9**L*T*HC
    require(price <= budget(n), 'entire lifted core basis paid')
    specs = [specialize(r,L) for r in rows]
    require(flint.fmpz_mat(specs).rank() == n+1, 'full evaluated rank of core lift')
    require(max(abs(a) for r in specs for a in r) <= price, 'raw core specialization bound')
    return dict(n=n,L=L,dimension=K.nrows(),core_bits=HC.bit_length(),lift_bits=T.bit_length(),price_bits=price.bit_length())


def cofactor(d):
    n,cols = d['n'],d['columns']
    ee = exponents(d['bits'],n)
    rows = [[P(p) for p in r] for r in d['basis']]
    require(len(rows) == 1 and cols == list(range(n,2*n+1)), 'rightmost cofactor support')
    row = rows[0]
    relations(n,ee,rows,cols)
    g = P()
    for p in row:
        g = g.gcd(p)
    require(g == 1, 'primitive polynomial common divisor')
    prime = 1073741827
    # A nonzero specialized minor proves full function-field row rank.
    rank = flint.nmod_mat([[pow(2,ee[i-k+2*n-1],prime) for k in cols] for i in range(1,n+1)],prime).rank()
    require(rank == n, 'one-dimensional polynomial kernel')
    degree = lead(row)[0]
    require(degree == d['degree'], 'exact primitive cofactor degree')
    values = specialize(row,degree,True)
    require(max(map(abs,values)) < budget(n), 'actual primitive cofactor price')
    return dict(n=n,degree=degree,primitive_bits=max(map(abs,values)).bit_length())


def dual(n,kind):
    M = 18*n
    inds = range(M+1-2*n,M+n)
    bits = [j.bit_count()%2 for j in inds] if kind == 'tm' else (
        [int('1010010101'[j%10]) for j in inds] if kind == 'p10' else [0]*(3*n-1))
    ee = exponents(bits,n)
    rows = []
    for i in range(1,n+1):
        es = [ee[i-k+2*n-1] for k in range(2*n+1)]
        D = max(es)
        row = [8**e*9**(D-e) for e in es]
        g = math.gcd(*row)
        rows.append([a//g for a in row])
    A = flint.fmpz_mat(rows)
    H,U = A.transpose().hnf(transform=True)
    inds = [i for i in range(H.nrows()) if all(H[i,j] == 0 for j in range(H.ncols()))]
    K = flint.fmpq_mat([[U[i,j] for j in range(U.ncols())] for i in inds])
    D = (K*K.transpose()).inv()*K
    den = math.lcm(*(int(D[i,j].q) for i in range(D.nrows()) for j in range(D.ncols())))
    Z = flint.fmpz_mat([[int(D[i,j]*den) for j in range(D.ncols())] for i in range(D.nrows())]).lll()
    Zq = flint.fmpq_mat(Z)
    G = Zq*Zq.transpose()
    dim = G.nrows()
    mu = [[flint.fmpq(0)]*dim for _ in range(dim)]
    gs = []
    for i in range(dim):
        for j in range(i):
            mu[i][j] = (G[i,j]-sum(mu[i][k]*mu[j][k]*gs[k] for k in range(j)))/gs[j]
        gs.append(G[i,i]-sum(mu[i][j]**2*gs[j] for j in range(i)))
    # Numerical LLL may use eta > 1/2. Exact integer row operations
    # enforce the 1/2 constant needed by the reciprocal bound.
    for i in range(dim):
        for j in range(i-1,-1,-1):
            if abs(mu[i][j]) <= flint.fmpq(1,2):
                continue
            value = mu[i][j]
            nearest = (2*int(value.p)+int(value.q))//(2*int(value.q))
            for k in range(Z.ncols()):
                Z[i,k] -= nearest*Z[j,k]
            for k in range(j):
                mu[i][k] -= nearest*mu[j][k]
            mu[i][j] -= nearest
    require(all(abs(mu[i][j]) <= flint.fmpq(1,2) for i in range(dim) for j in range(i)),
            'exact size-reduced dual basis')
    Zq = flint.fmpq_mat(Z)
    G = Zq*Zq.transpose()
    for i in range(dim):
        for j in range(i+1):
            value = sum((mu[i][k] if k < i else 1)*(mu[j][k] if k < j else 1)*gs[k]
                        for k in range(j+1))
            require(G[i,j] == value, 'reduced exact Gram-Schmidt identity')
    tau = min(gs)/den**2
    require(tau > 0 and min(gs) == G[0,0], 'exact dual first minimum')
    recovered = G.inv()*Zq*den
    require(all(recovered[i,j].q == 1 for i in range(dim) for j in range(Z.ncols())),
            'recovered ordinary integral primal basis')
    require((n+1)**2*flint.fmpq(9,4)**n <= budget(n)**2*tau, 'paid reciprocal Gram-Schmidt bound')
