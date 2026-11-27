"""Recover full signed mass-one amplitudes from sparse ideal quotients.

No Fourier inversion or prime-to-period hypothesis is used. Check all K
mass equations and all literal source-dependent trace rows, including
the precise original-rank comparison. Compare every target rotation
with the bounded-height box; failure there is retained.
"""

from __future__ import annotations

import json
from collections import Counter
from fractions import Fraction
from math import gcd, lcm
from pathlib import Path

from .common import need
from .dyadic import form, mul

HERE = Path(__file__).resolve().parents[1] / 'output'


def prefixes(e):
    s = [0]
    for v in e:
        s.append(s[-1] + v)
    return s


def norm_exponent(e):
    K = len(e)
    A = sum(e)
    s = prefixes(e)
    return min((K * s[i] + A * (K - 1 - i)) // K for i in range(K))


def heights(e, v):
    a, b = prefixes(e), prefixes(v)
    r = [x - y for x, y in zip(a[:-1], b[:-1])]
    return [x - min(r) for x in r]


def check(s, h):
    e, v = tuple(s['e']), tuple(h['v'])
    K = len(e)
    A = sum(e)
    D = (1 << A) - 3**K
    a, d = h['coefficients'], h['denominator']
    product = mul(a, form(e))
    need(all(x % d == 0 for x in product), 'exact quotient')
    product = tuple(x // d for x in product)
    q = norm_exponent(v) - min(x.bit_length() - 1 for x in product) - norm_exponent(e)
    invA = pow(A, -1, K)
    S = prefixes(e)
    V = prefixes(v)
    c = [Fraction() for _ in e]
    for j, g in enumerate(a):
        i = j * invA % K
        ex = S[i] + (j - A * i) // K + q
        c[i] = Fraction(g, d) * Fraction(2) ** ex
    need(sum(c) == 1, 'source-conditioned mass one')
    for i in range(K):
        coeff = []
        for j in range(K):
            Sj = sum(e[(j + k) % K] for k in range(i))
            coeff.append(c[j] * Fraction(2) ** (Sj - V[i]))
        need(sum(coeff) == 1, 'every full mass equation')
        y = sum(cc * s['xs'][(j + i) % K] for j, cc in enumerate(coeff))
        need(y == h['ys'][i], 'literal trace evaluation, every phase')
    den = lcm(*(x.denominator for x in c))
    need(gcd(den, D) == 1 or gcd(d, D) > 1, 'all D prime powers follow directly')
    caps = [(max(s['xs']) // x).bit_length() - 1 for x in s['xs']]
    bounded = []
    for j in range(K):
        r = heights(e, v[j:] + v[:j])
        if all(x <= y for x, y in zip(r, caps)):
            bounded.append(dict(shift=j, r=r))
    return dict(
        e=e,
        v=v,
        b=s['b'],
        E=s['E'],
        D=D,
        name=h['name'],
        amplitudes=[str(x) for x in c],
        amplitude_denominator=den,
        full_D_unit=gcd(den, D) == 1,
        source_rank=s['source_rank'],
        target_rank=h['rank'],
        bounded_alignments=bounded,
    )


def main():
    data = json.loads((HERE / 'quotients.json').read_text())
    stats = Counter()
    rows = []
    for s in data['all_lower']:
        for h in s['hits']:
            if not h['lower']:
                continue
            r = check(s, h)
            rows.append(r)
            stats['transports'] += 1
            stats['full_D_unit'] += r['full_D_unit']
            stats['no_bounded_height_alignment'] += not r['bounded_alignments']
            stats['E>1_full_D_unit'] += s['E'] > 1 and r['full_D_unit']
    (HERE / 'traces.json').write_text(
        json.dumps(dict(stats=stats, rows=rows), indent=1) + '\n'
    )
    print(dict(stats), flush=True)
    for r in rows:
        if r['b'] == 667:
            print(json.dumps(r), flush=True)


if __name__ == '__main__':
    main()
