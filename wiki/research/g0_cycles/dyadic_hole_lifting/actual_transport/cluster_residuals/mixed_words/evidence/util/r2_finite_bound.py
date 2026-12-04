"""Exact checks for the nonunit obstruction and effective R2 loop bound.

The proof is in resonance_bound.md; this file tests its identities on varied
words and proves the numerical constants used by its rational-height estimate.
It does not search the astronomical finite bound.
"""
from tools import Checker
_CHECKER = Checker(quiet=True)

def require(condition, message):
    if not _CHECKER.check(str(message), bool(condition)):
        raise ArithmeticError(str(message))
import json
import random
from fractions import Fraction as Q
from math import gcd, log2
from pathlib import Path
BASE = Path(__file__).resolve().parents[1] / 'output'

def affine(w):
    p, c = (Q(1), Q(0))
    for e in w:
        p, c = (3 * p / 2 ** e, (3 * c + 1) / 2 ** e)
    return (p, c)

def height(q):
    return max(abs(q.numerator).bit_length(), q.denominator.bit_length())

def strip23(n):
    for p in (2, 3):
        while n % p == 0:
            n //= p
    return n

def check():
    rng = random.Random(11481)
    p = 2 ** 18
    D = p - 1
    rows = []
    for trial in range(200):
        kg = rng.randrange(0, 9)
        rv = max(3 * kg, 1)
        v = [1] * rv
        for i in range(kg):
            v[3 * i] = 3
        ev = sum(v)
        q = rng.choice((8, 10, 12, 14, 16))
        kb = kg + (20 - q) // 2
        kw = rng.randrange(min(kb, 10) + 1)
        n = round((18 + 2 * kw) / (log2(3) - 1))
        w = [1] * n
        for i in range(kw):
            w[4 * i] = 3
        f = sum(w)
        require(30 <= n <= 80 and abs((log2(3) - 1) * n - 2 * kw - 18) < 1.01, '30 <= n <= 80 and abs((log2(3) - 1) * n - 2 * kw - 18) < 1.01')
        ka = kb - kw
        L = 100 + trial
        A = L + rv + q - n
        positions = sorted(rng.sample(range(A), ka))
        u = [1] * A
        for pos in positions:
            u[pos] = 3
        pu, zu = affine(u)
        pw, cw = affine(w)
        pv, cv = affine(v)
        zb = pw * zu + cw
        b0 = (p * zb - zu) / D
        target = pv * (Q(3, 4) * Q(3, 2) ** L - 1) + cv
        M = (p * pw - 1) / D
        U = Q(3, 2) ** (rv + q - n) / 4 ** ka
        V = pv * Q(3, 4)
        H = cv - pv + 1 - Q(p, D) * (cw - pw + 1)
        R = 1 + sum((2 * 4 ** i * Q(2, 3) ** pos for i, pos in enumerate(positions)))
        require(zu + 1 == Q(3, 2) ** A / 4 ** ka * R, 'zu + 1 == Q(3, 2) ** A / 4 ** ka * R')
        require(Q(2, 3) ** L * (b0 - target) == M * U * R - V - H * Q(2, 3) ** L, 'Q(2, 3) ** L * (b0 - target) == M * U * R - V - H * Q(2, 3) ** L')
        rt = V / (M * U)
        eps = H / (M * U)
        require(rt == D * Q(3) ** (1 - q) / (1 - Q(2) ** (f - 18) / 3 ** n), 'rt == D * Q(3) ** (1 - q) / (1 - Q(2) ** (f - 18) / 3 ** n)')
        require(strip23(rt.denominator) > 1, 'strip23(rt.denominator) > 1')
        require(height(rt) < 1024 and height(eps) < 1024, 'height(rt) < 1024 and height(eps) < 1024')
        rows.append(dict(n=n, f=f, ka=ka, kg=kg, q=q, rt_height=height(rt), eps_height=height(eps), norm_prime_den=strip23(rt.denominator)))
    bounds = dict(M=179, U=188, V=80, delta_w=276, delta_v=139, H=434)
    require(bounds['M'] + bounds['U'] + bounds['V'] < 1024, "bounds['M'] + bounds['U'] + bounds['V'] < 1024")
    require(bounds['M'] + bounds['U'] + bounds['H'] < 1024, "bounds['M'] + bounds['U'] + bounds['H'] < 1024")
    pmax = 0
    for _ in range(14):
        pmax = 2112 + 4 * pmax
    require(4102 + 4 * pmax < 2 ** 40, '4102 + 4 * pmax < 2 ** 40')
    require(2 ** 40 + 54 < 2 ** 41, '2 ** 40 + 54 < 2 ** 41')
    result = dict(identity_checks=len(rows), max_rt_height=max((r['rt_height'] for r in rows)), max_eps_height=max((r['eps_height'] for r in rows)), height_bounds=bounds, last_position_bound=pmax, loop_bound=4102 + 4 * pmax, G_upper_bound=2 ** 41)
    (BASE / 'r2_finite_bound.json').write_text(json.dumps(result, indent=2))
    print(json.dumps(result))
if __name__ == '__main__':
    check()
