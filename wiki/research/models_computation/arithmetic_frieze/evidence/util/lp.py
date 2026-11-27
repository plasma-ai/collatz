"""Exact LP mutation tests over Z[m] for the directed cyclic linear seed.

No theorem about weighted or specialized graph LP algebras is assumed.
The normalization and polynomial-update rules are implemented directly.
"""
from collections import deque
from fractions import Fraction
from itertools import product
import argparse
import json
from math import prod
import sympy as s

def primitive_laurent(expr, variables):
    """Remove only variable monomial factors; retain coefficient content."""
    expr = s.cancel(expr)
    num, den = s.fraction(expr)
    if not len(s.Poly(den, *variables).terms()) == 1:
        raise ValueError((expr, den))
    poly = s.Poly(num, *variables)
    mins = [min((t[0][i] for t in poly.terms())) for i in range(len(variables))]
    num = s.cancel(num / prod((v ** e for v, e in zip(variables, mins))))
    scalar = den.subs(dict.fromkeys(variables, 1))
    num = s.cancel(num / scalar)
    if not s.fraction(num)[1] == 1:
        raise ValueError(num)
    if s.Poly(num, *variables).LC().could_extract_minus_sign():
        num = -num
    return s.expand(num)

def hats(polys, xs, m):
    t = s.Symbol('t')
    out = []
    for i, f in enumerate(polys):
        h = f
        for j, g in enumerate(polys):
            if i == j:
                continue
            num = s.fraction(s.cancel(f.subs(xs[j], g / t)))[0]
            exponent = 0
            variables = xs + (m, t)
            while True:
                quotient, remainder = s.div(num, g, *variables)
                if remainder != 0:
                    break
                exponent += 1
                num = quotient
            h /= xs[j] ** exponent
        out.append(s.cancel(h))
    return out

def mutate(polys, xs, m, i):
    hs = hats(polys, xs, m)
    out = list(polys)
    for j, f in enumerate(polys):
        if j == i or not f.has(xs[i]):
            continue
        h0 = s.cancel(hs[i].subs(xs[j], 0))
        if not h0 not in (s.zoo, s.nan):
            raise ValueError((polys, i, j))
        g = primitive_laurent(f.subs(xs[i], h0 / xs[i]), xs)
        h = primitive_laurent(h0, xs)
        while True:
            d = s.gcd(g, h)
            if d in (1, -1):
                break
            g = s.cancel(g / d)
        out[j] = primitive_laurent(g, xs)
    return (tuple(out), s.cancel(hs[i] / xs[i]))

def named_variables(n, m, orig):
    ys = tuple(((m * orig[(i - 1) % n] + 1) / orig[i] for i in range(n)))
    d = s.cancel(prod(ys) - m ** n)
    return dict([(f'X{i}', orig[i]) for i in range(n)] + [(f'Y{i}', ys[i]) for i in range(n)] + [('D', d)])

def candidate_polys(labels, xs, m):
    n = len(labels)
    slot = {a: x for a, x in zip(labels, xs)}
    active = {int(a[1:]) for a in labels if a.startswith('Y')}
    inactive = {int(a[1:]) for a in labels if a.startswith('X')}

    def closure(k):
        answer = m ** (n - 1)
        term = 1
        for r in range(1, n):
            term *= slot[f'Y{(k + r) % n}']
            answer += m ** (n - 1 - r) * term
        return s.expand(answer)
    out = []
    for a in labels:
        if a == 'D':
            k = next((k for k in range(n) if k not in active))
            out.append(closure(k))
        elif not inactive:
            out.append(slot['D'] + m ** n)
        else:
            i = int(a[1:])
            if len(inactive) == 1 and i in inactive:
                out.append(closure(i))
                continue
            j = (i - 1) % n
            while j not in inactive:
                j = (j - 1) % n
            r = (i - j) % n
            if not r:
                raise ValueError('exact identity failed')
            answer = m ** r * slot[f'X{j}'] + m ** (r - 1)
            term = 1
            for t in range(1, r):
                term *= slot[f'Y{(j + t) % n}']
                answer += m ** (r - 1 - t) * term
            out.append(s.expand(answer))
    return tuple(out)

def predicted_neighbor(labels, i):
    n = len(labels)
    out = list(labels)
    a = out[i]
    if a == 'D':
        active = {int(b[1:]) for b in labels if b.startswith('Y')}
        out[i] = f'X{next((k for k in range(n) if k not in active))}'
    elif 'D' in labels:
        active = {int(b[1:]) for b in labels if b.startswith('Y')}
        out[i] = f'Y{next((k for k in range(n) if k not in active))}'
    elif a.startswith('Y'):
        out[i] = 'X' + a[1:]
    elif sum((b.startswith('X') for b in labels)) == 1:
        out[i] = 'D'
    else:
        out[i] = 'Y' + a[1:]
    return tuple(out)

def check_pattern(n, all_ordered=False):
    m = s.Symbol('m')
    xs = s.symbols('z:' + str(n))
    orig = s.symbols('x:' + str(n))
    named = named_variables(n, m, orig)
    start = tuple((f'X{i}' for i in range(n)))
    queue = deque([start])
    seen = {start if all_ordered else frozenset(start)}
    edges = 0
    while queue:
        labels = queue.popleft()
        fs = candidate_polys(labels, xs, m)
        for i in range(n):
            actual, new_expr = mutate(fs, xs, m, i)
            target = predicted_neighbor(labels, i)
            expected = candidate_polys(target, xs, m)
            if not actual == expected:
                raise ValueError((n, labels, i, actual, expected))
            evaluated = new_expr.subs({x: named[a] for a, x in zip(labels, xs)}, simultaneous=True)
            if not s.cancel(evaluated - named[target[i]]) == 0:
                raise ValueError((labels, i))
            edges += 1
            key = target if all_ordered else frozenset(target)
            if key not in seen:
                seen.add(key)
                queue.append(target)
    if not len(seen) == (2 ** n + n - 1) * (s.factorial(n) if all_ordered else 1):
        raise ValueError('exact identity failed')
    return {'n': n, 'clusters': len(seen), 'directed_mutations': edges, 'variables': list(named), 'coefficient_ring': 'Z[m]'}

def calibration(xs, m=3, c=1):
    xs = [Fraction(x) for x in xs]
    n = len(xs)
    qs = [(m * xs[i - 1] + c) / xs[i] for i in range(n)]
    d = prod(qs) - m ** n
    cs = []
    for k in range(n):
        term = Fraction(1)
        v = m ** (n - 1)
        for r in range(1, n):
            term *= qs[(k + r) % n]
            v += m ** (n - 1 - r) * term
        cs.append(v)
        if not d * xs[k] == c * v:
            raise ValueError('exact identity failed')
    return {'x': list(map(str, xs)), 'incoming_q': list(map(str, qs)), 'D': str(d), 'closure_numerators': list(map(str, cs)), 'all_positive_integral': all((v > 0 and v.denominator == 1 for v in xs + qs + [d])), 'unit_variables': [str(v) for v in xs + qs + [d] if v == 1]}
