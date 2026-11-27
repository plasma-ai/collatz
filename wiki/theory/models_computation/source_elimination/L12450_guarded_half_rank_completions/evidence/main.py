"""Exact author evidence for L12450.

Run from the repository root:
  uv run --no-sync python -O wiki/theory/models_computation/source_elimination/L12450_guarded_half_rank_completions/evidence/main.py

Reconstructs every retained entrance, recomputes all native tails through 4096 and checks full literal suffix witnesses.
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

def source_trace(A, H):
    x = (pow(3, A, 1 << H) - 10) % (1 << H)
    a, b = (0, -10)
    trace = [(a, b)]
    word = []
    for s in range(H):
        bit = x % 2
        word.append('O' if bit else 'E')
        if bit:
            a += 1
            b = 3 * b + (1 << s)
            x = (3 * x + 1) // 2
        else:
            x //= 2
        trace.append((a, b))
    return (trace, ''.join(word))

def donor_test(A, row, src, H):
    k, h = (row['k'], row['h'])
    x = (pow(3, A + k, 1 << H) - h) % (1 << H)
    a, b = (0, -h)
    word = []
    for s in range(H):
        bit = x % 2
        word.append('O' if bit else 'E')
        if bit:
            a += 1
            b = 3 * b + (1 << s)
            x = (3 * x + 1) // 2
        else:
            x //= 2
        aa, bb = src[s + 1]
        if a + k == aa and b == bb:
            need(s + 1 - aa >= -k, 'source even-count necessary condition')
            return dict(k=k, h=h, delta=row['delta'], exit_clock=s + 1, source_odds=aa, donor_odds=a, source_word=None, donor_word=''.join(word))
    return None

def verify_entry(row):
    D, C0 = (3 ** 23, 452462283127)
    delta, w = (row['delta'], row['prefix'])
    p, b = (1, 0)
    for s, l in enumerate(w):
        if l == 'O':
            p *= 3
            b = 3 * b + (1 << s)
    ell, a = (len(w), w.count('O'))
    need(-p * (C0 + D) + 2 * D * (p * delta + b) == -5 * (1 << ell + 1) * D, 'full original divisor and shadow constant')
    need(delta % 2 == 0 and (2 + delta) % 3 != 0, 'canonical original entrance')
    r = (35 - ell) % 3
    need(row['k'] == a - 25 + 2 * ((35 - ell - r) // 3) + r, 'exit exponent offset')
    need(row['h'] == (5, 7, 10)[r], 'exit phase')
    need(row['k'] <= -4, 'checked necessary exponent bound')

def boundary_test():
    for s in range(256):
        a = s
        for k in range(-64, -3):
            need(a - k > s, 'all-O boundary excludes the entire negative-offset family')

def completion_checks():
    H = 4096
    rows = json.loads((HERE / 'assets' / 'companions.json').read_text())['exits']
    for row in rows:
        verify_entry(row)
    boundary_test()
    out = []
    for name, j in [('j0', 0), ('jstar', JSTAR), ('j256', JSTAR + 2 ** 256), ('j1160', JSTAR + 2 ** 1160)]:
        N = N0 + P * j
        A = 2 * N // 3 + 2
        need(N % 6 == 0 and N > 10000, 'native reserve and positive original prices')
        src, sw = source_trace(A, H)
        found = []
        for row in rows:
            hit = donor_test(A, row, src, H)
            if hit:
                hit['source_word'] = sw[:hit['exit_clock']]
                found.append(hit)
        out.append(dict(name=name, j=str(j), tail_cap=H, donors=len(rows), first_four_even_clock=next((s for s, (a, b) in enumerate(src) if s - a >= 4)), mergers=found, missed=len(rows) - len(found)))
    data = dict(scope='finite affine-completion panel; not an ordinary nonmerger test', source_full_exit_clock='N+36', donor_full_exit_clock='N+35', all_offsets_bound='k<=-4 for early -5 half-rank donors', fixtures=out)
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
    data=completion_checks()
    ck.check('finite_native_panel',[len(r['mergers']) for r in data['fixtures']]==[12,0,1,0])
    witnesses=json.loads((HERE/'assets/mergers.json').read_text())
    for witness in witnesses:
        row=next(r for r in data['fixtures'] if r['j']==witness['j'])
        actual=next(r for r in row['mergers'] if r['delta']==witness['delta'])
        ck.check('full_word_'+str(witness['delta']),all(actual[k]==v for k,v in witness.items() if k!='j'))
    ck.check('complete_controls',len(complete_controls()['complete_controls'])==4)
    return ck.finish()


if __name__ == '__main__':
    raise SystemExit(main())
