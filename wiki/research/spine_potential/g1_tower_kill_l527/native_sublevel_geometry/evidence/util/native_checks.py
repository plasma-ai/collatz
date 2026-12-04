"""Exact native residual checks. Finite witnesses only; no H1 supplier is certified."""

from collections import Counter, defaultdict
from fractions import Fraction as F
from functools import reduce
from math import gcd, log2

import sympy as sp


def require(test, message):
    if not test:
        raise ValueError(message)


def orbit(n, count):
    require(n > 0, "positive original")
    xs = [n]
    for _ in range(count):
        x = xs[-1]
        xs.append(x//2 if x % 2 == 0 else (3*x+1)//2)
    return xs


def dep(v):
    require(v > 0, "positive shifted label")
    return (v & -v).bit_length()-1


def blocks(n, cut):
    xs = orbit(n, cut)
    heads = [0]+[t+1 for t in range(cut) if xs[t] % 2 == 0]
    require(cut in heads, "complete head cut")
    out = []
    for t in heads:
        if t >= cut:
            break
        v = xs[t]+1
        d = dep(v)
        out.append(dict(tau=t, d=d, L=d+1, m=v >> d, v=v))
    for b,nxt in zip(out, out[1:]+[dict(tau=cut)]):
        require(b["tau"]+b["L"] == nxt["tau"], "whole block and connector")
    return out


def toll(bl, i, j):
    require(0 <= i < j < len(bl), "ordered toll indices")
    E, Fexp, Q = 0, 0, 0
    for k in range(i,j):
        Q = 3**bl[k]["d"]*Q+2**E
        Fexp += bl[k]["d"]
        E += bl[k+1]["d"]+1
    require(2**E*bl[j]["m"] == 3**Fexp*bl[i]["m"]+Q, "complete toll identity")
    return E, Fexp, Q


def private_part(m, others):
    product = 3
    for value in others:
        product *= value
    rem = m
    while (common := gcd(rem, product)) > 1:
        rem //= common
    return rem


def peel(bl):
    alive = list(range(len(bl)))
    deleted = []
    while True:
        candidates = [i for i in alive if private_part(
            bl[i]["m"], [bl[j]["m"] for j in alive if j != i]) > 1]
        if not candidates:
            return deleted, alive
        i = candidates[0]
        deleted.append(i)
        alive.remove(i)


def phase_row(b, primes):
    fac = sp.factorint(b["m"])
    return [b["tau"] + b["d"], int(fac.get(3, 0)) - b["tau"]] + [
        int(fac.get(p, 0)) for p in primes]


def prime_ledger(bl, ids):
    factors = {i: {int(p): int(e) for p, e in sp.factorint(bl[i]["m"]).items()}
               for i in ids}
    primes = sorted({p for fac in factors.values() for p in fac if p >= 5})
    rows = []
    for p in primes:
        exps = [factors[i].get(p, 0) for i in ids]
        least = min(exps)
        step = reduce(gcd, (e - least for e in exps))
        if step == 0:
            continue
        degree = (max(exps) - least) // step
        top = [i for i in ids if factors[i].get(p, 0) == max(exps)]
        occ = [i for i in ids if factors[i].get(p, 0)]
        # The proved root-factor bound is D log(2) + log(2*top_count).
        # This integer represents its exponential, with no floating guard.
        exp_price = 2**degree * (2 * len(top))
        for j in top:
            for k in top:
                if j < k:
                    require(toll(bl, j, k)[2] % p == 0, "lost native toll")
        rows.append(dict(prime=p, exponents=sorted(set(exps)), step=step,
                         min_exponent=least, degree=degree, top=top, occurrence=occ,
                         coefficient_blocks={str(e): [i for i in ids if factors[i].get(p,0) == e]
                                             for e in sorted(set(exps))},
                         exp_tail_price=exp_price))
    return rows


def native_cuts():
    out = []
    for n, cut, expected in [(2386, 27, (11, 8, 3)), (2386, 36, (12, 8, 4)),
                              (1934, 63, (24, 8, 16)), (1934, 70, (27, 9, 18))]:
        bl = blocks(n, cut)
        xs = orbit(n,cut)
        residual = defaultdict(int)
        for t,x in enumerate(xs[:-1]):
            residual[t,F(x+1)] += 1
            residual[t+1,F(3*(x+1),2)] -= 1
        residual = {k:v for k,v in residual.items() if v}
        head_residual = defaultdict(int)
        for b in bl:
            head_residual[b["tau"],F(b["v"])] += 1
            head_residual[b["tau"]+b["L"], F(b["v"])*F(3,2)**b["L"]] -= 1
        head_residual = {k:v for k,v in head_residual.items() if v}
        require(residual == head_residual, "complete graph and head residual agree")
        require(len(residual) == 2*len(bl) == sum(v*v for v in residual.values()),
                "every residual character and its norm")
        require(max(t for t,q in residual) == cut, "terminal virtual row")
        deleted, core = peel(bl)
        require((len(bl), len(deleted), len(core)) == expected, "native core changed")
        rows = prime_ledger(bl, core)
        best = min(rows, key=lambda row: row["exp_tail_price"])
        out.append(dict(source=n, cut=cut, blocks=len(bl), deleted=deleted, core=core,
                        head_ledger=[dict(b, factorization={str(p): int(e)
                                      for p,e in sp.factorint(b["m"]).items()}) for b in bl],
                        all_full_slices=prime_ledger(bl, list(range(len(bl)))),
                        core_depths=[bl[i]["d"] for i in core],
                        core_marks=[bl[i]["m"] for i in core], best_tail_slice=best,
                        all_core_slices=rows))
    return out


def rectangle():
    bl = blocks(2386, 36)
    ids = [0, 2, 9, 11]
    require([bl[i]["L"] for i in ids] == [1, 8, 2, 9], "rectangle lengths")
    require(bl[0]["tau"] + bl[11]["tau"] == bl[2]["tau"] + bl[9]["tau"],
            "rectangle time")
    require(bl[0]["v"] * bl[11]["v"] == bl[2]["v"] * bl[9]["v"],
            "rectangle label")
    primes = sorted({int(p) for i in ids for p in sp.factorint(bl[i]["m"]) if p >= 5})
    rows = [sp.Matrix(phase_row(bl[i], primes)) for i in ids]
    require(rows[0] + rows[3] == rows[1] + rows[2], "conditional relation")
    require(sp.Matrix.hstack(rows[1] - rows[0], rows[2] - rows[0]).rank() == 2,
            "two actual independent ratio coordinates")
    w, X, Y = sp.symbols("w X Y")
    a, b, c, d = 1-w, 1-w**8, 1-w**2, 1-w**9
    determinant = sp.factor(a*d-b*c)
    require(sp.expand(determinant + w*(1-w)*(1-w**7)) == 0, "rectangle determinant")
    require(sp.expand(a+b*X+c*Y+d*X*Y -
                      ((1+X)*(1+Y)-w*(1+w**7*X)*(1+w*Y))) == 0,
            "full rectangle polynomial")
    return dict(ids=ids, depths=[bl[i]["d"] for i in ids],
                coefficient_determinant=str(determinant), ratio_rank=2)


def native_relation_polynomials():
    """Retain the source variable in both disconnected native circuits."""
    X = sp.Symbol("X")
    out = []
    for n, cut, ids in [(2386, 36, (0,2,9,11)), (1934,70,(0,2,22,24))]:
        bl = blocks(n,cut)
        xs = orbit(n,cut)
        forms, A, C = {}, 1, 0
        times = {b["tau"] for b in bl}
        for t,x in enumerate(xs):
            require(A*n+C == 2**t*x, "full original affine source identity")
            if t in times:
                forms[t] = (A*X+C+2**t)/sp.Integer(2)**t
                require(forms[t].subs(X,n) == x+1, "original head form")
            if t < cut and x % 2:
                C, A = 3*C+2**t, 3*A
        i,j,k,ell = ids
        ts = [bl[q]["tau"] for q in ids]
        r = ts[0]+ts[3]-ts[1]-ts[2]
        raw = sp.together(forms[ts[0]]*forms[ts[3]] -
                          sp.Rational(3,2)**r*forms[ts[1]]*forms[ts[2]])
        num, den = sp.fraction(raw)
        content, primitive = sp.Poly(num,X).primitive()
        require(primitive.eval(n) == 0, "native exceptional root")
        roots = sp.solve(primitive.as_expr(), X)
        out.append(dict(source=n, cut=cut, heads=ids, times=ts, time_offset=r,
                        full_expression=str(sp.factor(raw)),
                        denominator=str(den), content=str(content),
                        primitive_coefficients=[int(v) for v in primitive.all_coeffs()],
                        primitive_factorization=str(sp.factor(primitive.as_expr())),
                        rational_roots=[str(v) for v in roots]))
    return out


def realize(parity):
    """Least 2-adic residue, updated in linear time in the word length."""
    n, x, odd_power = 0, 0, 1
    for t, bit in enumerate(parity):
        if (x & 1) != bit:
            n += 1 << t
            x += odd_power
        require((x & 1) == bit, "parity correction")
        if bit:
            x = (3*x+1)//2
            odd_power *= 3
        else:
            x //= 2
    xs = orbit(n, len(parity))
    require([x & 1 for x in xs[:-1]] == parity, "full actual replay")
    require(xs[-1] == x and 0 <= n < 2**len(parity), "least residue endpoint")
    return n


def ladder():
    out = []
    for g in (0, 1, 2):
        depths = [3]
        for _ in range(11):
            depths.append((5*depths[-1]+2*g+2)//3)
        previous = None
        for K in (2, 4, 6, 8, 10, 12):
            ds = depths[:K]
            par = [p for d in ds for p in ([1]*d+[0]*(g+1))]
            n = realize(par)
            xs = orbit(n, len(par))
            heads, t = [], 0
            for d in ds:
                require(dep(xs[t]+1) == d, "literal deep head")
                heads.append((t, (xs[t]+1) >> d))
                t += d+g+1
            contraction_product = F(1)
            for i in range(K-1):
                m, nxt = heads[i][1], heads[i+1][1]
                A, B, D = 3**ds[i], 2**(g+1)-1, 2**(ds[i+1]+g+1)
                require(D*nxt == A*m+B, "complete connector identity")
                require(2*(A+B) < D, "maximal ladder contraction")
                require(2*nxt < m, "integer head contraction")
                contraction_product *= F(D, A+B)
            require(heads[0][1] >= contraction_product, "source height bill")
            row = dict(gap=g, rungs=K, bits=len(par), source_bits=n.bit_length(),
                       first_odd_part_bits=heads[0][1].bit_length(),
                       endpoint_odd_part_bits=heads[-1][1].bit_length(),
                       source=str(n), depths=ds,
                       source_lower_log2=log2(contraction_product.numerator)-
                                         log2(contraction_product.denominator),
                       changed_from_previous=previous != n)
            out.append(row)
            previous = n
    return out


def periodic_quantifiers():
    out = []
    for N in (4, 8, 12, 16, 20, 24):
        actual = blocks(1, N)
        generic_source = 1 + 2**N
        generic = blocks(generic_source, N)
        require([b["d"] for b in actual] == [1]*(N//2), "native periodic tape")
        require([b["d"] for b in generic] == [1]*(N//2), "same tape lift")
        dp, cp = peel(actual)
        dg, cg = peel(generic)
        ms = [b["m"] for b in generic]
        private = sum(private_part(m, ms[:i]+ms[i+1:]) > 1 for i, m in enumerate(ms))
        out.append(dict(cut=N, fixed_source=1, fixed_peeling=len(dp),
                        changed_source=generic_source, changed_peeling=len(dg),
                        changed_private=private, blocks=len(generic)))
    return out


def private_drop():
    bl = blocks(27, 100)
    old = None
    drops = []
    for J in range(1, len(bl)+1):
        subset = bl[:J]
        ms = [b["m"] for b in subset]
        U = sum(private_part(m, ms[:i]+ms[i+1:]) > 1 for i, m in enumerate(ms))
        deleted, core = peel(subset)
        row = dict(J=J, cut=bl[J-1]["tau"]+bl[J-1]["L"], U=U, P=len(deleted))
        if old and (U < old["U"] or len(deleted) < old["P"]):
            drops.append(dict(before=old, after=row, inserted_mark=ms[-1]))
        old = row
    return drops


def hankel_identity():
    h = [2, -1, 3, 0, 1, -2, 1, 2, -3]
    f = [1, 2, -3, 5, 2, -1, 7, 4, 6]
    g = [sum(h[k]*f[t-k] for k in range(t+1)) for t in range(len(h))]
    for N in range(1, 6):
        H = lambda b: sp.Matrix(N, N, lambda i, j: b[i+j])
        T = lambda b: sp.Matrix(N, N, lambda i, j: b[i-j] if i >= j else 0)
        hc, gc = sp.Matrix(h[:N]), sp.Matrix(g[:N])
        D = T(h)*H(f)*T(h).T
        require(D == H(g)*T(h).T-H(h)*T(g).T+hc*gc.T, "filtered Hankel identity")
        require(D.det() == h[0]**(2*N)*H(f).det(), "Hankel determinant")
    return {"sizes": [1, 2, 3, 4, 5], "identity": True}


def countermodels():
    product = []
    pairs = []
    for r in range(1, 9):
        # Exact binary product, retaining time and every prime coordinate.
        Z = {(0,)+(0,)*r: 1}
        for j in range(r):
            new = dict(Z)
            for key, value in Z.items():
                nxt = list(key)
                nxt[0] += 2**j
                nxt[j+1] += 1
                new[tuple(nxt)] = value
            Z = new
        require(len(Z) == 2**r, "binary full product")
        require(sorted(k[0] for k in Z) == list(range(2**r)), "binary full time support")
        require(all(sum(k[j+1] != 0 for k in Z) == 2**(r-1) for j in range(r)),
                "binary prime multiplicity")
        product.append(dict(r=r, terms=len(Z), incidence=2**(r-1)))
        # Pair model: z_j and z_j^2, both complete time rows. Laurent
        # multiplication counts the conditional fourth moment exactly.
        heads = []
        for j in range(r):
            for e in (1, 2):
                v = [0]*r
                v[j] = e
                heads.append(tuple(v))
        sums = Counter(tuple(a+b for a,b in zip(v,u)) for v in heads for u in heads)
        fourth = sum(c*c for c in sums.values())
        require(fourth == 8*r*r-2*r, "pair model fourth moment")
        require(all(sum(v[j] != 0 for v in heads) == 2 for j in range(r)), "pair core")
        pairs.append(dict(r=r, heads=2*r, second=2*r, fourth=fourth,
                          core_size=2*r, peel=0, slice_degree=2, top_blocks=1))
    # A fixed ordinary prefix witnesses that private counts need not increase.
    # Formal consecutive-coprime chunks alone also have no private heads at
    # completed chunks: p,q,p^2,q^2. This is explicitly not a native orbit.
    primes = list(sp.primerange(5, 50))[:8]
    marks = []
    for i in range(0, 8, 2):
        p, q = primes[i:i+2]
        marks.extend([p,q,p*p,q*q])
    require(all(gcd(a,b) == 1 for a,b in zip(marks,marks[1:])), "chunk coprimality")
    require(all(private_part(m, marks[:i]+marks[i+1:]) == 1
                for i,m in enumerate(marks)), "chunk no private head")
    return dict(product=product, bounded_tail_unbounded_mass_pairs=pairs,
                coprime_chunk_marks=marks)


def pd_and_tolls():
    # Exact local toll screen, not an infinite recurrence theorem.
    for d in range(201):
        require((3**d+2**(d+1)) % 5 != 0, "lag-two 5 return")
    for d1 in range(41):
        for d2 in range(41):
            Q = 3**(d1+d2)+3**d2*2**(d1+1)+2**(d1+d2+2)
            require((Q % 5 == 0) == (d1 % 2 == 1 and d2 % 2 == 0),
                    "lag-three 5 return")
    checked, witnesses = 0, []
    for n in (27, 1934, 2386, 65535):
        xs = [n]
        while xs[-1] != 1:
            require(len(xs) < 10000, "finite orbit replay cap")
            x = xs[-1]
            xs.append(x//2 if x % 2 == 0 else (3*x+1)//2)
        end = len(xs)-1
        xs += [2, 1, 2, 1]
        ds = [dep(x+1) for x in xs]
        scores = [3*d-2*t for t,d in enumerate(ds)]
        best, pd = -10**9, set()
        for t in range(len(xs)-1, -1, -1):
            if scores[t] >= best:
                pd.add(t)
            best = max(best, scores[t])
        heads = [0]+[t for t in range(1,end) if xs[t-1] % 2 == 0]
        for r in heads:
            if r not in pd or ds[r] < 1:
                continue
            d = ds[r]
            inside = [u for u in range(r,r+d+1) if u in pd]
            j = max(inside)-r
            if j >= d:
                continue
            q = next(u for u in sorted(pd) if u > r+j)
            if q > end:
                continue
            require(q >= r+d+1 and xs[q-1] % 2 == 0, "next pd is a head")
            g, e = q-(r+d+1), d-j
            delta = scores[r+j]-scores[q]
            require(0 <= delta <= 4, "pd score loss")
            require(3*ds[q] == 5*e+2*g+2-delta, "exact pd recurrence")
            mr, mq = (xs[r]+1) >> d, (xs[q]+1) >> ds[q]
            require(2**(ds[q]+g+1)*mq <= 3**g*(3**d*mr+1),
                    "complete actual connector growth bound")
            require(3*(ds[q]+g+1) == 5*(e+g)+5-delta,
                    "paid pd contraction exponent")
            checked += 1
            if n == 2386 and r in (3,27):
                witnesses.append(dict(source=n, r=r, q=q, d=d, j=j, e=e,
                                      g=g, next_depth=ds[q], score_loss=delta,
                                      odd_part=mr, next_odd_part=mq))
    return dict(lag_two_depths=201, lag_three_pairs=41**2,
                pd_transitions=checked, witnesses=witnesses)


def controls():
    out = []
    for n, a, c, p in [(1, 3, 1, 2), (5, 3, -1, 3),
                         (17, 3, -1, 11), (13, 5, 1, 7), (17, 5, 1, 7)]:
        xs = [n]
        for _ in range(3*p):
            x = xs[-1]
            xs.append(x//2 if x % 2 == 0 else (a*x+c)//2)
        require(xs[p] == n and n not in xs[1:p], "state period")
        energies = []
        for N in (p, 2*p, 3*p):
            product = Counter()
            for t, x in enumerate(xs[:N]):
                v = (a-2)*x+c
                product[t, v] += 1
                product[t+p, v] -= 1
            E = 2 + sum(v*v for v in product.values())
            require(E == 2+2*p, "complete periodic energy")
            energies.append(E)
        out.append(dict(source=n, a=a, c=c, period=p, energies=energies))
    return out
