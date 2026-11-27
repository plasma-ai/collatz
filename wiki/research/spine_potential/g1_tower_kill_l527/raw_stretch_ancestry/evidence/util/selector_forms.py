"""Exact first tests of cofinal head lifting and a second formal parameter.

This is exploratory evidence, not an asymptotic short-lift certificate.
Checks survive python -O; the owning entry point declares coverage.
"""

from fractions import Fraction
from math import gcd
import json
import time

from flint import fmpz_mat, nmod_mat
from .selector_core import need, coeff_unit, pair



def support(K):
    c = coeff_unit(lambda i: 4 + i + (i.bit_count() % 2), K)
    return [k for k, v in enumerate(c) if v]


def negative_control(pos):
    """L10447 control on exactly the same support, source -81."""
    R = -81
    units = []
    for a, b in zip(pos, pos[1:]):
        d = b - a
        u = (R - (1 << (d + 1))) % (1 << (d + 2))
        need(u > 0 and u % 2 == 1, 'positive odd control unit')
        need((R-u) % (1 << (d+1)) == 0, 'control exact source recursion')
        units.append(u)
        R = 3**d * (R-u) // (1 << (d+1))
    return units


def normal_tests():
    cases = []
    for label, dep in [
        ('tm', lambda i: 4+i+(i.bit_count()%2)),
        ('slow', lambda i: 8+i.bit_length()),
        ('jitter', lambda i: 8+i//2+(17*i*i+13*i)%11),
    ]:
        c = coeff_unit(dep, 420)
        normal = []
        for n in range(1, 201):
            h = nmod_mat([[c[1+i+j] % 3 for j in range(n)]
                          for i in range(n)], 3)
            if h.rank() == n:
                normal.append(n)
                for m in {n-1, 4*n//5}:
                    if m >= n:
                        continue
                    rows = [[c[k-j] % 3 for j in range(n)]
                            for k in range(n, n+m+1)]
                    need(nmod_mat(rows, 3).rank() == m+1,
                         'normal determinant implies full augmented rank')
                    if m:
                        need(nmod_mat(rows[1:], 3).rank() == m,
                             'full rank ordinary rows')
        rec = {'case': label, 'through': 200, 'normal_orders': normal}
        print(json.dumps(rec), flush=True)
        cases.append(rec)
    # A rational cycle cannot provide unbounded normal orders.
    c = [2**k for k in range(24)]
    need(nmod_mat([[c[1+i+j] % 3 for j in range(10)] for i in range(10)], 3).rank() == 1,
         'rational native cycle Hankel rank')
    # The actual-source sufficient condition is the numerator head, not Q_n.
    c = coeff_unit(lambda i: 4+i+(i.bit_count()%2), 260)
    priced = []
    for n in (48, 64, 96, 128):
        m = 4*n//5
        rows = [[c[k-j] for j in range(n)] for k in range(n+1,n+m+1)]
        for row in rows:
            g = 0
            for t in row:
                g = gcd(g, t)
            if g:
                for j in range(n):
                    row[j] //= g
        at = fmpz_mat(rows).transpose()
        hh, uu = at.hnf(transform=True)
        need(uu*at == hh, 'degree-defect HNF transform')
        kr = [[int(uu[i,j]) for j in range(n)] for i in range(n)
              if all(hh[i,j] == 0 for j in range(m))]
        rr = fmpz_mat(kr).lll(delta=0.99)
        rs = [[int(rr[i,j]) for j in range(n)] for i in range(len(kr))]
        qs = [r+[0] for r in rs]
        vals = []
        for r, q in zip(rs, qs):
            pn = sum(q[j]*c[n-j] for j in range(n+1))
            A, B = pair(c, q)
            need(A % 3 == (pow(2, n, 3)*pn) % 3, 'evaluated head residue')
            if pn % 3:
                need(B % 3 == 0, 'one-degree defect buys ternary denominator factor')
                for C in (-81,-9,0,1,3,7,27,81,3**20):
                    need((A+C*B) % 3 != 0, 'head excludes every positive ternary source')
                vals.append((sum(abs(x) for x in r), pn % 3))
        need(bool(vals), 'finite ternary head lift exists')
        priced.append({'n': n, 'm': m, 'head_unit_vectors': len(vals),
                       'least_l1_bits': min(v[0] for v in vals).bit_length()})
    out = {'normal': cases, 'finite_prices': priced}
    return out


def expanded_rows(n, m, L, units=None, degree_defect=0):
    pos = support(n+m+60)
    stop = sum(s <= n+m for s in pos)
    pos = pos[:stop]
    if units is None:
        units = [1]*len(pos)
    need(len(units) >= len(pos), 'all coefficient units supplied')
    H = len(pos)-1
    D = n-degree_defect
    N = (D+1)*(L+1)
    rows = []
    for k in range(n+1, n+m+1):
        for ell in range(L+H+1):
            row = [0]*N
            for i, s in enumerate(pos):
                j, a = k-s, ell-i
                if 0 <= j <= D and 0 <= a <= L:
                    row[j*(L+1)+a] = units[i]
            if any(row):
                rows.append(row)
    head = []
    for j in range(D+1):
        for a in range(L+1):
            val = sum(units[i]*pow(2, a+i, 3) for i, s in enumerate(pos) if s+j == n)
            head.append(val % 3)
    return rows, head, pos, H


def symbolic_test(n, m, L, label='unit', reduce=True, degree_defect=0):
    start = time.monotonic()
    pos = support(n+m+60)
    units = None if label == 'unit' else negative_control(pos)
    rows, head, pos, H = expanded_rows(n, m, L, units, degree_defect)
    D = n-degree_defect
    units = [1]*len(pos) if units is None else units
    rank = nmod_mat(rows, 3).rank()
    aug = nmod_mat(rows+[head], 3).rank()
    rec = {'case': label, 'n': n, 'm': m, 'L': L, 'max_event': H,
           'degree_defect': degree_defect,
           'rows': len(rows), 'columns': (D+1)*(L+1),
           'rank_mod3': rank, 'head_adds_rank_mod3': aug > rank}
    if not reduce:
        rec['seconds'] = time.monotonic()-start
        return rec
    at = fmpz_mat(rows).transpose()
    h, u = at.hnf(transform=True)
    need(u*at == h, 'expanded exact HNF transformation')
    inds = [i for i in range(h.nrows()) if all(h[i,j] == 0 for j in range(h.ncols()))]
    if not inds:
        rec['kernel_rank'] = 0
        return rec
    # Weight the formal-u columns by 2^a: LLL's Euclidean size then pays
    # evaluation at u=2. The formal coefficient vector is still retained.
    w = [1 << a for j in range(D+1) for a in range(L+1)]
    kr = [[int(u[i,j])*w[j] for j in range(h.nrows())] for i in inds]
    rr = fmpz_mat(kr).lll(delta=0.99)
    c = [0]*(n+m+1)
    for i, s in enumerate(pos):
        c[s] = units[i]*(1 << i)
    vals = []
    for ii in range(rr.nrows()):
        weighted = [int(rr[ii,j]) for j in range(rr.ncols())]
        need(all(x % ww == 0 for x, ww in zip(weighted, w)), 'formal evaluation weights retained')
        formal = [x//ww for x, ww in zip(weighted, w)]
        need(all(sum(a*b for a,b in zip(row, formal)) == 0 for row in rows), 'full bivariate formal kernel')
        q = [sum(weighted[j*(L+1)+a] for a in range(L+1)) for j in range(D+1)]+[0]*degree_defect
        need(all(sum(q[j]*c[k-j] for j in range(n+1)) == 0 for k in range(n+1,n+m+1)),
             'specialized literal kernel')
        A,B = pair(c,q)
        pn = sum(q[j]*c[n-j] for j in range(n+1))
        if degree_defect and pn % 3:
            need(A % 3 != 0 and B % 3 == 0, 'uniform ordinary-integer escape')
        vals.append({'norm1': sum(abs(x) for x in q), 'weighted_norm1': sum(abs(x) for x in weighted),
                     'formal_coefficient_bits': max(abs(x).bit_length() for x in formal),
                     'formal_nonzero': sum(bool(x) for x in formal),
                     'head': pn % 3, 'A': A, 'B': B, 'Q': q})
    nonzero = [v for v in vals if v['A'] or v['B']]
    rank_image = 0
    if nonzero:
        a,b = nonzero[0]['A'],nonzero[0]['B']
        rank_image = 2 if any(a*v['B'] != b*v['A'] for v in nonzero) else 1
    good = [v for v in vals if v['head']]
    rec.update({'kernel_rank': len(inds), 'evaluated_rank': rank_image,
                'head_unit_vectors': len(good),
                'min_unit_l1_bits': min((v['norm1'].bit_length() for v in good), default=None),
                'max_l1_bits': max(v['norm1'].bit_length() for v in vals),
                'max_weighted_l1_bits': max(v['weighted_norm1'].bit_length() for v in vals),
                'seconds': time.monotonic()-start})
    rec['best'] = min(good, key=lambda v:v['norm1']) if good else None
    return rec
