"""Exact author evidence for L12448.

Run from the repository root:
  uv run --no-sync python -O wiki/theory/models_computation/source_elimination/L12448_cantor_power_donor_obstruction/evidence/main.py

Checks rational separators, real interval images and all retained periodic and actual-prefix witnesses.
All arithmetic is exact integer or rational arithmetic; inputs are in this
file or its assets directory and all paths resolve relative to this file.
Expected runtime under ten seconds. Default execution checks the full stated scope.
Failed obligations raise under Python -O; no files are written. Infinite
claims use the separate proof reduction and gain no review tier from this run.
"""
from fractions import Fraction as F
from decimal import Decimal, localcontext
from pathlib import Path
from itertools import product
from collections import Counter
import json
import random

from tools import Checker, evidence_parser

HERE=Path(__file__).resolve().parent
N0=181549864782
P=188286357654
D=3**23
C0=452462283127
JSTAR=1459496671757834122103436258709470307111638647474261862182822545006511862668855
def need(ok, label):
    if not ok:
        raise ArithmeticError(label)

def valuation(n, p):
    need(n != 0, 'nonzero valuation input')
    v = 0
    while n % p == 0:
        v += 1
        n //= p
    return v

def qbound(t):
    q = 1
    while 5 * 2 ** (t + q) >= 3 ** q:
        q += 1
    return q

def log2mod3(target, depth):
    """Least nonnegative e with 2^e=target mod 3^depth."""
    e = 0 if target % 3 == 1 else 1
    period, mod = (2, 3)
    for _ in range(1, depth):
        mod *= 3
        choices = [e + d * period for d in range(3) if pow(2, e + d * period, mod) == target % mod]
        need(len(choices) == 1, 'unique ternary exponent lift')
        e = choices[0]
        period *= 3
    need(0 <= e < period and pow(2, e, mod) == target % mod, 'least lift')
    return e

def parity(x):
    need(x.denominator % 2 == 1, '2-adic integer rational')
    return x.numerator % 2

def rational_step(x, m=3, c=1):
    return (m * x + c) / 2 if parity(x) else x / 2
def affine(word):
    A, B, D = (1, 0, 1)
    for bit in word:
        if bit == 'O':
            A, B = (3 * A, 3 * B + D)
        D *= 2
    return (A, B, D)

def negative_shadows():
    records = []
    for a in (4, 5, 6, 7, 8, 12, 20, 40, 80):
        d = 3 ** a - 2 ** (a + 1)
        cycle = -F(3 ** a - 2 ** a, d)
        x = cycle
        for bit in [1] * a + [0]:
            need(parity(x) == bit, 'negative rational cycle native word')
            x = rational_step(x)
        need(x == cycle and -2 < x < -1, 'complete negative rational cycle')
        initial = F(16, 81) * (2 * cycle + 1) - 1
        z = initial + 10
        need(0 < z < 9 and valuation((z - 9).numerator, 2) == 4, 'packet binary cylinder with exact initial odd run four')
        x = initial
        for bit in (1, 1, 1, 1, 0):
            need(parity(x) == bit, 'four-O entrance to negative cycle')
            x = rational_step(x)
        need(x == cycle, 'negative-cycle entrance')
        for k in (-32, -8, -2, -1, 0, 1, 2, 4, 8, 16, 32):
            y = F(3) ** k * z - 1
            need(y > -1, 'every power donor starts above -1')
            for _ in range(80):
                need(y > -1, 'donor separating interval preserved')
                y = rational_step(y)
        records.append(dict(a=a, z=str(z), cycle=str(cycle), initial=str(initial)))
    need(len({r['z'] for r in records}) == len(records), 'distinct shadows')
    return records
def inverse_block(a, x):
    return (2 ** (a + 1) * x - (3 ** a - 2 ** a)) / 3 ** a

def cantor_checks():
    intervals = {a: (inverse_block(a, F(-2)), inverse_block(a, F(-1))) for a in (4, 8)}
    need(-2 < intervals[4][0] < intervals[4][1] < intervals[8][0] < intervals[8][1] < -1, 'two disjoint real contracting images inside [-2,-1]')
    periods = []
    for n in range(1, 6):
        for tail in product((4, 8), repeat=n - 1):
            seq = (4,) + tail
            w = ''.join(('O' * a + 'E' for a in seq))
            A, B, D = affine(w)
            x = -F(B, A - D)
            need(-2 < x < -1 and x.denominator % 2 == 1, 'negative rational fixed point')
            y = x
            for bit in w:
                need(parity(y) == (bit == 'O'), 'periodic shadow actual parity')
                y = rational_step(y)
                need(y < 0, 'negative real source')
            need(y == x, 'complete shadow period')
            z = x + 10
            for k in (-32, -8, -2, -1, 0, 1, 2, 8, 32):
                donor = F(3) ** k * z - 1
                need(donor > -1, 'power-donor real initial value above -1')
                for _ in range(len(w) * 2):
                    donor = rational_step(donor)
                    need(donor > -1, 'donor real separating interval')
            periods.append(dict(blocks=seq, z=str(z), length=len(w), odds=w.count('O')))
    fixture_rows = []
    for j in (0, JSTAR, JSTAR + 2 ** 256, JSTAR + 2 ** 1160):
        A = 2 * (N0 + P * j) // 3 + 2
        x = (pow(3, A, 2 ** 256) - 10) % 2 ** 256
        w = ''
        for _ in range(128):
            bit = x % 2
            w += 'O' if bit else 'E'
            x = (3 * x + 1) // 2 if bit else x // 2
        p = 0
        blocks = []
        while p < len(w):
            start = p
            while p < len(w) and w[p] == 'O':
                p += 1
            if p == len(w) or p - start not in (4, 8):
                first_bad = start
                break
            blocks.append(p - start)
            p += 1
        entries = []
        for h in (16, 32, 64, 128):
            prefix = w[:h]
            ca, cb, cd = affine(prefix)
            left, right = (F(-2 * cd - cb, ca), F(-cd - cb, ca))
            if F(1, 3) < left + 10 < right + 10 < 10:
                cyc = -F(65, 49)
                x = (cd * cyc - cb) / ca
                y = x
                for bit in prefix:
                    need(parity(y) == (bit == 'O'), 'exact fixture-prefix rational shadow')
                    y = rational_step(y)
                    need(y < 0, 'real negative lifted shadow')
                need(y == cyc, 'lifted shadow reaches selected periodic tail')
                entries.append(dict(h=h, z_interval=[str(left + 10), str(right + 10)], periodic_z=str(x + 10)))
        need(entries, 'some exact fixture prefix admits all-power shadow exceptions')
        fixture_rows.append(dict(j=str(j), first_48=w[:48], matched_blocks=blocks, first_outside_block_clock=first_bad, cantor_entries=entries))
    data = dict(intervals={a: [str(x) for x in v] for a, v in intervals.items()}, periodic_shadows=periods, unchanged_fixtures=fixture_rows)
    return data

def complete_controls():
    cases = [(3, -1, [5, 7, 10]), (3, -1, [17, 25, 37, 55, 82, 41, 61, 91, 136, 68, 34]), (5, 1, [13, 33, 83, 208, 104, 52, 26]), (5, 1, [17, 43, 108, 54, 27, 68, 34])]
    out = []
    for p, epsilon, states in cases:
        a, b = (0, 0)
        word = ''
        for i, x in enumerate(states):
            bit = x % 2
            word += 'O' if bit else 'E'
            if bit:
                a += 1
                b = p * b + epsilon * (1 << i)
                y = (p * x + epsilon) // 2
            else:
                y = x // 2
            need(y == states[(i + 1) % len(states)], 'complete native control cycle')
        need(p ** a * states[0] + b == (1 << len(states)) * states[0], 'full native control affine identity')
        need(1 not in states, 'the control has not terminated')
        out.append(dict(p=p, epsilon=epsilon, states=states, word=word, odds=a, b=b, clock=len(states)))
    x = F(-16, 9)
    sign_example = [str(x)]
    for letter in 'EEEEOO':
        bit = x.numerator % 2
        need(bit == (letter == 'O'), 'rational sign counterexample is native')
        x = (3 * x + 1) / 2 if bit else x / 2
        sign_example.append(str(x))
    need(x == 1, 'a negative real rational can become a positive integer')
    data = dict(complete_controls=out, rational_sign_counterexample=sign_example)
    return data


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    ck=Checker()
    rational=negative_shadows()
    data=cantor_checks()
    ck.check('rational_separators',len(rational)==9 and rational[0]['z']=='425/49')
    ck.check('periodic_native_words',len(data['periodic_shadows'])==31 and
             len({x['z'] for x in data['periodic_shadows']})==26)
    ck.check('actual_prefix_transport',all(any(x['h']==128 for x in row['cantor_entries'])
             for row in data['unchanged_fixtures'][1:]))
    ck.check('complete_controls',len(complete_controls()['complete_controls'])==4)
    return ck.finish()


if __name__ == '__main__':
    raise SystemExit(main())
