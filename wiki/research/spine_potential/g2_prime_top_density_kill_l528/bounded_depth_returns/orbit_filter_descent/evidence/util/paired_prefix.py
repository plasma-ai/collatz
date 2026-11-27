"""Exact paired-prefix and local fractional-window checks; no infinite orbit is asserted."""
from fractions import Fraction as Q
from itertools import product
P, B = (243, 128)
Z = Q(B, P)

def periodic_value(prefix, period):
    tail = sum((Q(9 - e, P) * Z ** i for i, e in enumerate(period)))
    tail /= 1 - Z ** len(period)
    return sum((Q(9 - e, P) * Z ** i for i, e in enumerate(prefix))) + Z ** len(prefix) * tail

def predecessor_test():
    edge_rows = []
    for h, e in product((8, 9), (0, 1)):
        delta = 9 - h
        h1 = 9 - e
        if not B * h1 - P * h == P * delta - B * e + 9 * B - 9 * P:
            raise RuntimeError('B * h1 - P * h == P * delta - B * e + 9 * B - 9 * P')
        edge_rows.append([h, e, delta, h1])
    count = 0
    for ell in range(1, 13):
        for word in product((0, 1), repeat=ell):
            v = periodic_value((), word)
            for h in (8, 9):
                w = periodic_value((9 - h,), word)
                if not P * w == B * v + h:
                    raise RuntimeError('P * w == B * v + h')
                count += 1
    guards = {str(h): -h * pow(B, -1, P) % P for h in (8, 9)}
    ordinary = []
    tape = tuple((int(c) for c in '001101' * 4))
    modulus = B ** len(tape)
    v_residue = 0
    for e in reversed(tape):
        v_residue = (B * v_residue + 9 - e) * pow(P, -1, modulus) % modulus
    for h in (8, 9):
        v = v_residue + modulus * ((int(guards[str(h)]) - v_residue) * pow(modulus, -1, P) % P)
        w = (B * v + h) // P
        if not (0 < w < v and B * v + h == P * w):
            raise RuntimeError('0 < w < v and B * v + h == P * w')
        chain = [v]
        for e in tape:
            num = P * chain[-1] - 9 + e
            if not num % B == 0:
                raise RuntimeError('num % B == 0')
            chain.append(num // B)
        x, y = (36 * v - 5, 36 * w - 5)
        z = y
        for _ in range(7):
            z = (3 * z + 1) // 2 if z % 2 else z // 2
        if not z == x:
            raise RuntimeError('z == x')
        ordinary.append(dict(h=h, v=v, w=w, input_macro_length=len(tape), literal_seeds=[x, y]))
    if not Q(B + 9, P).denominator == P:
        raise RuntimeError('Q(B + 9, P).denominator == P')
    return dict(edges=edge_rows, periodic_checks=count, guards=guards, positive_finite_examples=ordinary, noninteger_example=dict(v=1, h=9, w=str(Q(B + 9, P))))

def window_boundary_test():
    rows = []
    for digit in (-1, 2):
        v0 = (9 - digit) * pow(P, -1, B) % B
        if digit == -1:
            V0 = Q(1, 10000)
        else:
            V0 = Q(1, 120)
        V1 = (P * V0 - digit) / B
        v1 = Q(P * v0 - 9 + digit, B)
        if not v1.denominator == 1:
            raise RuntimeError('v1.denominator == 1')
        kappa = v0 - Q(9, 115) + V0
        for j, V, v in ((0, V0, v0), (1, V1, v1)):
            if not 0 <= V <= Q(1, 115):
                raise RuntimeError('0 <= V <= Q(1, 115)')
            if not kappa * (P / Q(B)) ** j + Q(9, 115) - V == v:
                raise RuntimeError('kappa * (P / Q(B)) ** j + Q(9, 115) - V == v')
            frac = kappa * (P / Q(B)) ** j % 1
            if not Q(106, 115) <= frac <= Q(107, 115):
                raise RuntimeError('Q(106, 115) <= frac <= Q(107, 115)')
        rows.append(dict(digit=digit, v0=v0, v1=int(v1), kappa=str(kappa), V0=str(V0), V1=str(V1)))
    if not Q(8, 115).denominator != 1:
        raise RuntimeError('Q(8, 115).denominator != 1')
    return rows
