"""Exact author evidence for L12446.

Run from the repository root:
  uv run --no-sync python -O wiki/theory/models_computation/source_elimination/L12446_coupled_wait_geometry/evidence/main.py

Samples 4000 pairs with random seed 1, 5<=R<3000 and R<=H<5R,
then exhausts r=0..8,u=1..6,s=1..8,v=1..8 at each pair. Seed 7
supplies the declared quotient tests. Also checks total waits through 32
on the three packet fixtures and the native ordinary counterexample.
All arithmetic is exact integer or rational arithmetic; inputs are in this
file or its assets directory and all paths resolve relative to this file.
Expected runtime under one minute. Default execution checks the full stated scope.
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

def v3(n):
    if n == 0:
        return 10 ** 9
    c = 0
    while n % 3 == 0:
        n //= 3
        c += 1
    return c

def walk(H, word):
    for c in word:
        if c == 'E':
            H = 2 * H - 1
        else:
            if H % 3:
                return None
            H = 2 * H // 3
    return H

def literal_small_words():
    random.seed(1)
    checked = admitted = payers = 0
    for trial in range(4000):
        R = random.randrange(5, 3000)
        H = R + random.randrange(0, 4 * R)
        X = H - 1
        for r in range(0, 9):
            L = 2 ** r * X + 1
            lam = v3(L)
            for u in range(1, 7):
                h2 = walk(H, 'E' * r + 'O' * u)
                for s in range(1, 9):
                    for v in range(1, 9):
                        F = 2 ** (s + u) * L - 3 ** u * (2 ** s - 1)
                        Q0 = walk(H, 'E' * r + 'O' * u + 'E' * s + 'O' * v)
                        adm = F % 3 ** (u + v) == 0
                        checked += 1
                        if not adm == (Q0 is not None):
                            raise ArithmeticError((H, r, u, s, v))
                        if adm:
                            admitted += 1
                            if not Q0 == 2 ** v * F // 3 ** (u + v):
                                raise ArithmeticError('failed exact obligation')
                            if Q0 < R and h2 >= R:
                                payers += 1
                                if not lam == u + v3(2 ** s - 1):
                                    raise ArithmeticError((R, H, r, u, s, v))
                                if not s < v:
                                    raise ArithmeticError((R, H, r, u, s, v))
    return dict(words=checked, admitted=admitted, payers=payers)

def quotient_checks():
    random.seed(7)
    n = 0
    for _ in range(300):
        X = random.randrange(10 ** 6, 10 ** 9)
        if X % 3 == 0:
            continue
        for lam in range(1, 5):
            rl = next((r for r in range(2 * 3 ** (lam - 1)) if (2 ** r * X + 1) % 3 ** lam == 0))
            for u in range(1, lam + 1):
                e = lam - u
                y0 = 2 ** u * (2 ** rl * X + 1) // 3 ** u - 1
                for k in range(1, 30):
                    r = rl + 2 * 3 ** (lam - 1) * k
                    yk = 2 ** u * (2 ** r * X + 1) // 3 ** u - 1
                    if not v3(yk - y0) == e + v3(k):
                        raise ArithmeticError((X, lam, u, k))
                    n += 1
                v = e + 3
                ys = {(2 ** u * (2 ** (rl + 2 * 3 ** (lam - 1) * k) * X + 1) // 3 ** u - 1) % 3 ** v for k in range(3 ** (v - e))}
                if not len(ys) == 3 ** (v - e):
                    raise ArithmeticError('failed exact obligation')
    return n
def exponent_root(x, t, u, q):
    mod = 3 ** q
    target = -(pow(2, t + u, mod) * x + 3 ** u) * pow(2 ** u - 3 ** u, -1, mod) % mod
    s = log2mod3(target, q)
    return s or 2 * 3 ** (q - 1)

def trace_inverse(h, r, u, s, v):
    for c in 'E' * r + 'O' * u + 'E' * s + 'O' * v:
        if c == 'E':
            h = 2 * h - 1
        else:
            need(h % 3 == 0, 'literal inverse O guard')
            h = 2 * (h // 3)
    return h

def geometry(x):
    checks = 0
    drops = []
    for u in range(1, 7):
        q = 14
        data = [(t, t - exponent_root(x, t, u, q)) for t in range(0, 32, 2)]
        for t, r in data:
            for tt, rr in data:
                if tt <= t:
                    continue
                need(r != rr, 'uncapped finite isometry test')
                need(valuation(abs(r - rr), 3) == u + valuation(tt - t, 3), 'contracting first-wait coordinate')
                need((r - rr) % 2 == 0, 'first-wait parity is constant')
                checks += 1
        lifts = [exponent_root(x, t, u, q) for t in range(0, 32, 2)]
        for i in range(len(lifts) - 1):
            if lifts[i + 1] < lifts[i]:
                drops.append(dict(u=u, t=2 * i, s=lifts[i], next_s=lifts[i + 1]))
    need(drops, 'least ordinary representatives are not monotone in total wait')
    return dict(pair_checks=checks, first_drop=drops[0])

def panel(j):
    N = N0 + P * j
    x = (pow(2, N + 2, 3 ** 80) - 5) % 3 ** 80
    cases = 0
    hits = []
    first_valuations = []
    for r in range(32):
        L = (pow(2, r, 3 ** 80) * x + 1) % 3 ** 80
        need(L != 0, 'first valuation known in panel')
        first_valuations.append(valuation(L, 3))
    for t in range(1, 33):
        for u in range(1, max(first_valuations[:t]) + 1):
            q = max(qbound(t), u + 1)
            s = exponent_root(x, t, u, q)
            direct = []
            for ss in range(1, t + 1):
                F = pow(2, t + u, 3 ** q) * x + (2 ** u - 3 ** u) * 2 ** ss + 3 ** u
                if F % 3 ** q == 0:
                    direct.append(ss)
            need(direct == ([s] if s <= t else []), 'joint-root and direct guard equivalence')
            need(2 * 3 ** (q - 1) > t, 'at most one affordable representative at fixed total wait')
            cases += 1
            if s <= t:
                hits.append(dict(t=t, u=u, s=s, q=q))
    return dict(j=str(j), T_cap=32, cases=cases, candidates=hits, geometry=geometry(x))

def total_wait_checks():
    x = 7381
    q1 = qbound(1)
    s1 = exponent_root(x, 1, 1, q1)
    q2 = qbound(2)
    s2 = exponent_root(x, 2, 1, q2)
    need(s1 > 1 and s2 == 1, 'a failed total wait can be followed by an affordable one')
    need(8 * x + 1 == 3 ** 10, 'exact later cancellation')
    Q = trace_inverse(x + 1, 1, 1, 1, 9)
    need(Q == 512 and Q < x + 1 and (Q % 2 == 0) and (Q % 3 != 0), 'complete canonical native merger')
    y = Q - 1
    word = 'O' * 9 + 'EOE'
    for c in word:
        need(y % 2 == (c == 'O'), 'literal forward parity')
        y = (3 * y + 1) // 2 if c == 'O' else y // 2
    need(y == x, 'finite full numerical equality')
    out = dict(normal_form='F=2^(T+u)X+(2^u-3^u)2^s+3^u', price='5*2^(T+q)<3^q (necessary, not sufficient for packet price)', stopping_counterexample=dict(R=x + 1, Q=Q, source_clock=0, donor_clock=len(word), T1=dict(q=q1, s=s1), T2=dict(q=q2, s=s2), full_second_v=9), fixtures=[panel(j) for j in (JSTAR, JSTAR + 2 ** 256, JSTAR + 2 ** 1160)])
    return out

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
    small=literal_small_words()
    ck.check('native_small_word_identity',small==dict(words=13824000,admitted=71422,payers=106))
    ck.check('quotient_valuation_and_bijection',quotient_checks()==61190)
    data=total_wait_checks()
    ck.check('joint_graph_and_counterexample',len(data['fixtures'])==3 and
             data['stopping_counterexample']['Q']==512)
    ck.check('complete_controls',len(complete_controls()['complete_controls'])==4)
    return ck.finish()


if __name__ == '__main__':
    raise SystemExit(main())
