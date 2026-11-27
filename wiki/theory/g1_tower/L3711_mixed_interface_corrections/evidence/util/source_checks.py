"""Exact dyadic source identities, untwisted phases, and measure controls."""
from checks import require
from fractions import Fraction as Q
from pathlib import Path
import argparse
import json
import time
import sympy as sp
from polynomials import orbit, fit, inner, multiply, adjoint

def source_residue(bits, a=3, c=1):
    odd_count, carry = (0, 0)
    for t, bit in enumerate(bits):
        if bit:
            odd_count += 1
            carry = a * carry + 2 ** t
    modulus = 2 ** len(bits)
    residue = -c * carry * pow(a ** odd_count, -1, modulus) % modulus
    return (residue, odd_count, carry)

def marks(xs, a=3):
    scale, out = (Q(1), [])
    for x in xs:
        out.append(scale * x)
        scale *= Q(2, a if x % 2 else 1)
    return out

def identities():
    checked, source_rows, cycle_rows = (0, [], [])
    for a, c in ((3, 1), (3, -1), (5, 1), (5, -1)):
        for n in range(1, 65):
            xs = orbit(n, 65, a, c)
            ys = marks(xs, a)
            require(ys[0] == n and min(ys) > 0, 'ys[0] == n and min(ys) > 0')
            for count in (1, 2, 8, 16, 32, 64):
                residue, o, carry = source_residue([x % 2 for x in xs[:count]], a, c)
                require(residue == n % 2 ** count, 'residue == n % 2 ** count')
                require(2 ** count * xs[count] == a ** o * n + c * carry, '2 ** count * xs[count] == a ** o * n + c * carry')
                checked += 1
            for t, x in enumerate(xs[:-1]):
                expected = Q(a * x + c, a * x) if x % 2 else Q(1)
                require(ys[t + 1] / ys[t] == expected, 'ys[t + 1] / ys[t] == expected')
            f = {(t, y): 1 for t, y in enumerate(ys)}
            h = {(0, Q(1)): 1, (1, Q(1)): -1}
            hf = multiply(h, f, 'mul')
            odd = sum((x % 2 for x in xs[:-1]))
            require(inner(h, h) + inner(hf, hf) == 4 + 2 * odd, 'inner(h, h) + inner(hf, hf) == 4 + 2 * odd')
    bits = [bit for d in range(1, 33) for bit in [1] * d + [0]]
    for count in (4, 8, 16, 32, 64, 128, 256):
        residue, _, _ = source_residue(bits[:count])
        xs = orbit(residue, count)
        require([x % 2 for x in xs] == bits[:count], '[x % 2 for x in xs] == bits[:count]')
        source_rows.append({'N': count, 'formal_least_residue': str(residue), 'selector_squared_norm': str(2 ** count)})
    for n, a, c, period in ((1, 3, 1, 2), (1, 3, -1, 1), (5, 3, -1, 3), (17, 3, -1, 11), (1, 5, 1, 5), (13, 5, 1, 7)):
        xs = orbit(n, 100 + period, a, c)
        o = sum((x % 2 for x in xs[:period]))
        ratio = Q(2 ** period, a ** o)
        ys = marks(xs, a)
        require(all((ys[t + period] == ratio * ys[t] for t in range(100))), 'all((ys[t + period] == ratio * ys[t] for t in range(100)))')
        for count in (1, period, 2 * period + 1, 100):
            f = {(t, y): 1 for t, y in enumerate(ys[:count])}
            h = {(0, Q(1)): 1, (period, ratio): -1}
            hf = multiply(h, f, 'mul')
            en = inner(h, h) + inner(hf, hf)
            require(en <= 2 + 2 * period, 'en <= 2 + 2 * period')
            cycle_rows.append({'seed': n, 'a': a, 'c': c, 'N': count, 'period': period, 'twist': str(ratio), 'energy': en})
    hilbert_rows = []
    for order in range(1, 11):
        det = sp.det(sp.Matrix([[sp.Rational(1, i + j + 1) for j in range(order)] for i in range(order)]))
        require(det > 0, 'det > 0')
        hilbert_rows.append({'order': order, 'Hilbert_determinant': str(det)})
    moment_rows = []
    for n, count, a, c in ((65535, 23, 3, 1), (382683, 57, 3, 1), (7, 64, 5, 1)):
        xs = orbit(n, count, a, c)
        require(len(set(xs)) == len(xs), 'len(set(xs)) == len(xs)')
        ratios = [Q(a * x + c, a * x) for x in xs[:-1] if x % 2]
        require(len(set(ratios)) == len(ratios), 'len(set(ratios)) == len(ratios)')
        require(not set(ratios) & {1 / r for r in ratios}, 'not set(ratios) & {1 / r for r in ratios}')
        r = len(ratios)
        w = {(0, Q(1)): 4 + 2 * r}
        for q in ratios:
            w[0, q] = w.get((0, q), 0) - 1
            w[0, 1 / q] = w.get((0, 1 / q), 0) - 1
        mean = w.pop((0, Q(1)))
        require(inner(w, w) == 2 * r, 'inner(w, w) == 2 * r')
        require(mean == 4 + 2 * r, 'mean == 4 + 2 * r')
        sq = sum((Q(1, x * x) for x in xs[:-1] if x % 2), Q(0))
        interval_upper = 4 + sq / (3 * (a - 1) ** 2)
        moment_rows.append({'seed': n, 'N': count, 'a': a, 'c': c, 'odd_steps': r, 'Haar_energy': mean, 'centered_variance': 2 * r, 'Mellin_interval_upper': str(interval_upper), 'Mellin_interval_upper_float': float(interval_upper)})
    return {'checked_source_equalities': checked, 'formal_source_lifts': source_rows, 'controls': cycle_rows, 'nonzero_Hankel_witnesses': hilbert_rows, 'Mellin_vs_Haar': moment_rows}
