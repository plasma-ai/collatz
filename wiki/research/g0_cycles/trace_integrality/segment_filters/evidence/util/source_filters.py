"""Exact source-conditioned filter test on the two retained fifth fixtures.

Rebuild every descending two-height repair, then solve the full polynomial
forcing equation. First test the stronger 6-local certificate; repair it by
allowing denominator primes coprime to the FULL determinant D. This is an
ordinary-safe certificate, not changed-forcing admission modulo a smaller E.
"""

from checks import require
from fractions import Fraction as F
from itertools import combinations, product
from math import gcd, lcm
from pathlib import Path
import json
import sympy as sp

from common import rho, prim_period
from segment_checks import Z, polynomial, states

ROOT = Path(__file__).resolve().parents[1] / "output"
ROOT.mkdir(parents=True, exist_ok=True)


def sixfree(n):
    for p in (2, 3):
        while n % p == 0:
            n //= p
    return n


def prefix(word):
    out = []
    s = 0
    for a in word:
        out.append(2**s)
        s += a
    return out


def act(coeff, vector, A):
    out = [F(0)] * len(vector)
    shifted = list(vector)
    for c in coeff:
        out = [x + c*y for x, y in zip(out, shifted)]
        shifted = shifted[1:] + [2**A * shifted[0]]
    return out


def run(tails):
    e = sum(([1, 1] + [2] * t for t in tails), [])
    w = sum(([2, 1, 2, 1] + [2] * (t - 2) for t in tails), [])
    K, A = len(e), sum(e)
    D = 2**A - 3**K
    b = D // gcd(D, rho(e, 3))
    xs, ys = states(e, b=b), states(w, b=b)
    require((all(x.denominator == 1 for x in xs)), 'source_filters: all((x.denominator == 1 for x in xs))')
    require((all(y.denominator == 5 for y in ys)), 'source_filters: all((y.denominator == 5 for y in ys))')
    W = prefix(w)
    C = [a*y for a, y in zip(W, ys)]
    sr = (prim_period(e), max(xs))
    G = sp.Poly(Z**K - 2**A, Z, domain=sp.QQ)
    Pw = polynomial(w).set_domain(sp.QQ)
    require((sp.gcd(Pw, G).degree() == 0), 'source_filters: sp.gcd(Pw, G).degree() == 0')
    inverse = sp.invert(Pw, G)
    h = [0]
    for a in w[:-1]:
        h.append(h[-1] + a)
    tested = 0
    words = {}
    for i, j in combinations(range(K), 2):
        for z, t in product(range(K-A, A-K+1), repeat=2):
            if z == t == 0:
                continue
            hh = list(h)
            hh[i] += z
            hh[j] += t
            v = tuple(hh[(a+1) % K] + (A if a+1 == K else 0) - hh[a]
                      for a in range(K))
            if min(v) < 1:
                continue
            tested += 1
            zz = states(v, b=b)
            if zz[0].denominator != 1:
                continue
            rank = (prim_period(v), max(zz))
            if rank[0] <= 1 or rank >= sr:
                continue
            words.setdefault(v, (zz, rank, dict(i=i, j=j, z=z, t=t)))
    rows = []
    for v, (zz, rank, change) in sorted(words.items(), key=lambda kv: kv[1][1]):
        # Target coordinates start at zero, exactly as the word does.
        Q = sp.rem(polynomial(v) * inverse, G)
        coeff = [F(Q.nth(j)) for j in range(K)]
        q = lcm(*(x.denominator for x in coeff))
        local = sixfree(q) == 1
        minus_two = sum(c * (-2)**j for j, c in enumerate(coeff))
        absorbing = local and sixfree((minus_two/5).denominator) == 1
        admission_denominator = lcm(q, (minus_two/5).denominator)
        full_D_safe = gcd(admission_denominator, D) == 1
        require((sp.rem(Q * Pw - polynomial(v), G).is_zero), 'source_filters: sp.rem(Q * Pw - polynomial(v), G).is_zero')
        require((all(zz[a].denominator == 1 and
                   3*zz[a] + b == 2**v[a]*zz[(a+1) % K] for a in range(K))), 'source_filters: all((zz[a].denominator == 1 and 3 * zz[a] + b == 2 ** v[a] * zz[(a + 1) % K] for a in range(K)))')
        V = prefix(v)
        H = [a*z for a, z in zip(V, zz)]
        require((act(coeff, W, A) == V), 'source_filters: act(coeff, W, A) == V')
        require((act(coeff, C, A) == H), 'source_filters: act(coeff, C, A) == H')
        rows.append(dict(word=v, rank=[rank[0], str(rank[1])], change=change,
                         coefficient_denominator=q, denominator_sixfree=sixfree(q),
                         value_at_minus_two=str(minus_two), local=local,
                         absorbing=absorbing, admission_denominator=admission_denominator,
                         full_D_safe=full_D_safe,
                         coefficients=list(map(str, coeff))))
    out = dict(tails=tails, K=K, A=A, b=b, E=D//gcd(D, b), tested=tested,
               descents=len(rows), local=sum(r['local'] for r in rows),
               absorbing=sum(r['absorbing'] for r in rows),
               full_D_safe=sum(r['full_D_safe'] for r in rows), rows=rows)
    print('source filter', tails, 'tested', tested, 'descents', len(rows),
          '6-local', out['local'], 'absorbing', out['absorbing'],
          'full-D-safe', out['full_D_safe'], flush=True)
    return out


def main():
    out = [run([4]), run([2, 3, 3, 4, 4])]
    require(([(r['tested'], r['descents']) for r in out] == [(70, 2), (1306, 18)]), "source_filters: [(r['tested'], r['descents']) for r in out] == [(70, 2), (1306, 18)]")
    require(([r['full_D_safe'] for r in out] == [2, 18]), "source_filters: [r['full_D_safe'] for r in out] == [2, 18]")
    require(({r['denominator_sixfree'] for r in out[1]['rows']} == {83}), "source_filters: {r['denominator_sixfree'] for r in out[1]['rows']} == {83}")
    (ROOT/'source_filters.json').write_text(json.dumps(out, indent=2)+'\n')


if __name__ == '__main__':
    main()
