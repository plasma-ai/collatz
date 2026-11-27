"""Exact first tests of a modular-height construction and contracting filters.

Finite author evidence. All checks survive Python -O.
"""
from fractions import Fraction
from itertools import product
from math import ceil, gcd, log2
from pathlib import Path
import json
import random

from flint import fmpz_mat

P, Q, R = 243, 128, 115
RATIO = Fraction(P, Q)
BASE = Path(__file__).resolve().parents[1]
HERE = BASE/'output'
ASSETS = BASE/'assets'


def need(condition, message):
    if not condition:
        raise RuntimeError(message)


def pivots_mod(rows, ell):
    a = [[int(x) % ell for x in row] for row in rows]
    pivots = []
    for j in range(len(a[0])):
        k = next((k for k in range(len(pivots), len(a)) if a[k][j]), None)
        if k is None:
            continue
        i = len(pivots)
        a[i], a[k] = a[k], a[i]
        inv = pow(a[i][j], -1, ell)
        a[i] = [(x * inv) % ell for x in a[i]]
        for k in range(i+1, len(a)):
            c = a[k][j]
            a[k] = [(x-c*y) % ell for x, y in zip(a[k], a[i])]
        pivots.append(j)
        if len(pivots) == len(a):
            break
    return pivots


def certificate(bits, m, n, ell):
    h = [[bits[i+j] for j in range(m+1)] for i in range(m+1)]
    if int(fmpz_mat(h).det()) % ell == 0:
        return None
    e = [[bits[i+s] for i in range(n+1)]+[-1] for s in range(m)]
    pivots = pivots_mod(e, ell)
    need(len(pivots) == m, 'normal order must give full row rank')
    dmat = fmpz_mat([[row[i] for i in pivots] for row in e])
    det = int(dmat.det())
    need(det % ell != 0, 'pivot determinant is a unit')
    candidates = []
    for j in range(n+2):
        if j in pivots:
            continue
        g = [0]*(n+2)
        g[j] = det
        for k, pivot in enumerate(pivots):
            a = [[int(dmat[s, c]) if c != k else e[s][j]
                  for c in range(m)] for s in range(m)]
            g[pivot] = -int(fmpz_mat(a).det())
        need(all(sum(x*y for x, y in zip(row, g)) == 0 for row in e),
             'Cramer vector must be an exact integer relation')
        f = g[-1]-9*sum(g[:-1])
        if f % ell == 0:
            continue
        gam, t = g[:-1], g[-1]
        weight = R*sum(abs(x)*RATIO**i for i, x in enumerate(gam))+abs(f)
        # Squared binary determinant bound, without rounded comparisons.
        for c in g:
            need(c*c*4**m <= (m+1)**(m+1), 'bordered Hadamard bound')
        # Complete original-source pullback and literal finite realization.
        deposits = [0]
        for i, bit in enumerate(bits):
            deposits.append(P*deposits[-1]+Q**i*(-9+bit))
        length = len(bits)
        modulus = Q**length
        v0 = (-deposits[-1]*pow(P**length, -1, modulus)) % modulus
        if v0 == 0:
            v0 = modulus
        vs = [v0]
        for bit in bits:
            a = P*vs[-1]-9+bit
            need(a % Q == 0 and a > 0, 'positive integral macro')
            vs.append(a//Q)
        # Replay each of the seven literal shortcut bits.
        x = 36*v0-5
        for i, bit in enumerate(bits):
            for depth in ((3, 2) if bit == 0 else (2, 3)):
                for _ in range(depth):
                    need(x % 2 == 1, 'prescribed odd branch')
                    x = (3*x+1)//2
                need(x % 2 == 0, 'prescribed even branch')
                x //= 2
            need(x == 36*vs[i+1]-5, 'literal endpoint dictionary')
        value = R*sum(a*v for a, v in zip(gam, vs))+f
        need(value != 0 and value % Q**m == 0, 'nonzero divisible value')
        a = R*sum(c*P**i*Q**(n-i) for i, c in enumerate(gam))
        b = R*sum(c*deposits[i]*Q**(n-i) for i, c in enumerate(gam))+f*Q**n
        need(a*v0+b == Q**n*value, 'whole-prefix pullback')
        content = gcd(abs(a), abs(b))
        even = (content & -content).bit_length()-1
        ap, bp = a//content, b//content
        precision = 7*(m+n)-even
        need((ap*v0+bp) % (1 << max(0, precision)) == 0, 'primitive precision')
        candidates.append(dict(g=g, f_mod=f % ell, weight_log2=log2(weight),
            source_bits=v0.bit_length(), primitive_height_log2=log2(abs(ap)+abs(bp)),
            precision=precision, surplus=precision-log2(abs(ap)+abs(bp)),
            coefficients_max=max(map(abs, g))))
    need(candidates, 'a modularly nonzero Cramer vector exists')
    return min(candidates, key=lambda x: x['weight_log2'])


def strongly_connected(adj):
    # Small graph; reachability intersections suffice and avoid recursion.
    reach = []
    for vertex in range(len(adj)):
        seen, todo = {vertex}, [vertex]
        while todo:
            a = todo.pop()
            for b in adj[a]:
                if b not in seen:
                    seen.add(b)
                    todo.append(b)
        reach.append(seen)
    unseen, components = set(range(len(adj))), []
    while unseen:
        a = min(unseen)
        component = {b for b in reach[a] if a in reach[b]}
        components.append(component)
        unseen -= component
    return components


def filter_test(max_degree=6, radius=2):
    accepted, branching = [], []
    for d in range(1, max_degree+1):
        powers = [P**i*Q**(d-i) for i in range(d+1)]
        for first in product(range(-radius, radius+1), repeat=d):
            last = 1-sum(first)
            if not -radius <= last <= radius or last == 0:
                continue
            coeffs = first+(last,)
            numerator = sum(c*p for c, p in zip(coeffs, powers))
            if not 0 < numerator < Q**d:
                continue
            at_r = Fraction(numerator, Q**d)
            adj = [[] for _ in range(1 << d)]
            edges = []
            for word in product((0, 1), repeat=d+1):
                output = sum(c*b for c, b in zip(coeffs, word))
                if output not in (0, 1):
                    continue
                start = sum(b << (d-1-i) for i, b in enumerate(word[:-1]))
                end = sum(b << (d-1-i) for i, b in enumerate(word[1:]))
                adj[start].append(end)
                edges.append((start, end))
            comps = strongly_connected(adj)
            core = [c for c in comps if len(c)>1 or any(v in adj[v] for v in c)]
            branch_comps = [c for c in core if sum(a in c and b in c for a, b in edges)>len(c)]
            record = dict(coeffs=coeffs, value=str(at_r),
                          recurrent_component_sizes=[len(c) for c in core],
                          branching_components=[sorted(c) for c in branch_comps])
            accepted.append(record)
            if branch_comps:
                branching.append(record)
    return dict(degree=max_degree, coefficient_range=[-radius, radius],
                tested_contracting=len(accepted), branching=branching, records=accepted)


def main():
    rng = random.Random(4294)
    records, total = [], 0
    for m in range(1, 5):
        n = ceil(3*m/2)
        for bits in product((0, 1), repeat=m+n):
            for ell in (5, 23):
                out = certificate(list(bits), m, n, ell)
                if out is not None:
                    total += 1
                    if m == 4 and ell == 5 and len(records)<3:
                        records.append(dict(m=m,n=n,ell=ell,bits=''.join(map(str,bits)),**out))
    for m in (8, 16, 32, 48):
        n = ceil(3*m/2)
        for trial in range(3):
            bits = [rng.randrange(2) for _ in range(m+n)]
            for ell in (5, 23):
                out = certificate(bits, m, n, ell)
                if out is not None:
                    total += 1
                    records.append(dict(m=m,n=n,ell=ell,trial=trial,**out))
    generic = []
    for m in (32, 128, 1024, 8192, 16384, 32768, 65536):
        n = m+1
        log_bound = n*log2(RATIO)+log2(125*(m+1))+(m+1)/2*log2(m+1)-m
        generic.append(dict(m=m,n=n,guaranteed_surplus=7*m-log_bound))
    filters = filter_test()
    output = dict(certificate_checks=total, records=records, generic_bound=generic, filters=filters)
    (HERE/'modular_height_attack.json').write_text(json.dumps(output, indent=2)+'\n')
    print(json.dumps(dict(certificate_checks=total, generic_bound=generic,
                         contracting_filters=filters['tested_contracting'],
                         branching_filters=len(filters['branching']),
                         branching_examples=filters['branching'][:3]), indent=2))


if __name__ == '__main__':
    main()
