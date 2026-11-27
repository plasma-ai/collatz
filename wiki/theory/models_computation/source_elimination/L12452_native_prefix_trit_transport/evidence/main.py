"""Exact author evidence for L12452.

Run from the repository root:
  uv run --no-sync python -O wiki/theory/models_computation/source_elimination/L12452_native_prefix_trit_transport/evidence/main.py

Checks complete prefix and suffix admission, canonicality and exact original price, including unchanged-source negative controls.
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

check=need
def symbolic_v3(u, v, e, n):
    """Exact v3 of (u*2^n+v)/3^e, not a precision-cap success."""
    check(u != 0 and abs(v).bit_length() < n, 'nonzero symbolic integer')
    precision = max(e + 8, 32)
    while True:
        mod = 3 ** precision
        residue = (u * pow(2, n, mod) + v) % mod
        if residue:
            val = 0
            while residue % 3 == 0:
                residue //= 3
                val += 1
            check(val >= e, 'nonintegral symbolic state')
            return val - e
        precision *= 2

def original_price(state, n):
    u, v, e = state
    p = D * u - 2 ** 34 * 3 ** e
    q = D * v - (D - C0) * 3 ** e
    check(abs(q).bit_length() < n, 'price separation needs more work')
    return (p > 0) - (p < 0) if p else (q > 0) - (q < 0)

def apply_inverse(state, word):
    u, v, e = state
    for c in word:
        u *= 2
        v *= 2
        if c == 'E':
            v -= 3 ** e
        else:
            e += 1
    return (u, v, e)
def native(word, j):
    n = N0 + P * j + 2
    mod = 3 ** (word.count('O') + 1)
    h = (pow(2, n, mod) - 4) % mod
    for i, letter in enumerate(word):
        if letter == 'E':
            h = (2 * h - 1) % mod
        else:
            if h % 3:
                return dict(native=False, failed_letter=i + 1)
            h = 2 * h // 3
            mod //= 3
            h %= mod
    return dict(native=True, terminal_mod3=h % 3)

def prefix_checks():
    inputs = json.loads((HERE / 'assets' / 'prefixes.json').read_text())
    rows = []
    for row in inputs:
        prefix = row['max_odd_word']
        st = tuple(row['max_odd_state'])
        need(apply_inverse((1, -4, 0), prefix) == st, 'retained actual prefix')
        q = 2
        while F(D * st[0] * 2 ** (q + 1), 2 ** 34 * 3 ** (st[2] + q)) >= F(1, 4):
            q += 1
        word = prefix + 'OE' + 'O' * (q - 1)
        end = apply_inverse((1, -4, 0), word)
        u, c, e = end
        target = -c * pow(u, -1, 3 ** e) % 3 ** e
        exponent = log2mod3(target, e)
        need((exponent - N0 - 2) % P == 0, 'prefix is compatible with packet fixed trits')
        period = 3 ** (e - 24)
        jbase = (exponent - N0 - 2) // P % period
        canonical_j = None
        for digit in range(3):
            j = jbase + digit * period
            test = native(word, j)
            need(test['native'], 'whole admitted positive-control word')
            if test['terminal_mod3']:
                canonical_j = j
                break
        need(canonical_j is not None, 'some next ternary digit makes canonical endpoint')
        n = N0 + P * canonical_j + 2
        need(original_price(end, n) < 0, 'full original price')
        need(symbolic_v3(*end, n) == 0, 'full native endpoint has v3 zero')
        rows.append(dict(prefix=prefix, prefix_e=st[2], q=q, word=word, endpoint_coefficients=list(end), guard_j=str(canonical_j), guard_period=str(3 * period), source_clock=34, donor_clock=len(word), leading_ratio=str(F(D * u, 2 ** 34 * 3 ** e)), fixed_fixture=native(word, int(row['j']))))
    return rows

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
    rows=prefix_checks()
    ck.check('complete_native_guards',[r['donor_clock'] for r in rows]==[70,152] and
             [r['prefix_e'] for r in rows]==[30,70])
    ck.check('unchanged_fixture_failures',[r['fixed_fixture']['failed_letter'] for r in rows]==[53,123])
    ck.check('exact_parameter_classes',[r['guard_j'] for r in rows]==[
             '50979158216','1052983426447385584074101291521132176'])
    ck.check('complete_controls',len(complete_controls()['complete_controls'])==4)
    return ck.finish()


if __name__ == '__main__':
    raise SystemExit(main())
