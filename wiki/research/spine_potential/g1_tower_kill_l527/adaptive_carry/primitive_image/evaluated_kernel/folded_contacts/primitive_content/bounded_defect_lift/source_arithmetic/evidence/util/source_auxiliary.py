"""Exact Hermite-Pade auxiliaries in the complete single source.

This is a finite construction test, not a uniform zero or height theorem.
Every specialized polynomial includes the original prefix and is priced
after its least denominator and full coefficient gcd.
"""

from __future__ import annotations

from source_checks import require

import math
from pathlib import Path
import sys

ROOT = next(p for p in Path(__file__).resolve().parents if (p / 'pyproject.toml').is_file())

import stride_hankel as sh
from flint import fmpq_mat, fmpq_poly as Poly

Q = sh.Q


def terms(count):
    E = 0
    answer = []
    for k in range(count):
        E += sh.csk.tm(k)
        answer.append(sh.csk.R**E * sh.csk.q**(k*(k-1)//2)
                      * sum(c*z**k for c,z in zip(sh.csk.cs,sh.csk.zs)))
    return answer


def nullspace(rows):
    mat, rank = fmpq_mat(rows).rref()
    ncols = len(rows[0])
    pivots = []
    for i in range(rank):
        pivots.append(next(j for j in range(ncols) if mat[i,j]))
    free = [j for j in range(ncols) if j not in pivots]
    result = []
    for j in free:
        v = [Q(0)]*ncols
        v[j] = Q(1)
        for i,p in enumerate(pivots):
            v[p] = -mat[i,j]
        require(all((sum((a * b for a, b in zip(row, v))) == 0 for row in rows)), 'all((sum((a * b for a, b in zip(row, v))) == 0 for row in rows))')
        result.append(v)
    return rank, result


def positive_root_count(poly):
    """Sturm count on (0,infinity), with signs taken at 0 from the right."""
    sequence=[poly,poly.derivative()]
    while sequence[-1]:
        nxt=-(sequence[-2]%sequence[-1])
        if not nxt:
            break
        sequence.append(nxt)
    sequence=[p for p in sequence if p]
    def sign(x):
        return 1 if x>0 else -1
    def variations(signs):
        return sum(a!=b for a,b in zip(signs,signs[1:]))
    low=[sign(next(v for v in p if v)) for p in sequence]
    high=[sign(p[p.degree()]) for p in sequence]
    return variations(low)-variations(high)


def integer_root_obstruction(poly):
    for prime in (3,5,7,11,13,17,19,23,29,31,37,41,43):
        if all(sa_value != 0 for sa_value in
               (sh.evalmod(poly,r,prime) for r in range(prime))):
            return prime
    return None


def construct(degree, zdegree, block=1, cut=0, slope=0):
    profile=[zdegree+slope*(degree-i) for i in range(degree+1)]
    columns = [(i,j) for i in range(degree+1) for j in range(profile[i]+1)]
    demand = len(columns)-1
    check_to = demand + 12
    original_terms=terms(cut+block*(check_to+1))
    ff=[sum(original_terms[cut+block*j:cut+block*(j+1)]) for j in range(check_to+1)]
    ff0 = sum(original_terms[:cut])+ff[0]
    ff[0] = Q(0)
    T = Poly(ff)
    powers = [Poly([1])]
    for i in range(degree):
        powers.append((powers[-1]*T).truncate(check_to+1))
    rows = [[powers[i][n-j] if n >= j else Q(0) for i,j in columns]
            for n in range(demand)]
    rank, basis = nullspace(rows)
    out=[]
    for bindex,vec in enumerate(basis):
        remainder = sum((Poly([Q(0)]*j+[a])*powers[i]
                         for a,(i,j) in zip(vec,columns)),Poly([]))
        require(all((remainder[n] == 0 for n in range(demand))), 'all((remainder[n] == 0 for n in range(demand)))')
        first = next((n for n in range(demand,check_to+1) if remainder[n]),None)
        specialized = Poly([sum(vec[l] for l,(i,j) in enumerate(columns) if i==e)
                            for e in range(degree+1)])
        if not specialized:
            out.append(dict(degree=degree,zdegree=zdegree,block=block,cut=cut,slope=slope,profile=profile,rank=rank,basis_index=bindex,
                            status='specialization is the zero polynomial'))
            continue
        # T(1) = Phi-f_0, with xi = -(35+16*r^7*Phi)/27.
        C=16*sh.csk.C7
        original = specialized(Poly([-Q(35)/C-ff0,-Q(27)/C]))
        pp,den,gcd=sh.primitive(original)
        coefficients=[int(v) for v in pp]
        if coefficients[-1] < 0:
            coefficients=[-v for v in coefficients]
            pp=-pp
        require(math.gcd(*coefficients) == 1, 'math.gcd(*coefficients) == 1')
        norm=sum(abs(v) for v in coefficients)
        # Adaptive certification avoids reconstructing a million unnecessary
        # parity bits when the actual primitive value has only thousands.
        bits=max(8192,2*norm.bit_length()+1024)
        for _ in range(5):
            if sh.evalmod(pp,sh.source(bits,'tm'),1<<bits):
                break
            bits*=2
        else:
            raise RuntimeError('value unresolved at adaptive precision cap')
        residues=[]
        for precision in (bits,bits+257):
            rho=sh.source(precision,'tm')
            value=sh.evalmod(pp,rho,1<<precision)
            require(value, 'value')
            H=sh.csk.v2i(value)
            require(H < precision - 64, 'H < precision - 64')
            residues.append(H)
        require(len(set(residues)) == 1, 'len(set(residues)) == 1')
        H=residues[0]
        roots=positive_root_count(pp)
        modular_guard=integer_root_obstruction(pp)
        if all(v>=0 for v in coefficients):
            require(roots == 0, 'roots == 0')
        out.append(dict(degree=degree,zdegree=zdegree,block=block,cut=cut,slope=slope,profile=profile,rank=rank,basis_index=bindex,
                        actual_degree=pp.degree(),first_formal_order=first,H=H,
                        norm_bits=math.log2(norm),gain_per_degree=(H-math.log2(norm))/pp.degree(),
                        positive_coefficients=all(v>=0 for v in coefficients),
                        positive_real_roots=roots,
                        integer_root_obstruction_prime=modular_guard,
                        exact_gain_positive=norm<(1<<H),exact_gain_negative=norm>(1<<H),denominator=str(den),full_gcd=str(gcd),
                        primitive_coefficients=[str(v) for v in coefficients],
                        auxiliary_coefficients=[str(v) for v in vec],columns=columns,
                        bits=bits))
    return out
