"""Exact four-run finite reduction; all failure checks survive python -O."""
import itertools
import json
import math
from fractions import Fraction as F
from pathlib import Path
from .core import V, prim, rank, comps, decode, ASSETS, require
HERE = ASSETS
from math import comb
def deletion_checks():
    checks = 0
    for k in range(2, 12):
        for w in itertools.product((1, 2), repeat=k):
            if 1 not in w or 2 not in w:
                continue
            n, d = V(w)
            for j in range(1, k):
                if w[-j:] != (2,) * j:
                    continue
                nv, dv = V(w[:-j])
                if not n - d == 3 ** j * (nv - dv):
                    raise AssertionError('exact obligation failed')
                r = w.count(1)
                t = w.count(2) - j
                if not 0 < nv - dv <= 2 * 4 ** t * (3 ** r - 2 ** r):
                    raise AssertionError('exact obligation failed')
                checks += 1
    print('literal deletion and sorting checks', checks, flush=True)

def finite_cells(limit=450000):
    p3 = 1
    p3r = 1
    oldr = 0
    fail = []
    count = 0
    for k in range(1, limit):
        p3 *= 3
        a = p3.bit_length()
        r = 2 * k - a
        n = a - k
        if r < 0:
            continue
        if not r in (oldr, oldr + 1):
            raise AssertionError('exact obligation failed')
        if r == oldr + 1:
            p3r *= 3
        oldr = r
        if not (r >= 1 and n >= 1 and (a < 2 * k)):
            continue
        d = (1 << a) - p3
        u = 2 * (p3r - (1 << r)) << 2 * (n - (n + 3) // 4)
        count += 1
        if d <= u:
            aa = a
            while aa < 2 * k:
                rr = 2 * k - aa
                nn = aa - k
                dd = (1 << aa) - p3
                uu = 2 * (3 ** rr - (1 << rr)) << 2 * (nn - (nn + 3) // 4)
                if dd > uu:
                    break
                cost = sum((comb(rr - 1, s - 1) * comb(nn - 1, s - 1) for s in range(1, min(4, rr, nn) + 1)))
                fail.append(dict(K=k, A=aa, R=rr, N=nn, D=dd, U=uu, compositions=cost))
                aa += 1
    require(limit != 450000 or count == 449997, 'complete endpoint coverage')
    print('finite endpoint cells', count, 'bound exceptions', len(fail), 'largest K', max((x['K'] for x in fail)), 'literal compositions', sum((x['compositions'] for x in fail)), flush=True)
    print('exceptions', [(x['K'], x['A'], x['compositions']) for x in fail], flush=True)
    return fail

def close_cells_fast(rows):
    """Meet two complete run halves at the SAME D. The hash key is
    N(V) == -3^len(V) * 2^-sum(U) * N(U) mod D, not separate primes.
    """
    represented = operations = 0
    for row in rows:
        r, n, d = (row['R'], row['N'], row['D'])
        k = row['K']
        a = row['A']
        p2 = [1 << i for i in range(a + 1)]
        p3 = [3 ** i for i in range(k + 1)]

        def one(rr, nn):
            return p2[rr + 1] * (p2[2 * nn] - p3[nn]) - (p2[rr + 2 * nn] - p3[rr + nn])

        def nums(rr, nn, parts):
            if parts == 1:
                yield one(rr, nn)
            else:
                for r1 in range(1, rr):
                    for n1 in range(1, nn):
                        yield (p3[rr - r1 + nn - n1] * one(r1, n1) + p2[r1 + 2 * n1] * one(rr - r1, nn - n1))
        for s in range(1, min(4, r, n) + 1):
            represented += comb(r - 1, s - 1) * comb(n - 1, s - 1)
            if s == 1:
                if not one(r, n) % d:
                    raise AssertionError('exact obligation failed')
                operations += 1
                continue
            left = s // 2
            right = s - left
            for rl in range(left, r - right + 1):
                for nl in range(left, n - right + 1):
                    rv, nv = (r - rl, n - nl)
                    residues = {v % d for v in nums(rv, nv, right)}
                    operations += comb(rv - 1, right - 1) * comb(nv - 1, right - 1)
                    multiplier = -p3[rv + nv] * pow(p2[rl + 2 * nl], -1, d) % d
                    for u in nums(rl, nl, left):
                        if not multiplier * u % d not in residues:
                            raise AssertionError(('ordinary match', row, s, rl, nl))
                        operations += 1
        print('closed cell', k, a, 'cumulative exact residues', operations, flush=True)
    if not represented == sum((row['compositions'] for row in rows)):
        raise AssertionError('exact obligation failed')
    require((represented, operations) == (429762721, 8159821), 'complete composition and residue counts')
    print('meet-in-middle exclusions:', represented, 'represented compositions;', operations, 'residue computations', flush=True)

def check_four_runs():
    deletion_checks()
    rows = finite_cells()
    require(rows == json.loads((ASSETS / 'run_bound_cells.json').read_text()), 'finite cell coverage')
    require(len(rows) == 31 and max(row['K'] for row in rows) == 94, 'cell counts')
    close_cells_fast(rows)
