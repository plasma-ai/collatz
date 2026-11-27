"""Cofinal recursive sublattice with proved odd index; exact finite first test.

The recursive generation is not asserted to give the full two-primary lattice.
Short-vector observations are finite, not a proof of a cofinal supplier.
"""

import itertools
import json
from math import gcd

from flint import fmpq_poly, fmpz_poly

from . import nonperiodic_content as core
from . import odd_entry_lattice as odd


BASES = {}

def complete_rows(S,E,Z,n):
    rows, signatures = [], set()
    for perm in itertools.permutations(range(n)):
        signature = tuple(sorted(i+perm[i] for i in range(n)))
        if signature in signatures:
            continue
        signatures.add(signature)
        q = odd.term(S,E,Z,n,perm)
        rows.append([int(q[k]) for k in range(n+1)])
    return rows


def run():
    beta = core.build_beta(200)
    _,_,S,T,E = core.coordinates(beta)
    previous = {}
    reports = []
    for n in range(2,15):
        Z = [j*(j-1)//2 for j in range(2*n-1)]
        rows = []
        if n <= 5:
            rows = complete_rows(S,E,Z,n)
        else:
            a = fmpz_poly([E[2*n-2],3**S[2*n-2]])*2**(n*(n-1)//2)
            b = fmpz_poly([E[2*n-3],3**S[2*n-3]])**2*2**(n*(n-2))
            for order,factor in ((n-1,a),(n-2,b)):
                for row in odd.nonzero_rows(previous[order]):
                    q = fmpz_poly(row)*factor
                    rows.append([int(q[k]) for k in range(n+1)])
            witnesses = [tuple(list(range(1,n))+[0])]
            witnesses += [tuple(list(reversed(range(k)))+list(range(k,n)))
                          for k in range(1,n+1)]
            witnesses += [tuple(list(reversed(range(k)))+list(reversed(range(k,n))))
                          for k in range(1,n)]
            for perm in witnesses:
                q = odd.term(S,E,Z,n,perm)
                rows.append([int(q[k]) for k in range(n+1)])
        matrix = odd.basis(rows,n+1)
        previous[n] = matrix
        BASES[n] = matrix
        if n >= 3:
            core.ck(matrix.nrows() == n+1,'recursive family full rank')
        det = abs(int(matrix.det())) if matrix.nrows() == n+1 else None
        if det:
            a2, b3 = core.vp(det,2), core.vp(det,3)
            remainder = det//(2**a2*3**b3)
            core.ck(b3 == sum(k*S[k-1] for k in range(1,n+1)),
                    'recursive family exact three-primary index')
            if n >= 4:
                core.ck(remainder == 1,'recursive family has no other odd index')
            if n <= 5:
                full_a2 = a2
            elif n <= 7:
                full_matrix = odd.basis(complete_rows(S,E,Z,n),n+1)
                full_a2 = core.vp(abs(int(full_matrix.det())),2)
                core.ck(a2 >= full_a2,'sublattice two-primary index is no smaller')
            else:
                full_a2 = None
        else:
            a2 = b3 = remainder = full_a2 = None
        reduced, trans = matrix.lll(transform=True)
        core.ck(trans*matrix == reduced and abs(int(trans.det())) == 1,
                'recursive lattice exact reduction')
        vectors = odd.nonzero_rows(reduced)
        vectors.sort(key=lambda row:sum(abs(c) for c in row))
        V = n*T[n-1]
        J = odd.sharp_first_jet(T,Z,n)
        precision = V+200
        rho = core.seed_mod(S,T,precision)
        roots, prefix, stats, certificates = set(range(3)),None,[],[]
        for i,row in enumerate(vectors):
            val = core.evaluate(row,rho,1 << precision)
            core.ck(not val or core.vp(val,2) >= V,'recursive lattice value divisibility')
            dval = core.evaluate([j*row[j] for j in range(1,n+1)],rho,1 << precision)
            core.ck(not dval or core.vp(dval,2) >= J,'recursive sharp first-jet divisibility')
            content = gcd(*row)
            primitive = [x//content for x in row]
            certificates.append([str(x) for x in primitive])
            a = core.vp(content,2)
            b = core.vp(content,3)
            norm = sum(abs(x) for x in primitive)
            rootset = {r for r in range(3) if sum(c*r**j for j,c in enumerate(primitive)) % 3 == 0}
            roots &= rootset
            if prefix is None and not roots:
                prefix = i+1
            if b < 2*S[1]:
                core.ck(all(c%3 == 0 for c in primitive[2:]),'recursive affine reduction')
            stats.append(dict(H=norm.bit_length(),V=V-a,margin=V-a-norm.bit_length(),
                              content_v3=b,rootset=sorted(rootset),degree=fmpq_poly(primitive).degree(),
                              first_jet_margin=J-a-norm.bit_length()))
        limit = prefix or len(stats)
        report = dict(n=n,rows_supplied=len(rows),rank=matrix.nrows(),V=V,
                      v2_index=a2,v3_index=b3,other_odd=str(remainder),
                      extra_two_index=None if full_a2 is None else a2-full_a2,
                      first_residue_escape_prefix=prefix,
                      escape_margin=min(s['margin'] for s in stats[:limit]),
                      first_vectors=stats[:max(2,limit)],
                      certificate_polynomials=certificates[:limit])
        reports.append(report)
        print(json.dumps({k:v for k,v in report.items() if k != 'certificate_polynomials'}),flush=True)
    return dict(checks=core.CHECKS, results=reports)
