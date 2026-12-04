"""Separate full native replay and affine comparison of compiler hits."""
from fractions import Fraction as F
from .words import info, source, T

def follow(x, steps):
    bits = []
    for _ in range(steps):
        bits.append(str(x % 2))
        x = T(x)
    return (x, ''.join(bits))

def formal(bits, x):
    s, j, c = info(bits)
    return (3 ** j * x + c) / 2 ** s

def verify(w, hit, core, ternary, reservoir=1):
    bits = '110' * 3 + ''.join(('110' if c == 'A' else '101' for c in w)) + '110'
    t, s = (hit['source_steps'], hit['head_steps'])
    m = max(12, t + int(core == 5))
    r = source(bits[:m])
    modulus = 2 ** m
    n = r + modulus * ((ternary - r) * pow(modulus, -1, 9) % 9)
    price = F(hit['price'])
    firsthead = None
    for lift in (0, 1, 7):
        nn = n + lift * 9 * modulus
        b = price * (nn + 5) - reservoir
        if not (b.denominator == 1 and b > 0):
            raise ValueError('evidence obligation failed')
        start = nn if core == 1 else 5 * (nn + 3) // 2
        target, sw = follow(start, t)
        endpoint, hw = follow(int(b), s)
        if not endpoint == target:
            raise ValueError('evidence obligation failed')
        _, os, _ = info(sw)
        _, oh, _ = info(hw)
        if not (os == hit['source_odds'] and oh == hit['head_odds']):
            raise ValueError('evidence obligation failed')
        if not (F(5, 2) if core == 5 else F(1)) * F(3 ** os, 2 ** t) / F(3 ** oh, 2 ** s) == price:
            raise ValueError('evidence obligation failed')
        if not formal(hw, F(-reservoir)) == formal(sw, F(-5)):
            raise ValueError('evidence obligation failed')
        if firsthead is None:
            firsthead = hw
        if not hw == firsthead:
            raise ValueError('evidence obligation failed')
    return firsthead
