"""Full original-head Hankel with the Gaussian prefactor removed.

Author exact experiment. Rank-one dependence is used to compute its exact
linear polynomial from two integer determinants, and checked independently.
"""
import sys
import json
from pathlib import Path
from fractions import Fraction as F
from math import gcd, lcm, log2
from flint import fmpz_mat, fmpz, fmpz_poly

HERE = Path(__file__).resolve().parents[1]/'output'
import positive_hankel as h
from paired_forcing import fast_source

sys.set_int_max_str_digits(0)


def run(n, start=1, stride=1, name='thue'):
    fs, es, heads = h.sequence(name, stride * (start + 2 * n) + 3)
    hs = [35 + h.bank * heads[stride * k]
          for k in range(start + 2 * n)]
    rows0, rows1, denoms, polys = [], [], [], []
    for i in range(n):
        dd = lcm(*(hs[start + i + j].denominator for j in range(n)))
        denoms.append(dd)
        rows0.append([int(dd * hs[start + i + j]) for j in range(n)])
        rows1.append([int(dd * hs[start + i + j]) + 27 * dd for j in range(n)])
        if n <= 4:
            polys.append([fmpz_poly([rows0[-1][j], 27 * dd]) for j in range(n)])
    b = int(fmpz_mat(rows0).det())
    a = int(fmpz_mat(rows1).det()) - b
    h.require(a != 0, 'linear head survives')
    if n <= 4:
        h.require(h.det_polynomial(polys) == fmpz_poly([b, a]),
                  'independent entire polynomial determinant')
    for x in (7, 101):
        mat = [[rows0[i][j] + 27 * denoms[i] * x for j in range(n)]
               for i in range(n)]
        h.require(int(fmpz_mat(mat).det()) == b + a * x,
                  'exact rank-one source dependence')
    content = gcd(a, b)
    p = [b // content, a // content]
    if p[1] < 0:
        p = [-z for z in p]
    norm = sum(map(abs, p))
    prec = norm.bit_length() + 256
    while True:
        xi, terms = fast_source(name, prec)
        ev = (fmpz(p[0]) + fmpz(p[1]) * xi) % (fmpz(2) ** prec)
        if ev:
            break
        prec *= 2
    v = h.v2(ev)
    other = content >> h.v2(content)
    v3 = 0
    while other % 3 == 0:
        other //= 3
        v3 += 1
    out = dict(N=n, start=start, stride=stride, name=name, V=v,
               norm_bits=norm.bit_length(), gain=v-log2(norm),
               positive_guard=p[0] > 0 and p[1] > 0,
               content_v2=h.v2(content), content_v3=v3,
               other_content_bits=other.bit_length(),
               content_other=str(other), polynomial=list(map(str, p)),
               source_precision=prec, source_terms=terms)
    print(json.dumps({k:v for k,v in out.items()
                      if k not in ('polynomial', 'content_other')}), flush=True)
    return out


if __name__ == '__main__':
    out = []
    for stride in (1, 2):
        for n in (2, 4, 6, 8, 12, 16):
            out.append(run(n, stride=stride))
            HERE.joinpath('head_deflation.json').write_text(
                json.dumps(dict(rows=out, checks=h.CHECKS), indent=2) + '\n')
    print('PASS', h.CHECKS, flush=True)
