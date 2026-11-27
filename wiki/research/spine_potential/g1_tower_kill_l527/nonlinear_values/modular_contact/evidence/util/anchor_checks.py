"""Exact exploratory checks of unit division and anchor-class scope."""
from __future__ import annotations

import json
from itertools import product
from math import gcd


def check(ok, message):
    if not ok:
        raise RuntimeError(message)


def mul(a, b):
    c = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            c[i + j] += x * y
    return c


def norm(a, b=1):
    return sum(abs(c) * b**i for i, c in enumerate(a))


def ev(a, z):
    return sum(c * z**i for i, c in enumerate(a))


def unit_search():
    # Exhaust the smallest box until one strict norm increase is found.
    for dq in range(1, 5):
        for q in product((-1, 0, 1), repeat=dq + 1):
            if q[0] == 0 or q[-1] != 1 or sum(q) % 2 == 0:
                continue
            for du in range(1, 7):
                for u in product((-1, 0, 1), repeat=du + 1):
                    if u[0] == 0 or u[-1] != 1:
                        continue
                    v = mul(q, u)
                    if norm(u) > norm(v):
                        check(gcd(*q) == 1, 'primitive divisor')
                        check(
                            norm(u) * norm(q) <= 2 ** (dq + du) * norm(v),
                            'Mahler bound',
                        )
                        return dict(Q=q, U=u, V=v, WU=norm(u), WV=norm(v))
    return None


def anchors():
    # Original integer 7; maximal odd runs start at these times.
    selected = (0, 4, 7, 11)
    x, S, carry = 7, 0, 0
    states = {}
    for t in range(12):
        if t in selected:
            states[t] = (x, S, carry)
            check(2**t * x == 3**S * 7 + carry, 'affine identity')
        if x % 2:
            carry = 3 * carry + 2**t
            S += 1
            x = (3 * x + 1) // 2
        else:
            x //= 2
    last_x, last_S, _ = states[11]
    shifted_seed = 7 + 2**12
    x = shifted_seed
    shifted = {}
    for t in range(12):
        if t in states:
            shifted[t] = x
            oldx, oldS, _ = states[t]
            check((x - oldx) % 3**oldS == 0, 'every earlier past class')
        x = (3 * x + 1) // 2 if x % 2 else x // 2
    check(shifted[11] == last_x + 2 * 3**last_S, 'last class is the sole modulus')
    check(all(v % 2 for v in shifted.values()), 'selected anchors stay odd')
    sum_S = sum(v[1] for v in states.values())
    check((shifted[11] - last_x) % 3**sum_S != 0, 'product modulus false')
    # Congruence divisibility is strictly broader than exact factor division.
    # At the next run after 7 -> 13: 2*(-13)-1=-27.
    check((-13 - 14) % 27 == 0, 'past bank class')
    check(ev([13, 1], -13) == 0, 'actual bank retained')
    check(ev([13, 1], 14) % 27 == 0, 'modular vanishing')
    check(2 * 13 + 1 != 0, 'z+13 is not divisible by 2z-1')
    return dict(
        states=states,
        shifted_seed=shifted_seed,
        shifted=shifted,
        last_modulus=3**last_S,
        false_product_modulus=3**sum_S,
        modular_source=[13, 1],
        modular_source_cost=26,
        divisor=27,
    )


def good_unit_counterexample():
    q = [1, 1, 0, -1, -1, -1, 0, 1, 1]
    u = [0] * 23
    for i, c in {
        0: -1,
        1: 1,
        2: -1,
        5: -1,
        6: 1,
        7: -1,
        15: 1,
        16: -1,
        17: 1,
        20: 1,
        21: -1,
        22: 1,
    }.items():
        u[i] = c
    v = [-1] + [0] * 29 + [1]
    check(mul(q, u) == v, 'cyclotomic unit quotient')
    check(ev(q, 1) == 1, 'unit at every odd bank')
    check(all(ev(v, z) % 8 == 0 for z in (1, 3, 5, 7)), 'uniform order three')
    check(ev(v, 3) % 16 == 8, 'order three is sharp on the odd ball')
    check(norm(v) == 2 and norm(u) == 12, 'goodness need not survive unit division')
    return dict(Q=q, U=u, V=v, T=3, b=1, original_gain=[4, 1], quotient_gain=[2, 3])


def factorial_content_loss():
    # z_1=(3z_0-1)/2. V(z)=product(2z+1-3j)/2, 0<=j<=2.
    v = [c // 2 for c in mul(mul([1, 2], [-2, 2]), [-5, 2])]
    # Clearing 2^3 gives 108*z_0*(z_0-1)*(z_0-2).
    q = [0, 216, -324, 108]
    for z0 in range(-20, 21):
        # Evaluate V((3z0-1)/2) after clearing denominators directly.
        direct = sum(c * (3 * z0 - 1) ** k * 2 ** (3 - k) for k, c in enumerate(v))
        check(direct == ev(q, z0), 'exact affine pullback')
        check(direct % 81 == 0, 'uniform 3-adic order four')
    check(
        gcd(*v) == 1 and gcd(*q) == 108,
        'coefficient content has only three factors of 3',
    )
    check(
        108 % 81 != 0, 'uniform value divisibility need not be coefficient divisibility'
    )
    # Degree D=3 loses exactly v_3(D!)=1. The Newton-basis proof is in the report.
    return dict(V=v, Q=q, degree=3, uniform_v3=4, content_v3=3)


if __name__ == '__main__':
    print(
        json.dumps(
            dict(
                unit_counterexample=unit_search(),
                good_unit_counterexample=good_unit_counterexample(),
                anchors=anchors(),
                factorial_content_loss=factorial_content_loss(),
            ),
            indent=2,
        )
    )
