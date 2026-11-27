"""Exact refutation test for a source's initial-bank product envelope.

If R<=R0, Q_i<=n and P_i>=1 force every P_i<=n^2 R0. Exhausting that
FINITE local box therefore excludes the proposed envelope for every bank,
including unbounded future literal banks. No floating-point cutoff is used.
"""

from literal import output_path

from fractions import Fraction as F
from math import gcd
import json
import joint_potential as p
import potential_initial as init


def primitive(z, a, b):
    A = a * 3 ** z['s']
    B = a * z['C'] + b * 2 ** z['t']
    g = gcd(A, B)
    A //= g
    B //= g
    E = A * z['n'] + B
    if not E:
        return None
    nu = p.order(E, 2)
    Q = F(2**nu, A + abs(B))
    return dict(
        local=(a, b),
        ray=(A, B),
        Q=Q,
        nu=nu,
        price=max(a, abs(b)),
        cost=F(max(a, abs(b))) / Q,
    )


def exclude(n, T, R0):
    hs, D = p.j.complete_history(n)
    z = hs[T]
    p.j.need(D[T] == 3 * p.j.order(z['x'] + 1, 2), 'actual full-pd cut')
    p.j.need(min(y['x'] for y in hs[: T + 1]) >= n, 'unchanged source whole floor')
    bound = (n * n * R0).numerator // (n * n * R0).denominator
    best = []
    count = 0
    zero = 0
    for a in range(1, bound + 1):
        for b in range(-bound, bound + 1):
            if gcd(a, b) != 1:
                continue
            r = primitive(z, a, b)
            if r is None:
                zero += 1
                continue
            count += 1
            p.j.need(r['Q'] <= n, 'ordinary integer quality ceiling')
            p.offer(best, r)
    p.j.need(len(best) == 2, 'two distinct rows in checked box')
    product = best[0]['cost'] * best[1]['cost']
    return dict(
        n=n,
        T=T,
        X=z['x'],
        depth=p.j.order(z['x'] + 1, 2),
        R0=R0,
        price_bound=bound,
        primitive_rows=count,
        source_zero_rows=zero,
        box_min_product=product,
        box_first_two=best,
        excluded=product > R0,
    )


if __name__ == '__main__':
    first = init.initial(31)
    p.j.need(first['first'] == 8 and first['R'] == F(65, 512), 'literal initial budget')
    hs, D = p.j.complete_history(31)
    out = []
    for T in range(9, first['floor_exit']):
        if D[T] != 3 * p.j.order(hs[T]['x'] + 1, 2):
            continue
        rec = exclude(31, T, first['R'])
        out.append(rec)
        if rec['excluded']:
            break
    p.j.need(out[-1]['excluded'], 'initialization envelope is refuted')
    # Keep the same shallow-depth bound as the initial cut.
    shallow = exclude(31, 12, first['R'])
    p.j.need(
        shallow['depth'] == 2 and shallow['excluded'], 'same-depth envelope also fails'
    )
    out.append(shallow)
    result = dict(initial=first, checks=out)
    output_path('potential_envelope.json').write_text(
        json.dumps(result, default=str, indent=2) + '\n'
    )
    print(json.dumps(result, default=str))
