"""Test primitive-toll separation and its near-sharp exceptional banks."""

from paths import OUT, SLOW_PATH
from checks import require
import json
import math
import random

from ceiling_tests import LIMIT

rng = random.Random(1841997)


def hits(m, k, end):
    out = []
    prod = m * 3
    for d in range(2, end + 1):
        prod *= 3
        c = (-prod) % (1 << k)
        if 0 < c <= LIMIT[k] and c % 3:
            nxt = (prod + c) >> k
            if nxt % 2:
                out.append((d, c, nxt))
    return out


def construct_pair(k, h=2):
    lim = LIMIT[k]
    t = 1
    # A comfortable margin permits an odd, prime-to-three c1 and c2.
    while 3**t * lim < 4 * (1 << k):
        t += 1
    target = 2 * (1 << k)
    c1 = (target + 3**t - 1) // 3**t
    while math.gcd(c1, 6) != 1:
        c1 += 1
    c2 = 3**t * c1 - target
    require(0 < c1 <= lim and 0 < c2 <= lim, 'primitive_spacing: 0 < c1 <= lim and 0 < c2 <= lim')
    require(math.gcd(c1 * c2, 6) == 1, 'primitive_spacing: math.gcd(c1 * c2, 6) == 1')
    m = (-c1 * pow(3, -h, 1 << k)) % (1 << k)
    while math.gcd(m, 6) != 1 or ((3**h * m + c1) >> k) % 2 != 1:
        m += 1 << k
    n1 = (3**h * m + c1) >> k
    n2 = 3**t * n1 - 2
    require(math.gcd(n1 * n2, 6) == 1, 'primitive_spacing: math.gcd(n1 * n2, 6) == 1')
    require(3**h * m + c1 == (1 << k) * n1, 'primitive_spacing: 3 ** h * m + c1 == (1 << k) * n1')
    require(3**(h+t) * m + c2 == (1 << k) * n2, 'primitive_spacing: 3 ** (h + t) * m + c2 == (1 << k) * n2')
    require(h+t <= k, 'primitive_spacing: h + t <= k')
    # Same source bank, same K, two genuinely primitive small-toll edges.
    return dict(K=k, m=str(m), first=[h, str(c1), str(n1)],
                second=[h+t, str(c2), str(n2)], gap=t)


def main():
    checks = 0
    maximum = []
    for k in [16, 24, 40, 64, 100, 200, 400]:
        most = 0
        for _ in range(100):
            m = rng.getrandbits(k + 20) | 1
            if m % 3 == 0:
                m += 2
            hs = hits(m, k, 2*k)
            most = max(most, len(hs))
            for (d1, c1, n1), (d2, c2, n2) in zip(hs, hs[1:]):
                t = d2-d1
                # Odd output banks force an even, nonzero wrap count.
                wrap, rem = divmod(3**t * c1 - c2, 1 << k)
                require(rem == 0 and wrap >= 2 and wrap % 2 == 0, 'primitive_spacing: rem == 0 and wrap >= 2 and (wrap % 2 == 0)')
                require(n2 == 3**t*n1-wrap, 'primitive_spacing: n2 == 3 ** t * n1 - wrap')
                require(3**t * c1 > 2 * (1 << k), 'primitive_spacing: 3 ** t * c1 > 2 * (1 << k)')
                # Therefore a*t > .049*K + 1, certified without logs.
                require(3**(1000*t) > 1 << (49*k + 1000), 'primitive_spacing: 3 ** (1000 * t) > 1 << 49 * k + 1000')
                checks += 1
        maximum.append([k, most])
    rows = [construct_pair(k) for k in [100, 200, 400]]
    for row in rows:
        k = row['K']
        hs = hits(int(row['m']), k, k)
        require(len(hs) >= 2, 'primitive_spacing: len(hs) >= 2')
        row['all_primitive_hits_D_le_K'] = len(hs)
    result = dict(separation_checks=checks, sampled_maxima=maximum,
                  near_sharp_countercontrols=rows)
    (OUT / 'spacing_results.json').write_text(json.dumps(result, indent=2)+'\n')
    print(json.dumps(result, indent=2), flush=True)


if __name__ == '__main__':
    main()
