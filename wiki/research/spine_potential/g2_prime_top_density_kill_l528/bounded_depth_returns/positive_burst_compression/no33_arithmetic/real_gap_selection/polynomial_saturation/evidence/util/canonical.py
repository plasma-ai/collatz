"""Certified rational Popov kernels by CRT, avoiding fraction swell.

Modular computations are only a search. A reconstructed answer is accepted
after the exact rational polynomial residual and every Popov condition pass.
No coefficient denominator, polynomial factor, or evaluated gcd is discarded.
"""
import sys
import json
import math
import time
from flint import fmpq, fmpq_poly, fmpz, fmpz_mat, ctx
from polynomial_basis import kernel, word
from algebra import phi_table, integer_matrix, saturated_kernel
from pathlib import Path

def ceiling(n):
    return 120*n*n+75*n+7-(68*n*n+46*n)*math.log2(3)-math.log2(5)

ctx.threads = 1


def mod_popov(K, p):
    pivots = []
    for i, r in enumerate(K):
        d = max(f.degree() for f in r)
        k = max(k for k, f in enumerate(r) if f.degree() == d)
        inv = pow(int(r[k][d]), -1, p)
        K[i] = [f*inv for f in r]
        pivots.append((k, d))
    for iteration in range(100000):
        done = True
        for i in range(len(K)):
            for j, (k, d) in enumerate(pivots):
                if i != j and K[i][k].degree() >= d:
                    f, rem = divmod(K[i][k], K[j][k])
                    K[i] = [a-f*b for a, b in zip(K[i], K[j])]
                    done = False
        if done:
            return [r for _, r in sorted(zip(pivots, K))], sorted(pivots)
    raise RuntimeError('Modular Popov brake')


def rr(a, m):
    bound = math.isqrt(m//2)
    u, v = (m, 0), (a, 1)
    while abs(v[0]) > bound:
        quo = u[0]//v[0]
        u, v = v, (u[0]-quo*v[0], u[1]-quo*v[1])
    num, den = v
    if not den or abs(den) > bound or math.gcd(num, den) != 1:
        return None
    if den < 0:
        num, den = -num, -den
    if (num-a*den) % m:
        return None
    return fmpq(num, den)


def exact_basis(n, w, max_primes=100, min_primes=1):
    phi = phi_table(w, n)
    N = 2*n+1
    A = [[fmpq_poly([0]*phi[i-k]+[1]) for i in range(1, n+1)] for k in range(N)]
    p = 2**61-1
    modulus = 1
    residues = None
    expected = None
    for attempt in range(1, max_primes+1):
        if attempt > 1:
            p -= 2
            while not fmpz(p).is_prime():
                p -= 2
        ds, K, info = kernel(w, n, prime=p)
        K, pivots = mod_popov(K, p)
        if expected is None:
            expected = pivots
        if pivots != expected:
            continue
        vals = [int(f[e]) for r, (_, d) in zip(K, pivots) for f in r for e in range(d+1)]
        if residues is None:
            residues = vals
        else:
            inv = pow(modulus % p, -1, p)
            residues = [a+modulus*((b-a)*inv % p) for a, b in zip(residues, vals)]
        modulus *= p
        if attempt % 5 == 0:
            print(json.dumps(dict(stage='crt', n=n, primes=attempt,
                                  modulus_bits=modulus.bit_length())),
                  file=sys.stderr, flush=True)
        if attempt < min_primes:
            continue
        coefs = [rr(a, modulus) for a in residues]
        if any(c is None for c in coefs):
            continue
        it = iter(coefs)
        Q = [[fmpq_poly([next(it) for e in range(d+1)]) for k in range(N)]
             for _, d in pivots]
        if any(sum((r[k]*A[k][i] for k in range(N)), fmpq_poly([]))
               for r in Q for i in range(n)):
            continue
        for j, (k, d) in enumerate(pivots):
            if Q[j][k].degree() != d or Q[j][k][d] != 1:
                raise RuntimeError('Pivot normalization')
            if max(f.degree() for f in Q[j]) != d:
                raise RuntimeError('Row degree')
            if any(Q[j][a].degree() >= d for a in range(k+1, N)):
                raise RuntimeError('Leading position')
            if any(Q[i][k].degree() >= d for i in range(n+1) if i != j):
                raise RuntimeError('Off-pivot degree')
        return Q, pivots, attempt
    raise RuntimeError('Reconstruction budget')


def run(n, name, witness_path=None, min_primes=1):
    start = time.monotonic()
    w = word(name, n)
    K, pivots, attempts = exact_basis(n, w, min_primes=min_primes)
    rows = []; hs = []; dens = []; integral_polynomials = []
    for r, (_, D) in zip(K, pivots):
        den = math.lcm(*(int(c.denominator) for f in r for c in f))
        fs = [[int(c*den) for c in f] for f in r]
        gg = math.gcd(*(c for f in fs for c in f))
        fs = [[c//gg for c in f] for f in fs]
        integral_polynomials.append(fs)
        hs.append(max(abs(c) for f in fs for c in f))
        dens.append(den//gg)
        weights = [8**j*9**(D-j) for j in range(D+1)]
        rows.append([sum(c*weights[j] for j, c in enumerate(f)) for f in fs])
    B = fmpz_mat(rows)
    A0 = integer_matrix(w, n)
    if A0*B.transpose() != fmpz_mat(n, n+1) or B.rank() != n+1:
        raise RuntimeError('Evaluated rank/residual')
    basis = saturated_kernel(A0)
    ratio, rem = divmod(int((B*B.transpose()).det()), int((basis*basis.transpose()).det()))
    index = math.isqrt(ratio)
    if rem or index*index != ratio:
        raise RuntimeError('Full image index')
    L = B.lll()
    height = max(abs(int(x)) for row in L.tolist() for x in row)
    paid = 5*height*3**(68*n*n+46*n) < 2**(120*n*n+75*n+7)
    if witness_path is not None:
        data = dict(n=n, family=name, word=w, pivots=pivots,
                    polynomial_coefficients=integral_polynomials,
                    reduced_basis=[[str(x) for x in row] for row in L.tolist()],
                    index_hex=hex(index), height=str(height), paid=paid)
        Path(witness_path).write_text(json.dumps(data, separators=(",",":"))+"\n")
    return dict(n=n, name=name, d=sorted(d for _, d in pivots),
                coeff_bits=math.log2(max(hs)), denominator_bits=math.log2(max(dens)),
                raw_bits=math.log2(max(abs(x) for r in rows for x in r)),
                lll_bits=math.log2(height), margin=ceiling(n)-math.log2(height),
                index_bits=math.log2(index), paid_integer_test=paid,
                primes=attempts, sec=time.monotonic()-start)
