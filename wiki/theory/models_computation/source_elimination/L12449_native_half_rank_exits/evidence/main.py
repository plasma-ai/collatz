"""Exact author evidence for L12449.

Run from the repository root:
  uv run --no-sync python -O wiki/theory/models_computation/source_elimination/L12449_native_half_rank_exits/evidence/main.py

Checks the full positive-center prefix and transport and every offset in the height-reduced finite domain.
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

def positive_center():
    D, C0 = (3 ** 23, 452462283127)
    shadow = -F(C0 + D, 2 * D)
    w = ''
    while shadow != 2:
        bit = parity(shadow)
        w += 'O' if bit else 'E'
        shadow = rational_step(shadow)
        need(len(w) <= 100, 'finite native entrance found')
    ca, cb, cd = affine(w)
    need(len(w) == 53 and w.count('O') == 36, 'half-rank entrance counts')
    need(ca == 3 ** 36 and cd == 2 ** 53, 'affine counts')
    need(-ca * (C0 + D) + 2 * D * cb == 2 ** 55 * D, 'exact positive-center constant')
    mod = 2 ** 54
    rr = (-C0 * pow(D, -1, mod) + 1) % mod
    need(rr % 16 == 12, 'unchanged full-rank residue')
    x = rr // 2 - 1
    for bit in w:
        need(x % 2 == (bit == 'O'), 'literal half-rank entrance parity')
        x = (3 * x + 1) // 2 if bit == 'O' else x // 2
    for e in range(2, 34, 2):
        x = 3 ** 13 * 2 ** e + 2
        need(x % 2 == 0 and x // 2 % 2 == 1, 'positive-center EO cycle native')
        y = (3 * (x // 2) + 1) // 2
        need(y == 3 ** 14 * 2 ** (e - 2) + 2, 'positive-center exact transport')
    need(2 * 3 ** 35 + 2 < 2 ** 63, 'base N=64 strict fresh donor price')
    retunings = []
    for delta in (-4, -6, -10, -12, -18, -30):
        y = -F(C0 + D, 2 * D) + delta
        seen = {}
        native_word = ''
        odds = 0
        while y not in seen:
            seen[y] = (len(native_word), odds)
            bit = parity(y)
            native_word += 'O' if bit else 'E'
            odds += bit
            y = rational_step(y)
            need(len(native_word) < 1000, 'retuning reaches a recorded shadow cycle')
        ell, aa = seen[y]
        prefix = native_word[:ell]
        ac, bc, dc = affine(prefix)
        need(-ac * (C0 + D) + 2 * D * (ac * delta + bc) == 2 * D * dc * y, 'full retuned entrance constant')
        need((2 + delta) % 3 != 0 and delta % 2 == 0, 'retuned entrance canonical')
        retunings.append(dict(delta=delta, entry_clock=ell, odds=aa, shadow=str(y), prefix=prefix, cycle=native_word[ell:], binary_offset=35 - ell, ternary_offset=aa - 23))
    data = []
    for j in (0, JSTAR, JSTAR + 2 ** 256, JSTAR + 2 ** 1160):
        N = N0 + P * j
        A = 2 * N // 3 + 2
        B = N // 2 + 4
        need(N % 6 == 0 and N >= 64 and (A - B == N // 6 - 2), 'actual packet exponents')
        word = ''
        x = (pow(3, B, 2 ** 64) + 2) % 2 ** 64
        for _ in range(32):
            bit = x % 2
            word += 'O' if bit else 'E'
            x = (3 * x + 1) // 2 if bit else x // 2
        data.append(dict(j=str(j), N=str(N), A_minus_B=str(A - B), donor_exit_first32=word))
    out = dict(entrance_word=w, entrance_clock=53, entrance_odds=36, original_donor='Q=R/2', positive_center_state='3^13*2^(N-18)+2', cycle='EO', cycle_count='(N-18)/2', exit='3^(N/2+4)+2', original_donor_exit_clock='N+35', fresh_rank='2*3^(N/2+3)+2', fresh_donor_exit_clock=1, source_exit_clock='N+36', source_exit='3^(2N/3+2)-10', short_box_exclusion='No meeting with both exit-tail clocks <= A-B-2', fixtures=data, retunings=retunings)
    return out
def trace(delta):
    n = -(C0 + D) // 2 + D * delta
    a = ell = 0
    seen = set()
    while n != -5 * D:
        if n >= -D:
            return (None, ell)
        if n in seen:
            return (None, ell)
        seen.add(n)
        need(ell < 100000, 'finite offset remains undecided')
        if n % 2:
            n = (3 * n + D) // 2
            a += 1
        else:
            n //= 2
        ell += 1
    r = (35 - ell) % 3
    k = a - 25 + 2 * ((35 - ell - r) // 3) + r
    return ((k, (5, 7, 10)[r], a, ell), ell)

def offset_certificate():
    need(25 * 2 ** 29 < 115853 ** 2, 'rational height rounding')
    need(C0 > D and C0 < 5 * D, 'initial rational offset lies between 1 and 3')
    need((C0 + D) // 2 % 3 != 0, 'the initial denominator is exactly 3^23')
    need(100 > 2 * 49, 'integer odd growth 10/7 exceeds sqrt(2)')
    need(4 * D - (C0 + D) > -2 * D, 'all positive even offsets leave the negative basin')
    counts = Counter()
    maxima = {}
    examples = {}
    steps = 0
    count = 0
    high = []
    for delta in range(0, -115855, -2):
        if (2 + delta) % 3 == 0:
            continue
        count += 1
        row, length = trace(delta)
        steps = max(steps, length)
        if row is None:
            counts['not_minus_five_basin'] += 1
            continue
        k, h, a, ell = row
        counts['minus_five_basin'] += 1
        if k > maxima.get(h, -100000):
            maxima[h] = k
            examples[h] = dict(delta=delta, k=k, h=h, a=a, ell=ell)
        if k >= -3:
            high.append(dict(delta=delta, k=k, h=h, a=a, ell=ell))
    need(not high, 'high-offset commensurate companion found')
    data = dict(complete_domain=[-115854, 0], canonical_even_offsets=count, counts=dict(counts), max_trace=steps, max_k_by_center=maxima, witnesses=examples, high=high)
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
    center=positive_center()
    offsets=offset_certificate()
    ck.check('positive_center_full_prefix',center['entrance_clock']==53 and center['entrance_odds']==36)
    ck.check('complete_height_domain',offsets['canonical_even_offsets']==38619 and
             offsets['counts']==dict(not_minus_five_basin=29269,minus_five_basin=9350) and
             offsets['max_trace']==244 and not offsets['high'])
    ck.check('complete_controls',len(complete_controls()['complete_controls'])==4)
    return ck.finish()


if __name__ == '__main__':
    raise SystemExit(main())
