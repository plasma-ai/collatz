"""Exact same-length parity-shift and arbitrary-prefix predecessor families."""
import json
from pathlib import Path
import sys
from .support import module, require
controls = module('automata')
union_control, run = (controls.union_control, controls.run)

def step(n):
    return (3 * n + 1) // 2 if n & 1 else n // 2

def affine(word):
    a, B = (1, 0)
    for i, p in enumerate(word):
        B = 3 ** p * B + p * (1 << i)
        a *= 3 ** p
    return (a, B)

def valuation(n, p):
    v = 0
    while n % p == 0:
        n //= p
        v += 1
    return v

def shift_case(r, s, period):
    """An actual x->T(x) with P(x)=1^r 0^E 1^s and equal bit lengths."""
    h = valuation(period, 3) + 1
    den = 3 ** r
    modulus = 3 ** (r + 1)
    grid = 3 ** h
    low = (3 * den + 9) // 10
    y = (low + grid - 1) // grid * grid
    require(100 * y <= 31 * den, 'Failed obligation: 100 * y <= 31 * den')
    z = (1 << s + 1) * y - 1
    target = -pow(z, -1, modulus) % modulus
    generator = pow(2, 2 * period, modulus)
    power = 1
    j = 0
    while power != target:
        power = power * generator % modulus
        j += 1
        require(j <= 3 ** r, 'Failed obligation: j <= 3 ** r')
    E = 2 * period * j
    repeat = 2 * period * 3 ** (r - valuation(period, 3))
    while E < 32:
        E += repeat
    x = (1 << r) * (((1 << E) * z + 1) // den) - 1
    nxt = (3 * x + 1) // 2
    L = r + E + s
    require(x % 3 == 2 and x % 4 == 3, 'Failed obligation: x % 3 == 2 and x % 4 == 3')
    require(x.bit_length() == L == nxt.bit_length(), 'Failed obligation: x.bit_length() == L == nxt.bit_length()')
    q = x
    for _ in range(r):
        require(q > 1 and q & 1, 'Failed obligation: q > 1 and q & 1')
        q = step(q)
    require(q == (1 << E) * z and valuation(q, 2) == E, 'Failed obligation: q == (1 << E) * z and valuation(q, 2) == E')
    q >>= E
    for _ in range(s + 1):
        require(q > 1 and q & 1, 'Failed obligation: q > 1 and q & 1')
        q = step(q)
    return dict(r=r, s=s, period=period, y=y, E=E, bits=L, x=x, target=nxt)

def prefix_case(w, R):
    word = [1] + w
    a, B = affine(word)
    o = sum(word)
    S = len(word)
    modulus = 3 ** (o + 1)
    t = (2 ** S + B + 2 * 3 ** o) * pow(2 ** (S + R), -1, modulus) % modulus
    t += modulus
    target = (1 << R) * t - 1
    source = ((1 << S) * target - B) // a
    require(source % 3 == 2 and source > 1, 'Failed obligation: source % 3 == 2 and source > 1')
    x = source
    for bit in word:
        require(x > 1 and x & 1 == bit, 'Failed obligation: x > 1 and x & 1 == bit')
        x = step(x)
    require(x == target, 'Failed obligation: x == target')
    require(abs(source.bit_length() - R) <= 4 * S + 10, 'Failed obligation: abs(source.bit_length() - R) <= 4 * S + 10')
    require(abs(target.bit_length() - R) <= 4 * S + 10, 'Failed obligation: abs(target.bit_length() - R) <= 4 * S + 10')
    return dict(prefix=''.join(map(str, w)), R=R, source_bits=source.bit_length(), target_bits=target.bit_length(), source=source, target=target)

def run_checks():
    ud, uf, _ = union_control()
    shifts = []
    for r, period in ((8, 1), (8, 2), (9, 3), (9, 5), (10, 6)):
        for s in (3, 7, 11):
            out = shift_case(r, s, period)
            require(not uf[run(ud, out['x'])] and (not uf[run(ud, out['target'])]), "Failed obligation: not uf[run(ud, out['x'])] and (not uf[run(ud, out['target'])])")
            shifts.append({key: v for key, v in out.items() if key not in ('x', 'target')})
    prefixes = []
    for length in range(5):
        for value in range(1 << length):
            w = [value >> i & 1 for i in range(length)]
            for R in (12, 23, 40):
                out = prefix_case(w, R)
                require(not uf[run(ud, out['source'])] and (not uf[run(ud, out['target'])]), "Failed obligation: not uf[run(ud, out['source'])] and (not uf[run(ud, out['target'])])")
                prefixes.append({key: v for key, v in out.items() if key not in ('source', 'target')})
    result = dict(shift_cases=shifts, predecessor_cases=len(prefixes), prefix_details=prefixes)
    return result
