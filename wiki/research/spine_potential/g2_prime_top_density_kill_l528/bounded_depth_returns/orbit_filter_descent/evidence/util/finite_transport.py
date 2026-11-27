"""Exact adversarial tests for the affine-machine normalization argument.

These finite tests check algebra and examples, not its universal quantifiers.
Run from the repository root under the memory wrapper. No external packages.
"""
from fractions import Fraction as Q
from itertools import product

def parity(x):
    if not x.denominator % 2:
        raise RuntimeError('Exact obligation failed: x.denominator % 2')
    return x.numerator % 2

def step(x, multiplier=3, additive=1):
    return (multiplier * x + additive) / 2 if parity(x) else x / 2

def iterate(x, n, multiplier=3, additive=1):
    for _ in range(n):
        x = step(x, multiplier, additive)
    return x

def inverse(word, multiplier=3, additive=1):
    a, b = (Q(1), Q(0))
    for bit in reversed(word):
        if bit:
            a, b = (2 * a / multiplier, (2 * b - additive) / multiplier)
        else:
            a, b = (2 * a, 2 * b)
    return (a, b)

def successor(state, bit, multiplier=3, additive=1):
    a, b = state
    output = parity(a * bit + b)
    ap = a * Q(multiplier ** output, multiplier ** bit)
    bp = (multiplier ** output * b + additive * output - ap * additive * bit) / 2
    return (ap, bp)

def closed_kernel(states, multiplier=3, additive=1):
    states = set(states)
    while True:
        new = {s for s in states if all((successor(s, e, multiplier, additive) in states for e in (0, 1)))}
        if new == states:
            return states
        states = new

def transport_controls():
    out = []
    for multiplier, additive in [(3, 1), (3, -1), (5, 1)]:
        for m in range(5):
            maps = {inverse(w, multiplier, additive) for w in product((0, 1), repeat=m)}
            if not len(maps) == 2 ** m:
                raise RuntimeError('Exact obligation failed: len(maps) == 2 ** m')
            if not closed_kernel(maps, multiplier, additive) == maps:
                raise RuntimeError('Exact obligation failed: closed_kernel(maps, multiplier, additive) == maps')
            for a, b in maps:
                for x in range(24):
                    if not iterate(a * x + b, m, multiplier, additive) == x:
                        raise RuntimeError('Exact obligation failed: iterate(a * x + b, m, multiplier, additive) == x')
            out.append({'multiplier': multiplier, 'additive': additive, 'delay': m, 'states': len(maps)})
        counts = {0: 0, 1: 0, 2: 0}
        for m in range(4):
            for u in product((0, 1), repeat=m):
                a, b = inverse(u, multiplier, additive)
                for e in (0, 1):
                    k = 2 if m >= 1 and e else 0 if m < 3 else 1
                    v = (u + (e,))[k:]
                    ap, bp = inverse(v, multiplier, additive)
                    counts[k] += 1
                    for x in range(e, 40, 2):
                        if not iterate(a * x + b, k, multiplier, additive) == ap * step(Q(x), multiplier, additive) + bp:
                            raise RuntimeError('Exact obligation failed: iterate(a * x + b, k, multiplier, additive) == ap * step(Q(x), multiplier, additive) + bp')
                    if not len(v) == len(u) + 1 - k:
                        raise RuntimeError('Exact obligation failed: len(v) == len(u) + 1 - k')
        out.append({'multiplier': multiplier, 'additive': additive, 'variable_clock_edges': counts})
    return out

def finite_affine_search():
    offsets = {Q(n, d) for d in [1, 3, 5, 7, 9, 27, 81] for n in range(-4 * d, 4 * d + 1)}
    out = []
    for m in range(4):
        slopes = {2 ** m * Q(3) ** c * unit for c in range(-5, 4) for unit in [Q(1), Q(5), Q(1, 5), Q(7, 5)]}
        states = {(a, b) for a in slopes for b in offsets}
        kernel = closed_kernel(states)
        expected = {inverse(w) for w in product((0, 1), repeat=m)}
        if not kernel == expected:
            raise RuntimeError((m, kernel ^ expected))
        out.append({'delay': m, 'initial_states': len(states), 'closed_states': len(kernel)})
    return out

def finite_clock_counterexample():
    m, r, y, completion = (1, 0, 1, 2)
    if not iterate(Q(m), r) == y:
        raise RuntimeError('Exact obligation failed: iterate(Q(m), r) == y')
    if not iterate(Q(m), 2) == m:
        raise RuntimeError('Exact obligation failed: iterate(Q(m), 2) == m')
    for j in range(20):
        if not (r == 0 and completion == 2):
            raise RuntimeError('Exact obligation failed: r == 0 and completion == 2')
    return {'source': m, 'output_clock': r, 'endpoint': y, 'observed_completion': completion, 'full_depth_envelope': 3, 'period': 2}
