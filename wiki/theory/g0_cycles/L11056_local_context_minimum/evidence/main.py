"""Finite author evidence for L11056 and its scoped context controls.

From repository root:
uv run --no-sync python -O wiki/theory/g0_cycles/L11056_local_context_minimum/evidence/main.py

Reads the literal L2729 anticycle and local exact block orders. Recomputes
maps, all prefixes, primitive counts, the complete small base, constants,
selected context divisors and all-root mass bounds, plus six native controls.
Exact integers/gmpy2 rationals; under a minute, 1 GiB, no writes. Does not
verify L2921/L2920 or turn finite tests into an infinite supplier.
"""

import json
import math
from itertools import product
from pathlib import Path

import gmpy2 as g

from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent
CHECKER = Checker(quiet=True)
P0, Q0, R0 = g.mpz(3)**27, g.mpz(265188496472939), g.mpz(2)**43
P1, Q1, R1 = 3*P0, g.mpz(660012150190657), 2*R0
BLOCKS = ((P0, Q0, R0), (P1, Q1, R1))
G = g.mpz(2)**17*g.mpz(3)**31


def need(ok, label):
    if not CHECKER.check(label, bool(ok)):
        raise ValueError(label)


def phases(order):
    pn, rn, N = g.mpz(1), g.mpz(1), g.mpz(0)
    for bit in order:
        p, q, r = BLOCKS[bit]
        N, pn, rn = p*N+q*rn, p*pn, r*rn
    D = rn-pn
    if D <= 0:
        return [], D
    values = [N]
    for bit in order:
        p, q, r = BLOCKS[bit]
        z = p*values[-1]+q*D
        need(z % r == 0, 'exact ordinary-denominator S transport')
        values.append(z//r)
    need(values[-1] == values[0], 'complete rational S closure')
    return values[:-1], D


def block_data():
    source = HERE.parents[1]/'L2729_one_exception_s_conductor/evidence/assets/anticycle.json'
    raw = json.loads(source.read_text())
    need(len(raw['states']) == 17 and len(raw['alpha']) == 16,
         'complete literal anticycle')
    need(raw['states'][0] == [4, 15] and raw['states'][-1] == [-4, -15],
         'exact reflected endpoints')
    for extra, expected in zip((11, 12), BLOCKS):
        states = [raw['states'][0]]*extra+raw['states']
        alphas = [1]*extra+raw['alpha']
        p, q, r = g.mpz(1), g.mpz(0), g.mpz(1)
        cx, cy = g.mpq(1, 2), g.mpq(1, 32)
        coefficients, exponents = [cx, cy], []
        for (h, u), (hh, uu), a in zip(states, states[1:], alphas):
            e = a+max(-hh, 0)-max(-h, 0)
            ee = a+max(hh, 0)-max(h, 0)
            need(e >= 1 and ee >= 1, 'positive paired physical exponents')
            need(2**a*uu == 3*u+2**max(-h, 0)-2**max(h, 0),
                 'same-source ordinary U edge')
            cx, cy = 3*cx/2**e, 3*cy/2**ee
            coefficients.extend((cx, cy))
            exponents.extend((e, ee))
            p, q, r = 3*p, 3*q+(1+2**abs(h))*r, 2**a*r
        need((p, q, r) == expected, 'literal S block map')
        need(min(coefficients) > g.mpq(1, 64), 'every physical prefix coefficient')
        need(exponents.count(7) == 1, 'one exponent seven per paired block')
    positive = []
    for J in (1, 3):
        for order in product((0, 1), repeat=J):
            values, D = phases(order)
            if D > 0:
                need(values[0] % D != 0, 'nonordinary complete small-base word')
                positive.append(order)
    need(positive == [(0,), (0, 0, 0), (0, 0, 1), (0, 1, 0), (1, 0, 0)],
         'complete positive one- and three-block base')


def constants():
    p, q, r = BLOCKS[0]
    P, Q, R = BLOCKS[1]
    c = g.mpq(Q, P-R)
    need(Q == 17*p+2*q, 'B is A following the fixed loop')
    need((p-r)*Q-(P-R)*q == -G*26852353, 'common smooth commutator')
    need(0 < c < 126 and q+c*(r-p) > 0, 'positive shifted forcing')
    need(p < r and P > R and P < 2*R, 'growth sector')
    need(3**139 > 2**220 and 3**58 > 2**91, 'context divisor constants')
    need(r**333 < 2**69*p**333 and P**179 < 2**69*R**179,
         'large local-window growth constants')
    need(r**3 < 2*p**3 and 64+15+126 < 2**8, 'small-window and prefix constants')
    need(56*513 < 2**15 and 35+2*170 == 375,
         'conditional finite-period exponent comparisons')
    need(r**5 > 2*p**5 and P**3 > 2*R**3, 'uniform-growth ceiling constants')
    need(G < 2**67 and 3**28 < 2**45, 'transport-divisor upper constants')
    need(45*9-2**9//8 == 341 and 45-2**8//8 > 0 and 45-2**9//8 < 0,
         'uniform-window maximum exponent')


def context(order, i, before, after):
    return tuple(order[(i+k) % len(order)] for k in range(-before, after))


def orders():
    rows = json.loads((HERE/'assets/orders.json').read_text())
    need(len(rows) == 9, 'nine exact rational controls')
    for row in rows:
        order, J, m = row['order'], row['J'], row['m']
        need(len(order) == J and all(x in (0, 1) for x in order) and sum(order) == m,
             'literal order and counts')
        t, a = 27*J+m, 43*J+m
        need(J % 2 == 1 and math.gcd(J, 2*t) == 1,
             'primitive physical word by exponent-seven count')
        need(P0**J*3**m < R0**J*2**m and P0**J*3**(m+1) > R0**J*2**(m+1),
             'positive mechanical cell with exact count')
        if row['label'].startswith('mechanical'):
            need(order == [(k+1)*m//J-k*m//J for k in range(J)],
                 'literal mechanical order')
        values, D = phases(order)
        need(D > 0 and values[0] % D != 0, 'positive closure and absent ordinary S')
        need(len(set(values)) == J, 'distinct boundary S values')
        need(all((values[(i+1) % J]-values[i]) % G == 0 for i in range(J)),
             'global common congruence on the rational numerator')
        i, j = row['pair']
        before, after = row['context_before'], row['context_after']
        need(0 <= i < J and 0 <= j < J and i != j, 'distinct selected pair')
        need(context(order, i, before, after) == context(order, j, before, after),
             'literal shared context in both directions')
        F = 43*after+sum(order[(i+k) % J] for k in range(after))
        B = 27*before+sum(order[(i-k-1) % J] for k in range(before))
        divisor = G*2**F*3**B
        difference = values[i]-values[j]
        need(difference != 0 and difference % divisor == 0,
             'nonzero context-divisible numerator')
        root = min(range(J), key=lambda k: values[k])
        back, forward = row['window_back'], row['window_forward']
        selected = {(root+k) % J for k in range(-back, forward+1)}
        need(len(selected) == back+forward+1 > 2**(before+after),
             'sufficient distinct selected boundaries')
        need(i in selected and j in selected, 'pair lies in the local interval')
        c = g.mpq(Q1, P1-R1)
        gamma = max(g.mpq(R0, P0)**back, g.mpq(P1, R1)**forward)
        need(all(g.mpq(values[k], D)+c <= gamma*(g.mpq(values[root], D)+c)
                 for k in selected), 'local two-direction growth bound')
        lower = (g.mpq(min(values), D)-15)/64
        scalar = g.mpz(row['scalar_bound'])
        need(lower > 0 and scalar > 0, 'positive physical scale bounds')
        need((3*scalar+1)**(2*t) < g.mpz(2)**(2*a)*scalar**(2*t),
             'exact scalar product certificate')
        mass = max(g.mpq(1), scalar/lower)*g.mpq(values[i]+values[j], D*divisor)
        need(mass < 1, 'strict paired majorant at every surviving root')
        if row['label'] == 'ramps-3001':
            need(max(values) > 2**31*min(values) and mass < g.mpq(234, 10**133),
                 'wide excursion and its all-root repair')
        if row['label'] == 'ramps-1003':
            need(max(values) > 2**10*min(values) and mass < g.mpq(322, 10**133),
                 'second wide excursion and its all-root repair')
        if row['label'] == 'shuffled-503':
            need(max(values) > 5*min(values) and mass < g.mpq(835, 10**120),
                 'shuffled spread failure and its all-root repair')
            factors = {tuple(order[(i+k) % J] for k in range(500)) for i in range(J)}
            need(len(factors) == J, 'shuffled order also fails mechanical factor complexity')
            swap = order[:]
            pos = next(k for k in range(J-1) if order[k] != order[k+1])
            swap[pos], swap[pos+1] = swap[pos+1], swap[pos]
            changed, same_D = phases(swap)
            need(same_D == D and (changed[0]-values[0]) % D != 0,
                 'full-U block swap changes the complete S residue')


def native_controls():
    for mu, forcing, start in ((3, -1, 1), (3, -1, 5), (3, -1, 17),
                               (5, 1, 1), (5, 1, 13), (5, 1, 17)):
        xs, es, x = [], [], start
        while x not in xs:
            xs.append(x)
            z = mu*x+forcing
            e = g.bit_scan1(g.mpz(z))
            need(z > 0 and e >= 1, 'native positive accelerated step')
            es.append(e)
            x = z >> e
        need(x == start, 'native cycle closure')
        delta = 2**sum(es)-mu**len(es)
        for root in range(len(es)):
            ew = es[root:]+es[:root]
            total = sum(forcing*(2**ew[j]-2**ew[0])*2**sum(ew[1:j])
                        *mu**(len(ew)-1-j) for j in range(1, len(ew)))
            difference = xs[(root+1) % len(xs)]-xs[root]
            need(delta*difference == total, 'native cyclic commutator identity')
            if difference:
                smooth, z = 1, abs(total)
                for prime in (2, mu):
                    while z % prime == 0:
                        z //= prime
                        smooth *= prime
                need(difference % smooth == 0 and abs(difference) >= smooth,
                     'native integer norm gives no false strict exclusion')


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    block_data()
    constants()
    orders()
    native_controls()
    print('Literal local-context data and nine all-root certificates passed.')
    return CHECKER.finish()


if __name__ == '__main__':
    raise SystemExit(main())
