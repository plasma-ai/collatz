"""Exact first test of odd entry multipliers and the permutation-term lattice.

Author evidence only. No finite compatible residue is an integer realizer.
All polynomial and lattice assertions use exact arithmetic, including under -O.
"""

import itertools
import json
from math import comb, gcd

from flint import fmpq_mat, fmpq_poly, fmpz_mat, fmpz_poly

from . import nonperiodic_content as core
from . import universal_weighted_clock as universal


BASES = {}

def nonzero_rows(matrix):
    return [[int(matrix[i, j]) for j in range(matrix.ncols())]
            for i in range(matrix.nrows())
            if any(matrix[i, j] for j in range(matrix.ncols()))]


def basis(rows, width):
    current = []
    for first in range(0, len(rows), 24):
        matrix = fmpz_mat(current + rows[first:first+24])
        hnf, trans = matrix.hnf(transform=True)
        core.ck(trans*matrix == hnf and abs(int(trans.det())) == 1,
                'exact unimodular Hermite step')
        current = nonzero_rows(hnf)
        core.ck(len(current) <= width, 'Hermite rank bound')
    return fmpz_mat(current)


def term(S, E, Z, n, perm, multiplier=3):
    shift = sum(Z[i+perm[i]] for i in range(n))-n*Z[n-1]
    core.ck(shift >= 0, 'convex coefficient clock clears every term')
    poly = fmpz_poly(1)
    for i in range(n):
        j = i+perm[i]
        poly *= fmpz_poly([E[j], multiplier**S[j]])
    return poly*2**shift


def det_poly(S, E, Z, n, weights, multiplier=3):
    aa = fmpq_mat([[weights[i][j]*2**Z[i+j]*multiplier**S[i+j]
                    for j in range(n)] for i in range(n)])
    bb = fmpq_mat([[weights[i][j]*2**Z[i+j]*E[i+j]
                    for j in range(n)] for i in range(n)])
    da = aa.det()
    core.ck(da != 0, 'odd entry multipliers retain leading nonvanishing')
    poly = (-aa.solve(bb)).charpoly()*da/2**(n*Z[n-1])
    core.ck(all(c.denominator == 1 for c in poly), 'normalized integral polynomial')
    result = fmpz_poly([int(c) for c in poly])
    core.ck(core.vp(gcd(*[int(c) for c in result]), 2) == 0,
            'normalized odd coefficient content')
    for value in (0, 1, -1):
        core.ck(result(value)*2**(n*Z[n-1]) == (aa*value+bb).det(),
                'independent determinant evaluation')
    return result


def permutation_sign(perm):
    inversions = sum(perm[i] > perm[j] for i in range(len(perm))
                     for j in range(i+1, len(perm)))
    return (-1)**inversions


def test_differences(S, T, E, Z, n, rho, precision):
    reverse = tuple(reversed(range(n)))
    identity = tuple(range(n))
    selected = [reverse, identity]
    if n % 2:
        swap = list(identity)
        k = (n-1)//2
        swap[k], swap[k+1] = swap[k+1], swap[k]
        selected.append(tuple(swap))
    allgcd = fmpq_poly(0)
    V = n*T[n-1]
    J = sharp_first_jet(T, Z, n)
    for perm in selected:
        difference = fmpz_poly(0)
        for bits in itertools.product((0, 1), repeat=n):
            weights = [[1]*n for _ in range(n)]
            for i, bit in enumerate(bits):
                weights[i][perm[i]] = 1+2*bit
            poly = det_poly(S, E, Z, n, weights)
            val = core.evaluate(poly, rho, 1 << precision)
            core.ck(val != 0 and core.vp(val, 2) == V,
                    'odd multiplier determinant exact value precision')
            deriv = [j*int(poly[j]) for j in range(1, n+1)]
            val = core.evaluate(deriv, rho, 1 << precision)
            core.ck(not val or core.vp(val, 2) >= J,
                    'sharp original-prefix first jet bound')
            difference += (-1)**(n-sum(bits))*poly
        target = permutation_sign(perm)*2**n*term(S, E, Z, n, perm)
        core.ck(difference == target, 'finite difference isolates one permutation')
        allgcd = allgcd.gcd(fmpq_poly(difference))
    core.ck(allgcd.degree() == 0, 'three specified permutation products have no common root')


def sharp_first_jet(T, Z, n):
    W = [t+z for t,z in zip(T,Z)]
    m = n-1
    costs = []
    for s in range(2*n-1):
        k = abs(s-m)
        other = m if not k else m-(1 if s > m else -1)
        costs.append(Z[s]+(m-k)*W[m]+k*W[other]-n*Z[m])
    return min(costs)


def test_lattice(S, T, E, n):
    Z = [j*(j-1)//2 for j in range(2*n-1)]
    W = [Z[j]+T[j] for j in range(2*n-1)]
    core.ck(all(W[j+1]-2*W[j]+W[j-1] > 0 for j in range(1,2*n-2)),
            'evaluation clock convex')
    rows, signatures = [], set()
    for perm in itertools.permutations(range(n)):
        signature = tuple(sorted(i+perm[i] for i in range(n)))
        if signature in signatures:
            continue
        signatures.add(signature)
        poly = term(S, E, Z, n, perm)
        rows.append([int(poly[j]) for j in range(n+1)])
    matrix = basis(rows, n+1)
    BASES[n] = matrix
    reduced, trans = matrix.lll(transform=True)
    core.ck(trans*matrix == reduced and abs(int(trans.det())) == 1,
            'exact lattice reduction transform')
    vectors = nonzero_rows(reduced)
    vectors.sort(key=lambda row: sum(abs(x) for x in row))
    V = n*T[n-1]
    precision = V+400
    rho = core.seed_mod(S,T,precision)
    J = sharp_first_jet(T,Z,n)
    pgcd, primitives, stats = fmpq_poly(0), [], []
    residue_roots = set(range(3))
    escape_prefix = None
    for row in vectors:
        val = core.evaluate(row,rho,1 << precision)
        core.ck(not val or core.vp(val,2) >= V, 'term lattice value divisibility')
        deriv = [j*row[j] for j in range(1,n+1)]
        dval = core.evaluate(deriv,rho,1 << precision)
        core.ck(not dval or core.vp(dval,2) >= J, 'term lattice sharp jet divisibility')
        content = gcd(*row)
        primitive = [c//content for c in row]
        loss = core.vp(content,2)
        lower = V-loss
        H = sum(abs(c) for c in primitive).bit_length()
        p = fmpq_poly(primitive)
        primitives.append(p)
        pgcd = pgcd.gcd(p)
        c3 = core.vp(content,3)
        roots = {a for a in range(3) if sum(c*a**j for j,c in enumerate(primitive)) % 3 == 0}
        residue_roots &= roots
        if escape_prefix is None and not residue_roots:
            escape_prefix = len(primitives)
        if c3 < 2*S[1]:
            core.ck(all(c % 3 == 0 for c in primitive[2:]),
                    'short primitive reduction is affine modulo three')
            core.ck(not (primitive[0] % 3 == primitive[1] % 3 == 0),
                    'affine reduction is nonzero')
            for a in range(3):
                value = sum(c*a**j for j,c in enumerate(primitive)) % 3
                derivative = sum(j*primitive[j]*a**(j-1) for j in range(1,n+1)) % 3
                core.ck(value or derivative, 'local first-jet escape at every integer residue')
        stats.append(dict(H=H, V_bound=lower, V_exact=None if not val else core.vp(val,2)-loss,
                          sharp_jet_bound=J-loss, margin=lower-H,
                          degree=p.degree(), content_bits=content.bit_length(),
                          content_v3=c3, affine_mod_three=c3 < 2*S[1],
                          mod_three=[c%3 for c in primitive],residue_roots=sorted(roots)))
    core.ck(pgcd.degree() == 0, 'whole finite term lattice root escape')
    pair = primitives[0].gcd(primitives[1])
    det = abs(int(matrix.det())) if matrix.nrows() == n+1 else None
    if det:
        v2, v3 = core.vp(det,2), core.vp(det,3)
        residue = det//(2**v2*3**v3)
        expected_v3 = sum(k*S[k-1] for k in range(1,n+1))
        core.ck(v3 == expected_v3, 'all-order three-primary covolume formula')
        witnesses = [tuple(list(range(1,n))+[0])]
        witnesses += [tuple(list(reversed(range(k)))+list(range(k,n)))
                      for k in range(1,n+1)]
        normalized = []
        for row_number, perm in enumerate(witnesses):
            q = term(S,E,Z,n,perm)
            row = []
            for k in range(n+1):
                factor = 1 if not k else 3**(k*S[k-1])
                core.ck(int(q[k]) % factor == 0, 'three-primary column divisibility')
                row.append((int(q[k])//factor) % 3)
            core.ck(row[row_number] != 0 and not any(row[row_number+1:]),
                    'explicit triangular unit certificate at three')
            normalized.append(row)
        core.ck(int(fmpz_mat(normalized).det()) % 3 != 0,
                'three-primary determinant attained')
        if n >= 4:
            core.ck(residue == 1, 'finite base/induction diagnostic for other odd primes')
    else:
        v2 = v3 = residue = None
    if n <= 4:
        test_differences(S,T,E,Z,n,rho,precision)
    return dict(n=n, unique_terms=len(rows), rank=matrix.nrows(), V=V,
                old_jet_bound=V-T[2*n-2], sharp_jet_bound=J,
                determinant_bits=None if det is None else det.bit_length(),
                determinant_v2=v2, determinant_v3=v3,
                determinant_other_odd=str(residue),
                two_short_gcd_degree=pair.degree(), vectors=stats,
                first_mod_three_escape_prefix=escape_prefix,
                certificate_polynomials=[[str(int(c)) for c in p]
                                         for p in primitives[:escape_prefix or len(primitives)]],
                base_hnf=nonzero_rows(matrix) if n in (4,5) else None)


def sharp_jet_first_test():
    reports = []
    for family, depths, gaps in (
            ('irregular', [3+(7*j*j+5*j)%17 for j in range(15)], [1+j%4 for j in range(14)]),
            ('shallow', [10+j//4 if j%4 == 0 else 1 for j in range(15)], [1]*14),
            ('seed_seven', [3]+[1]*14, [1,2,3]+[1]*11)):
        S,T,E = universal.make_data(depths,gaps)
        for n in (2,3,4,5,6):
            R = 1+max(0,max(T[j+1]-2*T[j]+T[j-1] for j in range(1,2*n-2)))//2
            W = [R*j*j for j in range(2*n-1)]
            Z = [W[j]-T[j] for j in range(2*n-1)]
            explicit = sharp_first_jet(T,Z,n)
            brute = min(sum(W[i+perm[i]] for i in range(n))-T[row+perm[row]]
                        -n*Z[n-1] for perm in itertools.permutations(range(n))
                        for row in range(n))
            core.ck(explicit == brute, 'sharp jet equals exact marked assignment minimum')
            core.ck(explicit >= n*T[n-1]-T[2*n-2], 'sharp jet improves old uniform loss')
            reports.append(dict(family=family,n=n,sharp=explicit,old=n*T[n-1]-T[2*n-2]))
    return reports


def short_control_lattice(p,eta,d,g,n):
    S = [d*j for j in range(2*n-1)]
    T = [(d+g)*j for j in range(2*n-1)]
    E = [0]
    for j in range(2*n-2):
        E.append(p**d*E[-1]+eta*(2**g-1)*2**T[j])
    Z = [j*(j-1)//2 for j in range(2*n-1)]
    rows, signatures = [], set()
    for perm in itertools.permutations(range(n)):
        signature = tuple(sorted(i+perm[i] for i in range(n)))
        if signature in signatures:
            continue
        signatures.add(signature)
        poly = term(S,E,Z,n,perm,p)
        rows.append([int(poly[j]) for j in range(n+1)])
    matrix = basis(rows,n+1)
    reduced, trans = matrix.lll(transform=True)
    core.ck(trans*matrix == reduced and abs(int(trans.det())) == 1,
            'cyclic term lattice reduction exact')
    vectors = nonzero_rows(reduced)
    vectors.sort(key=lambda row:sum(abs(c) for c in row))
    short, fullgcd, stats = [], fmpq_poly(0), []
    for row in vectors:
        content = gcd(*row)
        cs = [c//content for c in row]
        poly = fmpq_poly(cs)
        fullgcd = fullgcd.gcd(poly)
        V = n*T[n-1]-core.vp(content,2)
        norm = sum(abs(c) for c in cs)
        value = int(poly(1))
        core.ck(value == 0 or core.vp(value,2) >= V,
                'original control bank retains divisibility')
        if norm < 2**V:
            core.ck(value == 0, 'every genuinely short control vector has root one')
            short.append(poly)
        stats.append(dict(H=norm.bit_length(),V=V,degree=poly.degree(),at_bank=value))
    core.ck(fullgcd.degree() == 0, 'full control family has no common polynomial factor')
    shortgcd = fmpq_poly(0)
    for poly in short:
        shortgcd = shortgcd.gcd(poly)
    if short:
        core.ck(shortgcd(1) == 0, 'short family root obstruction survives full-family gcd one')
    return dict(multiplier=p,eta=eta,n=n,rank=matrix.nrows(),
                full_gcd_degree=fullgcd.degree(),short_count=len(short),
                short_gcd_degree=None if not short else shortgcd.degree(),vectors=stats)


def controls():
    reports = []
    for p,eta,d,g in ((3,1,1,1),(3,-1,2,1),(5,1,2,3)):
        for n in (2,3,4):
            S = [d*j for j in range(2*n-1)]
            T = [(d+g)*j for j in range(2*n-1)]
            E = [0]
            for j in range(2*n-2):
                E.append(p**d*E[-1]+eta*(2**g-1)*2**T[j])
            Z = [j*(j-1)//2 for j in range(2*n-1)]
            weights = [[1+2*((i+2*j)%2) for j in range(n)] for i in range(n)]
            poly = det_poly(S,E,Z,n,weights,p)
            val = int(poly(1))
            V = n*T[n-1]
            core.ck(val != 0 and core.vp(val,2) == V,'cyclic actual integer value')
            core.ck(abs(val) <= sum(abs(c) for c in poly),'cyclic integer ceiling retained')
            reports.append(dict(multiplier=p,eta=eta,n=n,V=V,H=sum(abs(c) for c in poly).bit_length()))
    return reports


def run():
    beta = core.build_beta(150)
    _,_,S,T,E = core.coordinates(beta)
    results = []
    for n in range(2,8):
        result = test_lattice(S,T,E,n)
        results.append(result)
        print(json.dumps({k:v for k,v in result.items() if k != 'certificate_polynomials'}),flush=True)
    control_rows = controls()
    short_controls = [short_control_lattice(p,eta,d,g,n)
                      for p,eta,d,g in ((3,1,1,1),(3,-1,2,1),(5,1,2,3))
                      for n in (3,4,5)]
    sharp_tests = sharp_jet_first_test()
    core.controls()
    return (
        dict(checks=core.CHECKS,results=results,controls=control_rows,
             short_control_lattices=short_controls,sharp_jet_assignments=sharp_tests,
             initial_depths=[S[j+1]-S[j] for j in range(9)]))
