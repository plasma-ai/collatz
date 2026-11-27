"""Complete polynomial cross sections and exact integral contact coordinates."""
from math import gcd, lcm
from common import (fmpq, fmpq_poly, fmpz_mat, require, contact, contacts,
                    combine, rows, image, price, source, same_lattice, kernel)
from boundary import bezout_boundary, prefix, data

Z = fmpq_poly([0, 1])


def divide(P, Q):
    out, rem = divmod(P, Q)
    require(not rem, 'exact full polynomial quotient')
    return out


def determinant(U, V):
    return U[0]*V[1]-U[1]*V[0]


def grade(U):
    return max(U[0].degree(), U[1].degree()+1)


def norm(U):
    return sum(abs(c) for P in U for c in P)


def describe(U):
    cs = [c for P in U for c in P]
    den = lcm(*(int(c.denominator) for c in cs))
    g = gcd(*(int(c*den) for c in cs))
    return dict(degrees=[P.degree() for P in U], denominator_bits=den.bit_length(),
                primitive_norm_bits=(sum(abs(int(c*den)) for c in cs)//g).bit_length(),
                polynomials=[[str(c) for c in P] for P in U])


def shifted_reduce(U, V):
    """Unimodular Q[z] row reduction, retaining the exact transformation."""
    bs = [U, V]
    trans = [(fmpq_poly([1]),fmpq_poly([])),(fmpq_poly([]),fmpq_poly([1]))]
    steps = []
    def lead(W):
        ds = [W[0].degree(), W[1].degree()+1]
        pos = int(ds[1] >= ds[0])
        return ds[pos],pos
    while lead(bs[0])[1] == lead(bs[1])[1]:
        order = sorted(range(2), key=lambda i:lead(bs[i])[0])
        lo, hi = order
        dl,p = lead(bs[lo]); dh,_ = lead(bs[hi])
        factor = bs[hi][p].leading_coefficient()/bs[lo][p].leading_coefficient()*Z**(dh-dl)
        bs[hi] = tuple(bs[hi][j]-factor*bs[lo][j] for j in range(2))
        trans[hi] = tuple(trans[hi][j]-factor*trans[lo][j] for j in range(2))
        steps.append(dict(reduced=hi, grade=grade(bs[hi]), factor=[str(c) for c in factor]))
    for W,(a,b) in zip(bs,trans):
        require(W == tuple(a*U[j]+b*V[j] for j in range(2)), 'full reduced basis reconstruction')
    require(determinant(*trans) == 1, 'unimodular polynomial basis transformation')
    return bs, trans, steps


def cross_lattice(base,V,old,m,n):
    """Construct the full integral contact lattice in short cross coordinates.

    Every integral output has an integral cross P.  Grade constraints are
    exact linear equations in P; integrality of the rational section gives
    congruences.  No scalar-denominator multiples are imposed on P globally.
    """
    q,r=base
    require(n < grade(old), 'cross section injective below the full old grade')
    cap=max(q.degree()+n-1,r.degree()+n)-m
    lead=1 if old[1].degree()+1 >= old[0].degree() else 0
    section=[]
    for j in range(cap+1):
        U=tuple(-Z**j*p for p in V)
        multiple=divmod(U[lead],old[lead])[0]
        U=tuple(U[k]-multiple*old[k] for k in range(2))
        require(determinant(base,U) == Z**(m+j), 'canonical cross section')
        section.append(U)
    constraints=[]
    for k in range(2):
        for degree in range(n+1-k,max(U[k].degree() for U in section)+1):
            row=[U[k][degree] for U in section]
            den=lcm(*(int(c.denominator) for c in row))
            constraints.append([int(c*den) for c in row])
    lattice=kernel(constraints,cap+1)
    grade_rank=len(lattice)
    den=lcm(*(int(c.denominator) for U in section for P in U for c in P))
    modular_rows=[]
    for k in range(2):
        for degree in range(n+1-k):
            row=[U[k][degree] for U in section]
            modulus=lcm(*(int(c.denominator) for c in row))
            if modulus == 1:
                continue
            rr=[int(c*modulus) for c in row]
            restricted=[sum(x*y for x,y in zip(rr,b)) for b in lattice]
            if all(x % modulus == 0 for x in restricted):
                continue
            modker=kernel([[*restricted,-modulus]],len(lattice)+1)
            updated=[[sum(v[i]*lattice[i][j] for i in range(len(lattice)))
                      for j in range(cap+1)] for v in modker]
            HH=fmpz_mat(updated).hnf()
            lattice=[[int(HH[i,j]) for j in range(HH.ncols())]
                     for i in range(HH.nrows()) if any(HH[i,j] for j in range(HH.ncols()))]
            require(len(lattice)==grade_rank, 'congruences preserve rational cross rank')
            modular_rows.append(dict(component=k,degree=degree,modulus=str(modulus)))
    basis=[combine(p,section) for p in lattice]
    for U,p in zip(basis,lattice):
        require(grade(U)<=n and all(c.denominator==1 for Q in U for c in Q),
                'cross section full integral grade')
        require(determinant(base,U) == Z**m*fmpq_poly(p), 'integral cross coordinates retained')
    return basis,lattice,dict(cross_cap=cap,grade_rank=grade_rank,grade_rows=len(constraints),
                              denominator_bits=den.bit_length(),modular_rows=modular_rows)



def run():
    records = []
    for rec in data('selected_boundaries.json')['wide']:
        d, n, N = (rec['depths'][0], rec['n'], rec['N'])
        F = fmpq_poly(rec['source_coefficients'])
        A = fmpq_poly([F[i] for i in range(d, 2 * d)])
        B = fmpq_poly([F[i] for i in range(2 * d, 3 * d)])
        q, r = (A - B * Z ** d, A + (A * A - B) * Z ** d)
        base = (q, r)
        require(q.gcd(r) == 1, 'coprime entire old pair')
        residual = q * F - r
        m = next((i for i, c in enumerate(residual) if c))
        ell = N - m
        require(ell >= 0, 'contact order beyond old residual')
        explicit, info = bezout_boundary(F, d, N)
        scale = divide(-determinant(base, explicit), Z ** m)
        require(scale.degree() == 0 and scale[0] != 0, 'monomial cross scalar')
        V = tuple((P / scale[0] for P in explicit))
        old = tuple((Z ** ell * P for P in base))
        require(determinant(base, V) == -Z ** m and determinant(old, V) == -Z ** N, 'full rational contact module determinant')
        bs = [(fmpq_poly(v), fmpq_poly((fmpq_poly(v) * F).coeffs()[:n])) for v in rec['basis_Q']]
        same_lattice(bs, contacts(F, n, N), n)
        coords = []
        for U in bs:
            P = divide(determinant(base, U), Z ** m)
            K = divide(U[0] + P * V[0], Z ** ell * q)
            require(U == tuple((-P * V[j] + K * old[j] for j in range(2))), 'entire cross-family coordinates')
            coords.append((P, K))
        reduced, trans, steps = shifted_reduce(old, V)
        require(sum((grade(U) for U in reduced)) == N + 1, 'predictable-degree complete basis')
        cross_basis, cross_rows, cross_info = cross_lattice(base, V, old, m, n)
        same_lattice(cross_basis, bs, n)
        maxcap = cross_info['cross_cap']
        expected_cross = [[int(P[j]) for j in range(maxcap + 1)] for P, K in coords]
        require(fmpz_mat(cross_rows).hnf() == fmpz_mat(expected_cross).hnf(), 'complete integral cross lattice equals direct contact cross image')
        a, E = (rec['a'], rec['E'])
        start, local = (int(rec['start']), int(rec['localstart']))
        HH, obs = prefix(start, local, a, E, n, N, bs)
        cand = []
        for sel in rec['selection']['selected']:
            ts = sel['coefficients']
            U = combine(ts, bs)
            P, K = combine(ts, coords)
            require(U == tuple((-P * V[j] + K * old[j] for j in range(2))), 'retained selection reconstructed from full cross')
            O = combine(ts, obs)
            measured = price(O, a + n, start + 1)
            require(measured['margin'] == sel['margin'] and measured['image_content'] == int(sel['image_content']), 'same exact image content and actual price')
            term1 = tuple((-P * x for x in V))
            term2 = tuple((K * x for x in old))
            termgrade = max(grade(term1), grade(term2))
            canceled_degrees = [i for i in range(n + 1, termgrade + 1) if term1[0][i] or term2[0][i] or term1[1][i - 1] or term2[1][i - 1]]
            cand.append(dict(r=sel['r'], j=sel['j'], s=sel['s'], actual_margin=sel['margin'], guaranteed_margin=sel['guaranteed_margin'], coordinates=describe((P, K)), local_norm_bits=int(norm(U)).bit_length(), original_norm_bits=int(norm(O)).bit_length(), term_grade=termgrade, canceled_grades=canceled_degrees, triangle_over_exact=str((norm(term1) + norm(term2)) / norm(U)), Q=[int(c) for c in U[0]], R=[int(c) for c in U[1]], image=[str(x) for x in image(O, a + n)], measured=measured))
        item = dict(d=d, n=n, N=N, m=m, ell=ell, rank=len(bs), old_grade=grade(old), explicit_grade=grade(V), reduced_grades=[grade(U) for U in reduced], reduced_descriptions=[describe(U) for U in reduced], reductions=steps, coordinate_basis=[describe(U) for U in coords], selected=cand, cross_lattice=cross_info, cross_basis=cross_rows)
        records.append(item)
    require([(r['d'], r['cross_lattice']['cross_cap'] + 1, r['cross_lattice']['grade_rank'], len(r['cross_lattice']['modular_rows']), r['cross_lattice']['denominator_bits']) for r in records] == [(10, 4, 4, 7, 34), (16, 6, 4, 6, 72), (24, 7, 4, 9, 116)], 'complete short cross-coordinate table')
    require([(r['reduced_grades'], [d['primitive_norm_bits'] for d in r['reduced_descriptions']])
             for r in records] == [([22,22],[41,49]),([34,34],[94,97]),([49,49],[155,169])],
            'rational degree reduction retains the stated complete primitive norms')
    require([(r['selected'][-1]['coordinates']['degrees'], r['selected'][-1]['term_grade'],
              r['selected'][-1]['original_norm_bits'], r['selected'][-1]['actual_margin'],
              r['selected'][-1]['guaranteed_margin']) for r in records]
            == [([3,2],26,36,37,9),([5,4],42,52,39,9),([6,5],59,73,39,7)],
            'complete maximal-prefix selections and all excess grade cancellations')
    return records
