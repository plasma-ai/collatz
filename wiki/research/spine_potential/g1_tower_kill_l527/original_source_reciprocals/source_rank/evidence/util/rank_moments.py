"""Finite-rank rational moment replacements of the paired Gaussian head."""
import sys
import json
from pathlib import Path
from fractions import Fraction as F
from math import gcd, lcm, log2
from flint import fmpq_mat, fmpq, fmpz_poly, fmpz

HERE = Path(__file__).resolve().parents[1]/'output'
import positive_hankel as h
from paired_forcing import Q, fast_source
from guarded_pair_lattice import guarded

sys.set_int_max_str_digits(0)


def fq(z):
    return fmpq(z.numerator, z.denominator)


def weights(rank, end):
    w = [Q ** h.choose2(k) for k in range(2 * rank)]
    a = fmpq_mat([[fq(w[i+j]) for j in range(rank)] for i in range(rank)])
    b = fmpq_mat([[fq(w[i+rank])] for i in range(rank)])
    sol = a.solve(b)
    cs = [F(int(sol[i, 0].p), int(sol[i, 0].q)) for i in range(rank)]
    for k in range(rank):
        h.require(sum(cs[j]*w[k+j] for j in range(rank)) == w[k+rank],
                  'initial moment recurrence')
    for k in range(2*rank, end+1):
        w.append(sum(cs[j]*w[k-rank+j] for j in range(rank)))
    for k in range(end-rank+1):
        h.require(sum(cs[j]*w[k+j] for j in range(rank)) == w[k+rank],
                  'global rank bound')
    return w


def run(n, rank, start=1):
    end = start+2*n
    w = weights(rank, end)
    fs, es, heads = h.sequence('thue', 2*end+3)
    aff = [[w[k]*(35+h.bank*heads[2*k]), 27*w[k]] for k in range(end+1)]
    rows, clear = [], 1
    for i in range(n):
        den = lcm(*(c.denominator for j in range(n) for c in aff[start+i+j]))
        clear *= den
        rows.append([fmpz_poly([int(den*c) for c in aff[start+i+j]]) for j in range(n)])
    raw = h.det_bareiss(rows)
    if n <= 4:
        h.require(raw == h.det_polynomial(rows), 'independent determinant')
    cs = list(map(int, raw.coeffs()))
    h.require(cs and len(cs)-1 <= rank, 'full original degree at most moment rank')
    content = gcd(*cs)
    p = [c//content for c in cs]
    if p[-1] < 0:
        p = [-c for c in p]
    for x in (0, 1, 7):
        matrix = [[sum(aff[start+i+j][k]*x**k for k in (0,1))
                   for j in range(n)] for i in range(n)]
        h.require(F(int(raw(x)),clear) == h.exact_det(matrix),
                  'full literal original-source determinant')
    norm = sum(map(abs,p))
    prec = norm.bit_length()+256
    xi, terms = fast_source('thue',prec)
    mod = fmpz(2)**prec
    ev = fmpz(0)
    for c in reversed(p):
        ev = (ev*xi+c)%mod
    h.require(ev != 0, 'exact source valuation decided')
    v = h.v2(ev)
    other = content >> h.v2(content)
    v3 = 0
    while other%3 == 0:
        other //= 3
        v3 += 1
    guard, root_count = guarded(p)
    out = dict(N=n,rank=rank,start=start,degree=len(p)-1,V=v,
               norm_bits=norm.bit_length(),gain=(v-log2(norm))/(len(p)-1),
               positive_guard=guard,nonnegative_roots=root_count,
               positive_coefficients=all(c>0 for c in p),
               content_v2=h.v2(content),content_v3=v3,
               other_content_bits=other.bit_length(),content_other=str(other),
               polynomial=list(map(str,p)),source_precision=prec,source_terms=terms)
    print(json.dumps({k:v for k,v in out.items()
                      if k not in ('polynomial','content_other')}),flush=True)
    return out


if __name__ == '__main__':
    out = []
    for n,rank in ((2,1),(3,1),(3,2),(4,2),(4,3),(6,2),(6,3),(6,5),(8,4),(8,7)):
        print('START',n,rank,flush=True)
        out.append(run(n,rank))
        HERE.joinpath('rank_moments.json').write_text(
            json.dumps(dict(rows=out,checks=h.CHECKS),indent=2)+'\n')
    print('PASS',h.CHECKS,flush=True)
