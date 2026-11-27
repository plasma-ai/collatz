"""Correct primitive shadow transport and full-pd shadow-height counterexamples.

The full-pd examples are certified using an unconditional infinite-tail bound;
no convergence assertion is needed. Each finite source is kept unchanged.
"""

from literal import output_path

from fractions import Fraction as F
from math import gcd
import json
import random
from kappa import history, quality, v


def need(ok, why):
    if not ok:
        raise AssertionError(why)


def pd_excursion(m):
    h = 5 * m
    u = (5 * pow(9**m, -1, 2 ** (2 * m))) % 2 ** (2 * m)
    b = 8**m * u - 5
    n = b + 2**h
    need(u % 2 == 1 and 0 < u < 4**m and b > 0, 'ordinary positive sources')
    hs = history(n, h)
    bs = history(b, h)
    word = [z[1] % 2 for z in hs[:-1]]
    need(word == [1, 1, 0] * m + [0] * (2 * m), 'literal whole word')
    need(word == [z[1] % 2 for z in bs[:-1]], 'same shadow word')
    need(v(n + 1, 2) == v(b + 1, 2) == 2, 'bounded current depth')
    for seq in (hs, bs):
        need(
            all(3 * v(z[1] + 1, 2) - 2 * z[0] <= 6 for z in seq[:-1]),
            'every observed depth is paid',
        )
        # D(x) <= 3 log_2(x+1), proved from T^j(x)+1 <= (3/2)^j(x+1)
        # and (27/32)^j <= 1. The exact cube inequality pays the whole tail.
        need((seq[-1][1] + 1) ** 3 <= 2 ** (2 * h + 6), 'unobserved infinite tail paid')
    Q = F(2**h, 1 + b)
    need(Q > 1, 'the same original ray has uniformly good quality')
    peak = bs[3 * m][1]
    need(peak == 9**m * u - 5, 'known peak')
    need(peak * 8**m > b * 9**m, 'unbounded relative shadow excursion')
    need(bs[-1][1] < b and hs[-1][1] < n, 'small end price and actual floor exit')
    need(all(z[1] >= n for z in hs[: 3 * m + 1]), 'whole original floor through peak')
    for (t, X, s, C), (_, Y, _, _) in zip(hs, bs):
        need(X - Y == 3**s * 2 ** (h - t), 'same original ray evaluation at every cut')
        qr, ray = quality(n, t, X, s, C, 1, -Y)
        need(qr == Q and ray == (1, -b), 'quality and original ray never changed')
    return dict(
        m=m,
        n=n,
        b=b,
        u=u,
        precision=h,
        Q=Q,
        peak=peak,
        peak_over_initial=F(peak, b),
        end_price=bs[-1][1],
        next_state=hs[-1][1],
        first_exit=next(z[0] for z in hs if z[1] < n),
    )


def primitive_shadow_tests():
    rng = random.Random(20261029)
    counts = {3: 0, 5: 0}
    for p in (3, 5):
        for _ in range(300):
            n = rng.randrange(1, 2**25)
            t = rng.randrange(0, 40)
            hs = history(n, t + 40, p)
            _, X, s, C = hs[t]
            c = (rng.randrange(1, 30) * 2 + 1) * p ** rng.randrange(0, 6)
            beta = rng.randrange(1, 30)
            d = (-c * X) % 2**beta
            if gcd(c, d) != 1 or c * X + d == 0:
                continue
            beta = v(c * X + d, 2)
            hs = history(n, t + beta, p)
            m = -d
            o = 0
            source_ray = quality(n, t, X, s, C, c, d, p)[1]
            for j in range(beta + 1):
                _, Xj, sj, Cj = hs[t + j]
                g = gcd(c, m)
                need(g == p ** min(v(c, p), o), 'complete primitive shadow gcd')
                need(
                    c * Xj - m == p**o * ((c * X + d) // 2**j), 'exact shadow identity'
                )
                qr, ray = quality(n, t + j, Xj, sj, Cj, c // g, -m // g, p)
                need(ray == source_ray, 'primitive original ray after p-content')
                if j < beta:
                    need((m % 2) == (Xj % 2), 'same literal parity')
                    if Xj % 2:
                        m = (p * m + c) // 2
                        o += 1
                    else:
                        m //= 2
            counts[p] += 1
    # A real primitive-content counterexample to an unqualified p-heavy claim.
    need(quality(1, 0, 1, 0, 0, 3, 1)[0] == 1, 'good initial operator')
    need(quality(1, 2, 1, 1, 1, 1, 0)[1] == (3, 1), 'after two letters: (3,0) -> (1,0)')
    return counts


if __name__ == '__main__':
    checks = primitive_shadow_tests()
    family = [pd_excursion(m) for m in (1, 2, 4, 8, 16, 32, 64)]
    out = dict(primitive_shadow_checks=checks, full_pd_family=family)
    output_path('window_attack.json').write_text(
        json.dumps(out, default=str, indent=2) + '\n'
    )
    print(
        json.dumps(
            {
                'primitive_shadow_checks': checks,
                'family': [
                    {
                        'm': r['m'],
                        'precision': r['precision'],
                        'source_bits': r['n'].bit_length(),
                        'peak_ratio': float(r['peak_over_initial']),
                        'floor_exit': r['first_exit'],
                    }
                    for r in family
                ],
            }
        )
    )
