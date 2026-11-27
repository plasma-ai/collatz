"""Exact full-prefix price of rational/periodic continuations, with native guards.

The finite realizers vary with the word. These are first tests and never a
claim about one infinite ordinary source.
"""
from .common import need
from fractions import Fraction as F
from pathlib import Path
from math import gcd, log2
import json
import sys
from .common import native

def lg(x):
    x = F(x)
    return log2(x.numerator) - log2(x.denominator)

def evaluate(poly, x):
    return sum((F(c) * x ** i for i, c in enumerate(poly)))

def realize(bits, p, q, coset=0, mod=1):
    c = p - q
    B = 0
    for j, e in enumerate(bits):
        B = p * B + c * q ** j * e
    modulus = q ** len(bits)
    residue = -B * pow(p ** len(bits), -1, modulus) % modulus
    y = residue + modulus * ((coset - residue) * pow(modulus, -1, mod) % mod) if mod > 1 else residue
    if y == 0:
        y = modulus * mod
    ys = [y]
    for j, e in enumerate(bits):
        z = p * ys[-1] + c * e
        need(z % q == 0, 'Exact evidence obligation at source line 34')
        ys.append(z // q)
        need(q ** (j + 1) * ys[-1] == p ** (j + 1) * y + sum((c * bits[k] * p ** (j - k) * q ** k for k in range(j + 1))), 'Exact evidence obligation at source line 36')
    return ys

def chart_y(x, p):
    if p == 9:
        return F(x + 5, 2)
    if p == 243:
        return F(115 * x + 251, 36)
    if p == 2187:
        return F(139 * (x + 17), 128)
    raise ValueError(p)

def chart_x(y, p):
    if p == 9:
        return F(2 * y - 5)
    if p == 243:
        return F(36 * y - 251, 115)
    if p == 2187:
        return F(128 * y - 2363, 139)
    raise ValueError(p)
WORDS = {9: ('110', '101'), 243: ('1110110', '1101110'), 2187: ('11110111000', '11110110100')}

def delayed_case(p, q, N):
    L = 3 * N // 4
    J = N + L + 1
    bits = [int(j == L or (j >= L + 2 and (j - L - 2) % 4 < 2)) for j in range(J)]
    mod = p - q if p != 9 else 1
    coset = 106 if p == 243 else 0
    ys = realize(bits, p, q, coset, mod)
    y0 = ys[0]
    need(y0 % q ** L == 0, 'Exact evidence obligation at source line 64')
    P = [0] * L + [1, -1, 2, -1]
    Q = [1, -1, 1, -1]
    D = L + 3
    beta = F(q, p)
    for j in range(J):
        need(sum((Q[k] * bits[j - k] for k in range(min(j, 3) + 1))) == (P[j] if j < len(P) else 0), 'Exact evidence obligation at source line 67')
    Z = F(p) ** D * (p * y0 * evaluate(Q, beta) + (p - q) * evaluate(P, beta))
    need(Z.denominator == 1 and Z > 0 and (int(Z) % q ** J == 0), 'Exact evidence obligation at source line 69')
    Z2 = p ** (L + 1) * (p * p + q * q) * y0 + q ** L * (p ** 3 - p * p * q + 2 * p * q * q - q ** 3)
    need(Z == (p - q) * Z2 and Z2 % q ** J == 0, 'Exact evidence obligation at source line 71')
    floor_rational = F(q ** J - q ** L * (p ** 3 - p * p * q + 2 * p * q * q - q ** 3), p ** (L + 1) * (p * p + q * q))
    exact_floor = max(q ** L, (floor_rational.numerator + floor_rational.denominator - 1) // floor_rational.denominator)
    need(y0 >= exact_floor, 'Exact evidence obligation at source line 74')
    u = L + 2
    h = 4
    C = sum((bits[u + j] * p ** (h - 1 - j) * q ** j for j in range(h)))
    defect = (p ** h - q ** h) * ys[u] + (p - q) * C
    need(defect > 0 and defect % q ** (J - u) == 0, 'Exact evidence obligation at source line 78')
    need(q ** J <= p ** u * (p ** h - q ** h) * (y0 + 1), 'Exact evidence obligation at source line 79')
    x0 = chart_x(y0, p)
    need(x0.denominator == 1 and x0 > 0, 'Exact evidence obligation at source line 81')
    literal = [int(b) for e in bits for b in WORDS[p][e]]
    data = native(int(x0), len(literal))
    need(data[4] == literal, 'Exact evidence obligation at source line 84')
    s = len(WORDS[p][0])
    for j, y in enumerate(ys):
        need(chart_y(data[0][j * s], p) == y, 'Exact evidence obligation at source line 86')
    for j in range(len(literal) + 1):
        need(2 ** j * data[0][j] == 3 ** data[6][j] * int(x0) + data[5][j], 'Exact evidence obligation at source line 89')
    return dict(p=p, q=q, N=N, L=L, J=J, source_y=str(y0), source_x=str(x0), log2_y=lg(F(y0)), initial_zero_charge=lg(F(q ** L)), exact_source_floor=str(exact_floor), log2_exact_source_floor=lg(F(exact_floor)), whole_prefix_floor=lg(F(q ** J, p ** u * (p ** h - q ** h))), exact_rational_value=str(Z), primitive_c_removed_value=str(Z2), periodic_defect=str(defect), terminal_y=str(ys[-1]), terminal_original_bank=dict(clock=len(literal), odds=data[6][-1], offset=str(data[5][-1])), full_original_guards=True)

def signed_cycle(seed, m, c):
    ns = [seed]
    B = 0
    odd = 0
    j = 0
    while True:
        bit = ns[-1] % 2
        if bit:
            B = m * B + 2 ** j
            odd += 1
        ns.append((m * ns[-1] + c) // 2 if bit else ns[-1] // 2)
        j += 1
        if ns[-1] == seed:
            break
        need(j < 100, 'Exact evidence obligation at source line 108')
    p = m ** odd
    q = 2 ** j
    need((p - q) * seed + c * B == 0, 'Exact evidence obligation at source line 110')
    return dict(seed=seed, m=m, c=c, p=p, q=q, offset=B, defect=0, period=j)
