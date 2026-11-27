"""Full maximal-minor enumeration and complete small polynomial lifts."""
import itertools
import math
import random
import time
import flint
from .common import P,Y,require,data,det,non23,evaluate,egcd,kernel_hnf

def run(bits, n, label, s=9):
    started = time.monotonic()
    U = data(bits, n)
    require(U is not None, 'Non-strict terminal window')
    m = 2*n-1
    A = [[Y**e for e in row] for row in U]
    D = {}
    f = P()
    for J in itertools.combinations(range(m), n):
        p = det([[row[j] for j in J] for row in A])
        D[J] = p
        f = f.gcd(p)
    require(f, 'Polynomial rank defect')
    Q = {}
    for J, p in D.items():
        Q[J], rem = divmod(p, f)
        require(not rem, 'Global minor factor did not divide')
    # Primitive row clearing preserves all non-2,3 determinant valuations.
    ints = [[8**(e-min(row))*s**(max(row)-e) for e in row] for row in U]
    H = flint.fmpz_mat(ints).transpose().hnf()
    raw = math.prod(abs(int(H[i, i])) for i in range(n))
    fvalue = non23(evaluate(f, f.degree(), s)) if s == 9 else None
    residual = non23(raw)//fvalue if s == 9 else None
    if s == 9:
        require(non23(raw) % fvalue == 0, 'Polynomial gcd evaluated divisibility failed')

    scalars = []
    g, bezout = 0, []
    for J in D:
        exchanges = [J]
        exchanges += [tuple(sorted([x for x in J if x != j] + [k]))
                      for j in J for k in range(m) if k not in J]
        L = max(Q[K].degree() for K in exchanges)
        d = evaluate(Q[J], L, s)
        gg, x, y = egcd(g, d)
        bezout = [x*b for b in bezout] + [y]
        g = gg
        scalars.append(dict(pivot=list(J), degree=L, scalar=d))
    require(g > 0, 'All divided scalars zero')
    if s == 9:
        require(non23(g) == residual, 'Evaluated minor gcd mismatch')
    K = kernel_hnf(ints)
    B, V = K.lll(transform=True)
    require(B == V*K and abs(V.det()) == 1, 'LLL transformation failed')
    candidates = [[int(x) for x in row] for row in B.tolist() if row[n] % 2]
    require(candidates, 'No odd character in saturated lattice')
    r = min(candidates, key=lambda row: max(map(abs, row)))
    Hr = max(map(abs, r))
    L = max(rec['degree'] for rec in scalars)
    ell = 1-Y if s == 9 else 1-3*Y
    # Only nonzero Bezout terms contribute. Reconstruct ALL coordinates.
    T = [P() for _ in range(m)]
    chosen = []
    for b, rec in zip(bezout, scalars):
        if not b:
            continue
        J = tuple(rec['pivot'])
        lift = [P() for _ in range(m)]
        for k in range(m):
            if k in J:
                continue
            lift[k] += r[k]*Q[J]
            for j in J:
                ordered = [k if x == j else x for x in J]
                inversions = sum(ordered[x] > ordered[y] for x in range(n) for y in range(x+1,n))
                lift[j] -= r[k]*((-1)**inversions)*Q[tuple(sorted(ordered))]
        require(all(sum((a*x for a,x in zip(row,lift)),P()) == 0 for row in A),
                'Divided adjugate is not a polynomial relation')
        require([evaluate(p,rec['degree'],s) for p in lift] == [rec['scalar']*x for x in r],
                'Complete scalar identity failed')
        T = [p+b*ell**(L-rec['degree'])*x for p,x in zip(T,lift)]
        chosen.append(dict(**rec, bezout=b))
    require(all(sum((a*x for a,x in zip(row,T)),P()) == 0 for row in A), 'Glued polynomial relation failed')
    require([evaluate(p,L,s) for p in T] == [g*x for x in r], 'Glued image failed')
    cyc = math.prod(s**d-8**d for d in range(1,2*n+1))
    R = 9**(n*n+1)*2**(16*n*n)
    out = dict(label=label, n=n, denominator=s, bits=''.join(map(str,bits)),
               polynomial_gcd=[int(a) for a in f.coeffs()], gcd_degree=f.degree(),
               raw_minor_gcd_bits=math.log2(raw), divided_non23=str(residual),
               complete_scalar_gcd=str(g), scalar_bits=math.log2(g), odd_bits=math.log2(Hr),
               image_bits=math.log2(g*Hr), budget_bits=math.log2(R), paid=(g*Hr<=R if s==9 else None),
               divides_single_cycle_product=(cyc % g == 0),
               coefficient_bits=math.log2(max(abs(int(a)) for p in T for a in p.coeffs())),
               declared_degree=L, actual_degree=max(p.degree() for p in T),
               bezout_terms=len(chosen), minors=len(D), elapsed=time.monotonic()-started)
    return out


def cases(n, count, full=False):
    if full:
        for i,bits in enumerate(itertools.product([0,1],repeat=3*n-3)):
            if data(bits,n) is not None:
                yield f'all{i}',list(bits)
        return
    for name, base in [('zero','0'),('one','1'),('p10','1010010101'),('p4','0011')]:
        bits=[int(base[(18*n+h)%len(base)]) for h in range(1-2*n,n-2)]
        if data(bits,n) is not None:
            yield name,bits
    tm=[(18*n+h).bit_count()%2 for h in range(1-2*n,n-2)]
    if data(tm,n) is not None:
        yield 'TM',tm
    rng=random.Random(11440+n)
    j=0
    while j<count:
        bits=[rng.randrange(2) for _ in range(3*n-3)]
        if data(bits,n) is not None:
            yield f'random{j}',bits
            j+=1
