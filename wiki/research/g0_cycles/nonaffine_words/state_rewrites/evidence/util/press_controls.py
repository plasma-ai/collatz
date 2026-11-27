"""Control tests of the grammar and of unrestricted affine anchor guessing."""
import json
from fractions import Fraction as Q
from pathlib import Path
from .core import carry, det, native, phases, period, iterate, odd_step
from .chainfree_family import P, N, START

def cycle(seed, m, d):
    x = Q(seed)
    w = []
    seen = set()
    while x not in seen:
        seen.add(x)
        x, e = odd_step(x, d, m)
        w.append(e)
    if not x == seed:
        raise ValueError('x == seed')
    return tuple(w)

def recognize(w):
    accepted = []
    for rot in range(len(w)):
        ww = w[rot:] + w[:rot]
        for initial in [0, 1]:
            todo = [(0, initial, (), ())]
            while todo:
                i, state, out, names = todo.pop()
                if i == len(w):
                    if state == initial:
                        accepted.append((rot, initial, out, names))
                    continue
                for name, b in [('P', P), ('N', N)]:
                    inp = b['u'] if state == 0 else b['v']
                    if ww[i:i + len(inp)] == inp:
                        todo.append((i + len(inp), 1 - state, out + b['f'], names + (name,)))
    return accepted

def check(name, w, m, d):
    xs = phases(w, d, m)
    result = {'name': name, 'm': m, 'd': d, 'K': period(w), 'A': sum(w), 'grammar_admissions': len(recognize(w)), 'anchor_maps': []}
    for a, b in [(2, -5), (4, -3)]:
        closes = []
        positive = 0
        first_failure = None
        for i, x in enumerate(xs):
            z = a * x + b * d
            positive += z > 0
            zz, f = iterate(z, len(w), d, m)
            if zz == z:
                closes.append({'phase': i, 'word': f, 'counts': [len(f), sum(f)], 'period': period(f), 'positive': z > 0})
            elif first_failure is None and z > 0:
                first_failure = {'phase': i, 'z': str(z), 'after_K': str(zz), 'output_word': f, 'output_clock': sum(f)}
        result['anchor_maps'].append({'a': a, 'b': b, 'positive': positive, 'closes': closes, 'failure': first_failure})
    return result
