"""Exact finite controls for the ceiling-path attack; no orbit exclusion."""

from paths import OUT, SLOW_PATH
from checks import require
import itertools
import json
import math
import random
from decimal import Decimal, localcontext

rng = random.Random(20261028)


def floor_limit(k):
    # Largest c with c**1000 <= 2**(951*k), with an exact certificate.
    target = 1 << (951 * k)
    with localcontext() as ctx:
        ctx.prec = 160
        guess = int(Decimal(2) ** (Decimal(951 * k) / 1000))
    while guess**1000 > target:
        guess -= 1
    while (guess + 1)**1000 <= target:
        guess += 1
    return guess


LIMIT = {k: floor_limit(k) for k in range(2, 401)}
print('Exact thresholds certified', flush=True)


def follow(m, word):
    cs = []
    for d, k in word:
        c = (-3**d * m) % (1 << k)
        cs.append(c)
        m = (3**d * m + c) >> k
    return m, tuple(cs)


def counts(m, klo, khi, dmax_factor=1):
    all_hits = unit_hits = 0
    low_product_hits = 0
    for k in range(klo, khi + 1):
        product = 3 * m
        for d in range(2, dmax_factor * k + 1):
            product *= 3
            c = (-product) % (1 << k)
            if not 0 < c <= LIMIT[k]:
                continue
            all_hits += 1
            low_product_hits += product < (1 << k)
            n = (product + c) >> k
            if math.gcd(c * n, 6) == 1:
                unit_hits += 1
    return [all_hits, unit_hits, low_product_hits]


def main():
    out = {}
    words = list(itertools.product([(1, 2), (2, 3), (3, 2), (2, 4), (1, 3)], repeat=3))
    for w in words:
        n = sum(k for _, k in w)
        imgs = [follow(m, w)[1] for m in range(1 << n)]
        require(len(set(imgs)) == 1 << n, 'ceiling_tests: len(set(imgs)) == 1 << n')
        actual = sum(all(0 < c <= LIMIT[k] for c, (_, k) in zip(cs, w)) for cs in imgs)
        expected = math.prod(LIMIT[k] for _, k in w)
        require(actual == expected, 'ceiling_tests: actual == expected')
    out['bijection_words'] = len(words)
    print('Bijection and exact cylinder counts certified', flush=True)

    # The envelope is cumulative: D_i need not be bounded by K_i.
    saved = json.loads(SLOW_PATH.read_text())
    edges = [(r['D'], r['K'], int(r['C'])) for r in saved['sequence']]
    banks = [1]
    nclock = sclock = 0
    d_excess = []
    for i, (d, k, c) in enumerate(edges):
        n, rem = divmod(3**d * banks[-1] + c, 1 << k)
        require(rem == 0 and math.gcd(n * banks[-1] * c, 6) == 1, 'ceiling_tests: rem == 0 and math.gcd(n * banks[-1] * c, 6) == 1')
        require(c <= LIMIT[k], 'ceiling_tests: c <= LIMIT[k]')
        nclock += k
        sclock += d
        require(n * (1 << nclock) <= (1 << 20) * 3**nclock, 'ceiling_tests: n * (1 << nclock) <= (1 << 20) * 3 ** nclock')
        if d > k + 13:
            d_excess.append([i, d, k])
        banks.append(n)
    out['replay'] = dict(edges=len(edges), N=nclock, S=sclock,
                         terminal_bits=banks[-1].bit_length(), D_excess=d_excess[:5])

    # Same finite search box at every bank; all counts are exact.
    rows = []
    for i in [0, 1, 2, 4, 8, 16, 32, 64, 128, 256]:
        m = banks[i]
        same_size = []
        for _ in range(32):
            bits = m.bit_length()
            b = 0
            while math.gcd(b, 6) != 1:
                b = rng.randrange(1 << (bits - 1), 1 << bits)
            same_size.append(counts(b, 120, 260))
        residue_controls = []
        for _ in range(32):
            b = 0
            while math.gcd(b, 6) != 1:
                b = rng.randrange(1 << 399, 1 << 400)
            residue_controls.append(counts(b, 120, 260))
        rows.append(dict(index=i, bits=m.bit_length(), actual=counts(m, 120, 260),
                         same_size_totals=[sum(r[j] for r in same_size) for j in range(3)],
                         large_control_totals=[sum(r[j] for r in residue_controls) for j in range(3)],
                         control_count=32))
        print(json.dumps(rows[-1]), flush=True)
    out['propagation'] = rows

    # Exact affine lift after a fixed toll vector; one positive integer
    # extension can realize every next toll, irrespective of the past vector.
    w = [(d, k) for d, k, _ in edges[:2]]
    n = sum(k for _, k in w)
    s = sum(d for d, _ in w)
    m, old = follow(1, w)
    lift_rows = []
    d, k = 7, 40
    for c in [1, (1 << k) - 1]:
        u = ((-c - 3**d * m) * pow(3, -(s + d), 1 << k)) % (1 << k)
        source = 1 + (1 << n) * u
        new_m, new_old = follow(source, w)
        require(new_old == old and new_m == m + 3**s * u, 'ceiling_tests: new_old == old and new_m == m + 3 ** s * u')
        _, new_c = follow(new_m, [(d, k)])
        require(new_c == (c,), 'ceiling_tests: new_c == (c,)')
        lift_rows.append(dict(toll=c, source=str(source), lift=str(u)))
    out['conditional_lifts'] = dict(prefix=w, next_clock=[d, k], witnesses=lift_rows)

    # A uniform no-hit assertion over all banks is false at arbitrarily
    # large clocks. This constructs only one edge, not a compatible chain.
    uniform = []
    for k in [40, 100, 400]:
        d = 2
        m = (-pow(3, -d, 1 << k)) % (1 << k)
        while math.gcd(m, 6) != 1 or math.gcd((3**d*m+1) >> k, 6) != 1:
            m += 1 << k
        nxt, rem = divmod(3**d*m+1, 1 << k)
        require(rem == 0 and math.gcd(m*nxt, 6) == 1, 'ceiling_tests: rem == 0 and math.gcd(m * nxt, 6) == 1')
        uniform.append(dict(D=d, K=k, C=1, m=str(m), next=str(nxt)))
    out['uniform_countercontrols'] = uniform

    # Correct weighted word count using only S <= N+b.
    # Numerical values are diagnostics; the analytic formula proves decay.
    rho = .049
    sig = .01
    out['weighted_bound'] = [dict(k=k, f=2**(-2*sig) / (1-2**(-sig)) *
                                      2**(-(rho-sig)*k) / (1-2**(-(rho-sig))))
                             for k in [200, 250, 300, 320, 350, 400]]
    (OUT / 'ceiling_results.json').write_text(json.dumps(out, indent=2) + '\n')
    print(json.dumps(out, indent=2), flush=True)


if __name__ == '__main__':
    main()
