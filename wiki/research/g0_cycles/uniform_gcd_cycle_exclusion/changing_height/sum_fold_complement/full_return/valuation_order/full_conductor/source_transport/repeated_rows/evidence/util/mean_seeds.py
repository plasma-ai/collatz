"""Targeted complete seed tests of the mean-excursion valuation supplier.

This checks exactly nine declared diagnostic denominators.
All-output Gamma differs from the held eligible-output Lambda.
"""
import json
from pathlib import Path


def need(ok, message):
    if not ok:
        raise ArithmeticError(message)


def v2(x):
    need(x > 0, 'positive numerator')
    return (x & -x).bit_length() - 1


def order2(d):
    v, k = 2 % d, 1
    while v != 1:
        v = 2 * v % d
        k += 1
        need(k <= d, 'order termination')
    return k


def inspect(d):
    seen = set()
    best = -1
    eligible = -1
    witness = None
    for seed in range(1, (d - 1) // 3 + 1, 2):
        first = d - 3 * seed
        need(first > 0, 'strict crossing seed')
        Y = first >> v2(first)
        path = []
        while Y not in seen:
            seen.add(Y)
            need(len(seen) <= 5000000, 'declared cap; exhaustion is not closure')
            path.append(Y)
            num = 3 * Y + d
            ell = v2(num)
            out = num >> ell
            if ell > best:
                best = ell
                witness = dict(seed=seed, path=path.copy(), terminal_Y=Y,
                               valuation=ell, odd_output=out, eligible=3 * out >= d)
            if 3 * out >= d:
                eligible = max(eligible, ell)
            Y = out
    need(all(((3 * y + d) >> v2(3 * y + d)) in seen for y in seen), 'complete orbit union closed')
    H = order2(d)
    need(best <= 2 * H + 1, 'first-test doubled-order supplier')
    need(witness is not None, 'inhabited seed union')
    # Independently replay the retained witness from its own crossing seed.
    num = d - 3 * witness['seed']
    y = num >> v2(num)
    for expected in witness['path']:
        need(y == expected, 'exact retained path')
        num = 3 * y + d
        ell = v2(num)
        y = num >> ell
    need((ell, y) == (best, witness['odd_output']), 'exact terminal valuation')
    return dict(d=d, order=H, Gamma=best, Lambda=eligible, vertices=len(seen),
                Gamma_le_order_plus_one=best <= H + 1, witness=witness)


def main():
    rows = [inspect(d) for d in (5, 19, 31, 127, 3949, 4933, 5461, 8191, 26777)]
    need([row['d'] for row in rows if not row['Gamma_le_order_plus_one']] == [127, 5461, 8191],
         'the stronger all-output comparison is false at the declared exact denominators')
    data = dict(rows=rows, scope='complete S(d) only at the nine listed d; Gamma<=2*ord_d(2)+1 remains open uniformly')
    return data


if __name__ == '__main__':
    print(json.dumps(main(), indent=2))
