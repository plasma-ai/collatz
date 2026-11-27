"""Exact infimum of coefficient price divided by arbitrary odd output scalar.
Fixed original and fixed primitive direction. All three-column supports are
examined, with the actual largest prefix clock charged. This is an exact LP
calculation, not an integer optimum or a cofinal source estimate.
"""
from shared import need, OUTPUT
from fractions import Fraction as F
from itertools import combinations, product
from math import gcd, lcm
from pathlib import Path
import json
from first_return_price import prefixes, near_odd
from full_content_transport import rounding, raw_output

def det(a, b, c):
    return a[0] * (b[1] * c[2] - b[2] * c[1]) - b[0] * (a[1] * c[2] - a[2] * c[1]) + c[0] * (a[1] * b[2] - a[2] * b[1])

def calc(z, T, end, N):
    ps, ys = prefixes(z, end + 1)
    p = min(near_odd(F(-2 ** N, z)), key=lambda p: abs(p) + abs(-2 ** N - z * p))
    target = (0, p, -2 ** N)
    cols = [(ps[t][0] * z + ps[t][1], ps[t + 1][0], ps[t + 1][0] * z + ps[t + 1][1]) for t in range(T, end + 1)]
    best = None
    count = 0
    for inds in combinations(range(len(cols)), 3):
        a, b, c = [cols[i] for i in inds]
        D = det(a, b, c)
        if not D:
            continue
        count += 1
        xs = [F(det(target, b, c), D), F(det(a, target, c), D), F(det(a, b, target), D)]
        need(all((sum((x * col[h] for x, col in zip(xs, [a, b, c]))) == target[h] for h in range(3))), 'odd_scalar_envelope: all((sum((x * col[h] for x, col in zip(xs, [a, b, c]))) == target[h] for h in range(3)))')
        active = [i for i, x in zip(inds, xs) if x]
        j = max(active)
        K = sum(ps[T + j + 1])
        cost = sum(map(abs, xs))
        score = K * cost
        if best is None or score < best[0]:
            best = (score, inds, xs, j, K, cost)
    score, inds, xs, j, K, cost = best
    a, b, c = [cols[i] for i in inds]
    dual = None
    for zero_signs in product([-1, 1], repeat=sum((not x for x in xs))):
        it = iter(zero_signs)
        signs = [1 if x > 0 else -1 if x < 0 else next(it) for x in xs]
        rows = list(zip(a, b, c))
        D = det(*rows)
        y = [F(det(signs, rows[1], rows[2]), D), F(det(rows[0], signs, rows[2]), D), F(det(rows[0], rows[1], signs), D)]
        if all((abs(sum((u * v for u, v in zip(y, col)))) <= 1 for col in cols[:j + 1])):
            dual = y
            break
    need(dual is not None, 'odd_scalar_envelope: dual is not None')
    need(sum((u * v for u, v in zip(dual, target))) == cost, 'odd_scalar_envelope: sum((u * v for u, v in zip(dual, target))) == cost')
    Q = F(2 ** N, abs(p) + abs(-2 ** N - z * p))
    envelope = F(2 ** N) / score
    need(envelope <= Q <= z, 'odd_scalar_envelope: envelope <= Q <= z')
    den = lcm(*(x.denominator for x in xs))
    integer_coefficients = [int(den * x) for x in xs]
    if den % 2:
        cs = [0] * len(cols)
        for i, c in zip(inds, integer_coefficients):
            cs[i] = c
        f0 = raw_output(ps, T, cs, 0)
        f1 = raw_output(ps, T, cs, 1)
        need(f0[0] * z + f0[1] == 0 and f0[0] % 2, 'odd_scalar_envelope: f0[0] * z + f0[1] == 0 and f0[0] % 2')
        need(f1 == (den * p, den * (-2 ** N - z * p)) and gcd(*f1) == den, 'odd_scalar_envelope: f1 == (den * p, den * (-2 ** N - z * p)) and gcd(*f1) == den')
        need(sum(map(abs, integer_coefficients)) == den * cost, 'odd_scalar_envelope: sum(map(abs, integer_coefficients)) == den * cost')
    return dict(z=z, T=T, end=end, N=N, actual_end=T + j, support=[T + i for i in inds], coefficients=list(map(str, xs)), integer_coefficients=integer_coefficients, dual=list(map(str, dual)), price_over_scalar=str(cost), scalar_denominator=den, denominator_is_odd=bool(den % 2), endpoint_norm=K, envelope=str(envelope), Q=str(Q), nonsingular_triples=count)

def main():
    cases = [(61356, 0, 5, 42), (61356, 0, 26, 42), (69026, 0, 4, 41), (69026, 0, 25, 41), (4592, 0, 34, 50), (6812, 0, 21, 37), (397066, 0, 33, 49), (695043993217074413482397858526745180, 126, 133, 152), (695043993217074413482397858526745180, 126, 136, 152)]
    result = []
    for case in cases:
        r = calc(*case)
        result.append(r)
        print(json.dumps(r), flush=True)
    (OUTPUT / 'odd_scalar_envelope.json').write_text(json.dumps(result, indent=2) + '\n')
    print('PASS', len(result), 'exact price envelopes and dual certificates', flush=True)
if __name__ == '__main__':
    main()
