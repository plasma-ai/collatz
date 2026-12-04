"""Native affine helpers and explicit checks; author evidence only."""
import json
import random
from fractions import Fraction
from pathlib import Path
HERE = Path(__file__).resolve().parent
A0, DA = (121033243190, 125524238436)

def update(e, c, p, a=3, eps=1):
    q = p ^ c & 1
    u, v = (a ** max(-e, 0), a ** max(e, 0))
    en = e + q - p
    un, vn = (a ** max(-en, 0), a ** max(en, 0))
    cn = (Fraction(un * (a ** q * c + eps * q * u), u) - vn * eps * p) / 2
    need('cn.denominator == 1', cn.denominator == 1)
    return (en, int(cn), q)

def native(n, a=3, eps=1):
    return (a * n + eps) // 2 if n & 1 else n // 2

def word(Y, c0, T):
    x = (Y + c0) % (1 << T + 2)
    o, c, parities = (0, c0, [])
    for t in range(T):
        p = x & 1
        parities.append(p)
        if p:
            o, c = (o + 1, 3 * c + (1 << t))
        x = native(x)
    return (o, c, parities)

def controller(e, c):
    """Finite accessibility controller; selects bits and is not an orbit proof."""
    start = (e, c)
    bits = []
    while (e, c) != (0, 0):
        need('len(bits) < 100000', len(bits) < 100000)
        if e != 0:
            if c == 0:
                p = 1
            elif c % 2 == 0:
                p = 0
            else:
                p = int(e > 0)
        elif c % 2 == 0:
            p = 0
        else:
            p = int(c < 0)
        bits.append(p)
        e, c, _ = update(e, c, p)
    return bits
from tools import Checker
CHECKER = Checker(quiet=True)

def need(name, condition):
    if not CHECKER.check(name, condition):
        raise ValueError(name)
