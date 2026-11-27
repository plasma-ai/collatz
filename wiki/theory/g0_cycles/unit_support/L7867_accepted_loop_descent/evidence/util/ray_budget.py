"""Test a projective valuation-signature budget, including cancellation."""

import json
from fractions import Fraction
from functools import reduce
from math import gcd, prod
from pathlib import Path

from sympy import Matrix, factorint

from .first_tests import need

ROOT = Path(__file__).resolve().parents[1] / 'output'


def valuations(q):
    q = Fraction(q)
    f = dict(factorint(abs(q.numerator)))
    for p, e in factorint(q.denominator).items():
        f[p] = f.get(p, 0) - e
    return {int(p): int(e) for p, e in f.items() if e}


def signature(row):
    d = abs(reduce(gcd, row))
    need(d > 0, 'nonzero signature')
    z = tuple(v // d for v in row)
    if next(v for v in z if v) < 0:
        z = tuple(-v for v in z)
        d = -d
    return z, d


def analyze(obj):
    m, c = obj['m'], obj['c']
    rows = [(Fraction(n), e, Fraction(y)) for n, e, y in obj['rows']]
    ratios = [Fraction(m * n + c, m * n) for n, e, y in rows]
    vv = [valuations(r) for r in ratios]
    ps = sorted(set().union(*(v.keys() for v in vv)))
    V = [[v.get(p, 0) for v in vv] for p in ps]
    rays = {}
    prime_ray = {}
    for p, row in zip(ps, V):
        sig, mul = signature(row)
        rays.setdefault(sig, []).append((p, mul))
        prime_ray[p] = sig
    fixed = {prime_ray[2], prime_ray[m]}
    rank = Matrix(V).rank()
    bound = rank + len(rays) - len(fixed)
    base_pairs = [(Fraction(m * n + c), Fraction(m * n)) for n, e, y in rows]
    all_pairs = base_pairs + [
        (Fraction(m * z['input'] + c), Fraction(m * z['input']))
        for z in obj['all_rows']
    ]
    columns = []
    for P, Q in all_pairs:
        P0, Q0 = (P / Q).numerator, (P / Q).denominator
        pv, qv = valuations(P0), valuations(Q0)
        columns.append([pv.get(p, 0) for p in ps] + [qv.get(p, 0) for p in ps])
    pair_rank = Matrix(columns).rank()
    need(pair_rank <= bound, 'ray pair-group rank budget')
    generator_rays = []
    for sig, primes in rays.items():
        A = prod(p**d for p, d in primes if d > 0)
        B = prod(p ** (-d) for p, d in primes if d < 0)
        generator_rays.append(
            dict(signature=sig, primes=primes, A=A, B=B, fixed=sig in fixed)
        )
    # Directly reconstruct every accepted reduced coordinate pair from the
    # appropriate orientation of the two generators for each ray.
    for row in obj['all_rows']:
        h = row['h']
        P = Q = 1
        for r in generator_rays:
            z = sum(a * b for a, b in zip(r['signature'], h))
            if z >= 0:
                P *= r['A'] ** z
                Q *= r['B'] ** z
            else:
                P *= r['B'] ** (-z)
                Q *= r['A'] ** (-z)
        expected = Fraction(m * row['input'] + c, m * row['input'])
        need(
            (P, Q) == (expected.numerator, expected.denominator),
            'exact reduced pair lift',
        )
    ans = dict(
        primes=ps,
        ratio_rank=rank,
        rays=len(rays),
        fixed_rays=len(fixed),
        pair_rank_bound=bound,
        observed_pair_rank=pair_rank,
        generators=generator_rays,
    )
    if rows[-1][2] == rows[0][0] and all(n.denominator == 1 for n, e, y in rows):
        k = len(rows)
        state_factors = [valuations(n) for n, e, y in rows]
        state_primes = set().union(*(z.keys() for z in state_factors))
        shared = sorted(
            p for p in state_primes if sum(p in z for z in state_factors) > 1
        )
        need(len(rays) <= k + len(shared) + 2, 'private primes share vertex rays')
        need(
            prod(int(n) for n, e, y in rows) >= prod(p * p for p in shared),
            'shared-prime product budget',
        )
        nonconstant = len({e for n, e, y in rows}) > 1
        if nonconstant:
            need(len(fixed) == 2, 'distinct fixed orientations')
            need(bound <= 2 * k + len(shared), 'cyclic pair-rank budget')
        ans['integer_cycle'] = dict(
            k=k,
            shared_primes=shared,
            cyclic_rank_bound=2 * k + len(shared) if nonconstant else None,
        )
    return ans


def main():
    source = json.loads((ROOT / 'first_tests.json').read_text())
    out = {}
    for name, obj in source.items():
        if 'all_rows' not in obj:
            continue
        out[name] = analyze(obj)
        z = out[name]
        print(
            name,
            'primes',
            len(z['primes']),
            'ratio rank',
            z['ratio_rank'],
            'rays',
            z['rays'],
            'fixed',
            z['fixed_rays'],
            'pair rank',
            z['observed_pair_rank'],
            'budget',
            z['pair_rank_bound'],
            flush=True,
        )
    (ROOT / 'ray_budget.json').write_text(json.dumps(out, indent=2))


if __name__ == '__main__':
    main()
