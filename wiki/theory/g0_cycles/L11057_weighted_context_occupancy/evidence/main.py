"""Finite author evidence for L11057's occupancy and context thresholds.

Run from repository root:
uv run --no-sync python -O wiki/theory/g0_cycles/L11057_weighted_context_occupancy/evidence/main.py

Reads L11056's nine exact block orders. Reconstructs rational closure, all
prefix errors, certified reciprocal intervals, band and harmonic thresholds.
Checks a native 5x+1 cycle. Exact integers/gmpy2 rationals; about a minute,
4 GiB ceiling, no writes. Finite tests do not prove the universal supplier.
"""

import json
from pathlib import Path

import gmpy2 as g

from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent
CHECKER = Checker(quiet=True)
P0, Q0, R0 = g.mpz(3)**27, g.mpz(265188496472939), g.mpz(2)**43
P1, Q1, R1 = 3*P0, g.mpz(660012150190657), 2*R0
BLOCKS = ((P0, Q0, R0), (P1, Q1, R1))
G = g.mpz(2)**17*g.mpz(3)**31
SCALE = g.mpz(2)**100


def need(ok, label):
    if not CHECKER.check(label, bool(ok)):
        raise ValueError(label)


def phases(order):
    pn, rn, numerator = g.mpz(1), g.mpz(1), g.mpz(0)
    for bit in order:
        p, q, r = BLOCKS[bit]
        numerator, pn, rn = p*numerator+q*rn, p*pn, r*rn
    D = rn-pn
    need(D > 0, 'positive conductor')
    values = [numerator]
    for bit in order:
        p, q, r = BLOCKS[bit]
        z = p*values[-1]+q*D
        need(z % r == 0, 'exact rational numerator transport')
        values.append(z//r)
    need(values[-1] == values[0], 'rational source closes')
    return values[:-1], D


def check_order(row):
    order, J = row['order'], row['J']
    need(len(order) == J and all(bit in (0, 1) for bit in order),
         'complete literal block word')
    need(sum(order) == row['m'], 'retained B count')
    values, D = phases(order)
    minimum = min(values)
    s = g.mpq(minimum, D)
    t, a = 27*J+sum(order), 43*J+sum(order)
    lam = g.mpq(g.mpz(3)**t, g.mpz(2)**a)
    need(0 < lam < 1 and values[0] % D != 0,
         'positive rational full-U control omits ordinary S')
    total = sum(minimum*SCALE//value for value in values)
    low, high = g.mpq(total, SCALE), g.mpq(total+J, SCALE)
    lower = s*(1-lam)/g.mpq(Q1, R1)
    upper = s*(1-lam)/(lam*g.mpq(Q0, R0))
    need(lower <= low and high <= upper, 'both occupancy inequalities')

    root = values.index(minimum)
    slope, last = g.mpq(1), g.mpq(0)
    for k in range(J):
        p, _, r = BLOCKS[order[(root+k) % J]]
        slope *= g.mpq(p, r)
        error = g.mpq(values[(root+k+1) % J], minimum)/slope-1
        need(last <= error <= 1/lam-1, 'monotone bounded prefix error')
        last = error
    need(last == 1/lam-1, 'exact terminal error')

    length = 0
    while G*P0**length < 2*J*s:
        length += 1
    selected = [i for i, value in enumerate(values) if value <= 2*J*minimum]
    need(len(selected) >= high-g.mpq(1, 2), 'band occupancy lower bound')
    before, after = length//2, length-length//2
    seen, found = {}, False
    for i in selected:
        context = tuple(order[(i+k) % J] for k in range(-before, after))
        if context not in seen:
            seen[context] = i
            continue
        j = seen[context]
        F = 43*after+sum(order[(i+k) % J] for k in range(after))
        B = 27*before+sum(order[(i-k-1) % J] for k in range(before))
        divisor = G*2**F*3**B
        difference = values[i]-values[j]
        need(difference != 0 and difference % divisor == 0,
             'nonzero context-divisible rational numerator')
        need(abs(difference) < D*divisor, 'strict rational difference')
        found = True
        break
    need(low > 2**length+g.mpq(1, 2) and found, 'band threshold supplies a pair')

    harmonic = sum((g.mpq(1, j) for j in range(1, J)), g.mpq(0))
    packing_length = 0
    while G*P0**packing_length < s*harmonic:
        packing_length += 1
    need(low > 2**(packing_length+1), 'conditional harmonic exclusion fires')
    need(length == packing_length == 0, 'these controls only test length zero')


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    path = HERE.parents[1]/'L11056_local_context_minimum/evidence/assets/orders.json'
    rows = json.loads(path.read_text())
    expected = ['mechanical-5', 'mechanical-7', 'mechanical-11', 'mechanical-31',
                'shuffled-503', 'mechanical-1003', 'ramps-1003',
                'mechanical-3001', 'ramps-3001']
    need([row['label'] for row in rows] == expected, 'all nine retained controls')
    need(P0 < R0 and g.mpq(Q0, R0) < g.mpq(Q1, R1), 'literal bound constants')
    for row in rows:
        check_order(row)
    xs, exponents = [13, 33, 83], [1, 1, 5]
    need(all(5*xs[i]+1 == 2**exponents[i]*xs[(i+1) % 3] for i in range(3)),
         'native positive 5x+1 cycle')
    need(g.mpq(5**3, 2**7) == g.mpq(125, 128) < 1,
         'positive multiplier control also has product slope below one')
    print('Nine occupancy controls and the native multiplier control passed.')
    return CHECKER.finish()


if __name__ == '__main__':
    raise SystemExit(main())
