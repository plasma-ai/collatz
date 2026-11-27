"""Exact author evidence for L12447.

Run from the repository root:
  uv run --no-sync python -O wiki/theory/models_computation/source_elimination/L12447_thin_positive_two_wait_envelope/evidence/main.py

Exhausts every wait split through 1500, certifies the infinite rational tail and recomputes the positive deep guard. Decimal output is diagnostic only.
All arithmetic is exact integer or rational arithmetic; inputs are in this
file or its assets directory and all paths resolve relative to this file.
Expected runtime under thirty seconds. Default execution checks the full stated scope.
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

def low_cut():
    need(5 * 2 ** 40 < 63 * D, 'strict multiplier margin')
    need(5 * 2 ** 34 + D - C0 < 0, 'R < 2^34 X / D')
    need(pow(2, P, 3 ** 25) % 3 ** 24 == 1, 'fixed first 24 trits')
    need((pow(2, P, 3 ** 25) - 1) % 3 ** 25 != 0, 'exact depth 24')
    mod = 3 ** 24
    x = (pow(2, N0 + 2, mod) - 5) % mod
    rows = []
    for r in range(1501):
        l = (pow(2, r, mod) * x + 1) % mod
        need(l != 0, 'first valuation below 24')
        rows.append((l, valuation(l, 3)))
        for u in range(1, rows[-1][1] + 1):
            need(D * 2 ** (r + u) >= 2 ** 34 * 3 ** u, 'no bounded first-block one-wait price crossing')
    shallow, deep = ([], [])
    for t in range(1, 1501):
        q0 = qbound(t)
        for r in range(t):
            s = t - r
            l, lam = rows[r]
            if q0 <= 24:
                for u in range(1, 24):
                    q = max(q0, u + 1)
                    if q > 24:
                        break
                    f = pow(2, s + u, mod) * l - 3 ** u * (2 ** s - 1)
                    if f % 3 ** q == 0:
                        shallow.append((r, u, s, q))
            u = lam - valuation(2 ** s - 1, 3)
            if u < 1:
                continue
            q = max(q0, u + 1)
            if q > 24 and (pow(2, s + u, mod) * l - 3 ** u * (2 ** s - 1)) % mod == 0:
                deep.append((r, u, s, q))
    need(not shallow and (not deep), 'bounded two-wait necessary guards empty')
    t0, q0 = (1501, qbound(1501))
    explicit = F(0)
    for t in range(t0, t0 + 32):
        q = qbound(t)
        explicit += (t + 1) * (F(q) + F(1, 2)) / 3 ** (q - 24)
    t1, q1 = (t0 + 32, qbound(t0 + 32))
    polynomial_sum = (t1 + 1) * (F(q1) + F(1, 2)) * F(3, 2)
    polynomial_sum += (2 * (t1 + 1) + q1 + F(1, 2)) * F(3, 4) + 3
    two_wait_tail = explicit + polynomial_sum / 3 ** (q1 - 24)
    one_wait_tail = F(3, 2) / 3 ** (q0 - 24)
    tail = two_wait_tail + one_wait_tail
    need(tail < F(1, 10 ** 1208), 'infinite tail below 1e-1208')
    rstar = log2mod3(-pow(4 * x, -1, mod) % mod, 24)
    need(rstar > 1500, 'positive guard outside bounded exclusion')
    need((pow(2, rstar + 2, mod) * x + 1) % mod == 0, 'deep positive guard modulo 24')
    qstar = 2 * rstar + 20
    need(2 * F(2, 3) ** 20 < F(1, 16), 'uniform strict price margin')
    with localcontext() as ctx:
        ctx.prec = 12
        dec_tail = str(Decimal(tail.numerator) / Decimal(tail.denominator))
    return dict(max_first_valuation=max((v for _, v in rows)), shallow=shallow, deep=deep, qbound_1501=q0, infinite_tail=dec_tail, positive_guard=dict(r=rstar, u=1, s=1, q=qstar, v=qstar - 1, fixed_trits=24, measure='3^(24-q)'))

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
    data=low_cut()
    ck.check('complete_head_and_exact_tail',data['max_first_valuation']==7 and
             data['qbound_1501']==2570 and not data['shallow'] and not data['deep'])
    ck.check('positive_guard',data['positive_guard']['r']==2715579052 and
             data['positive_guard']['q']==5431158124)
    ck.check('complete_controls',len(complete_controls()['complete_controls'])==4)
    return ck.finish()


if __name__ == '__main__':
    raise SystemExit(main())
