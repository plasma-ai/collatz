import json
from fractions import Fraction as Q
from pathlib import Path
from .core import carry as C, det as D, phases, period, native
PLUS = {'u': (1, 1, 1, 1, 2, 1, 2, 1, 1, 1, 4, 1, 2, 2, 3), 'v': (2, 1, 3, 3, 1, 2, 1, 2, 1, 1, 2, 1, 1, 2, 1), 'f': (1, 1, 2, 1, 1, 1, 1, 2, 1, 1, 3, 1, 1, 6, 1)}
MINUS = {'u': (1, 1, 1, 1, 1, 1, 1, 2, 1, 1, 3, 1, 6, 1), 'v': (2, 1, 2, 1, 5, 1, 1, 2, 1, 1, 1, 2, 1, 1), 'f': (1, 1, 1, 1, 1, 2, 1, 2, 1, 1, 3, 3, 3, 1)}
PLUS_MARKED = {'u': (1, 1, 1, 1, 1, 1, 1, 1, 3, 1, 4, 1, 2, 2, 3), 'v': (2, 1, 2, 1, 2, 5, 1, 1, 1, 1, 2, 1, 1, 2, 1), 'f': (1, 1, 1, 1, 1, 1, 3, 2, 1, 2, 1, 1, 1, 6, 1)}

def build(seq, plus=PLUS_MARKED):
    u, v, f = ((), (), ())
    for i, letter in enumerate(seq):
        b = plus if letter == '+' else MINUS
        u += b['u' if i % 2 == 0 else 'v']
        v += b['v' if i % 2 == 0 else 'u']
        f += b['f']
    if not len(seq) % 2 == 1:
        raise ValueError('len(seq) % 2 == 1')
    if not (len(u) == len(v) == len(f) and sum(u) == sum(v) == sum(f)):
        raise ValueError('len(u) == len(v) == len(f) and sum(u) == sum(v) == sum(f)')
    E = (1 << sum(f)) + 3 ** len(f)
    if not (C(u) == 4 * C(f) - 3 * E and C(v) == 4 * C(f) + 3 * E):
        raise ValueError('C(u) == 4 * C(f) - 3 * E and C(v) == 4 * C(f) + 3 * E')
    return (u, v, f)

def balanced(r):
    b = next((j for j in range(1, r) if 2 ** (22 * r + 2 * j) > 3 ** (14 * r + j)))
    a = r - b
    left = {'-': a, '+': b}
    seq = []
    k = 0
    A = 0
    while left['-'] or left['+']:
        letter = '+' if 3 ** k >= 2 ** A else '-'
        if not left[letter]:
            letter = '-' if letter == '+' else '+'
        left[letter] -= 1
        seq.append(letter)
        k += 15 if letter == '+' else 14
        A += 24 if letter == '+' else 22
    return ''.join(seq)

def run(seq, plus=PLUS_MARKED):
    u, v, f = build(seq, plus)
    w = u + v
    Ds = D(w)
    Dt = D(f)
    q = native(w)
    if not q == native(f):
        raise ValueError('q == native(f)')
    xs, zs = (phases(w), phases(f))
    if not (xs[0] == 4 * zs[0] + 3 and xs[len(u)] == 4 * zs[0] - 3):
        raise ValueError('xs[0] == 4 * zs[0] + 3 and xs[len(u)] == 4 * zs[0] - 3')
    if not all(((q * x).denominator == 1 for x in xs + zs)):
        raise ValueError('all(((q * x).denominator == 1 for x in xs + zs))')
    if not (q * C(w) % Ds == 0 and q * C(f) % Dt == 0):
        raise ValueError('q * C(w) % Ds == 0 and q * C(f) % Dt == 0')
    p1, p2 = (period(w), period(f))
    if not p2 < p1:
        raise ValueError('p2 < p1')
    inv = 4 * zs[0] + 3
    if not inv == xs[0]:
        raise ValueError('inv == xs[0]')
    sm = Q(3 ** 14, 1 << 22)
    kmin = min((Q(C(b['f']), 1 << sum(b['f'])) for b in [MINUS, plus]))
    gamma = Q(1)
    for block in [MINUS, plus]:
        for key in ['u', 'v']:
            a0 = 0
            for j, e in enumerate(block[key]):
                gamma = min(gamma, Q(3 ** j, 1 << a0))
                a0 += e
    prefixes = [Q(1)]
    for letter in seq:
        prefixes.append(prefixes[-1] * (sm * Q(3, 4) if letter == '+' else sm))
    if not Q(3, 4) < prefixes[-1] < 1:
        raise ValueError('Q(3, 4) < prefixes[-1] < 1')
    if not (min(prefixes) >= Q(3, 4) and max(prefixes) <= sm):
        raise ValueError('min(prefixes) >= Q(3, 4) and max(prefixes) <= sm')
    lower_bound = gamma * (9 * kmin * len(seq) / sm - 3)
    if not min(xs) >= lower_bound:
        raise ValueError('min(xs) >= lower_bound')
    return {'blocks': len(seq), 'minus': seq.count('-'), 'plus': seq.count('+'), 't': len(f), 'R': sum(f), 'D_sign': (Dt > 0) - (Dt < 0), 'source_period': p1, 'target_period': p2, 'source_min': str(min(xs)), 'source_min_float': float(min(xs)), 'target_min': str(min(zs)), 'target_min_float': float(min(zs)), 'native_digits': len(str(q)), 'source_fives': w.count(5), 'proved_source_min_bound': str(lower_bound), 'proved_source_min_bound_float': float(lower_bound)}
