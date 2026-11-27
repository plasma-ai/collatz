"""Exact integer paths, rational prices, lattice and determinant fixtures."""

from fractions import Fraction as F
from itertools import product
from pathlib import Path
from math import gcd

R = F(9, 8)


def need(ok, message):
    if not ok:
        raise ValueError(message)


def path(g, word):
    states = [g]
    for e in word:
        need((9 * g + e) % 8 == 0, 'exact finite obligation')
        g = (9 * g + e) // 8
        states.append(g)
    return states


def source(word):
    p = sum((e * 8**i * 9 ** (len(word) - i - 1) for i, e in enumerate(word)))
    modulus = 8 ** len(word)
    c = -p * pow(9 ** len(word), -1, modulus) % modulus
    return c or modulus


def filter_price(c, m):
    d = len(c) - 1
    u = []
    for i in range(d + 1):
        u.append(sum((F(c[j], 9) * F(8, 9) ** (i - j) for j in range(i + 1)), F(0)))
    norm = sum(map(abs, u[:-1])) + 9 * abs(u[-1])
    evaluation = sum((a * R**j for j, a in enumerate(c)), F(0))
    return ((8**m - 2 * norm) / abs(evaluation / 8) - 1, norm)


def uv_lattice():
    U = (0, 0, 1, 1) * 3
    V = (0, 0, 1, 0, 1, 1) * 2
    p, q = (9**12, 8**12)
    a = sum((e * 8**i * 9 ** (11 - i) for i, e in enumerate(U)))
    b = sum((e * 8**i * 9 ** (11 - i) for i, e in enumerate(V)))
    D = a - b
    M = 512 * 729
    odd = D // M
    need(D == 2042786304 and odd == 5473, 'exact finite obligation')
    r2 = source(U) % 512
    r3 = a * pow(q, -1, 729) % 729
    rM = r2 + 512 * ((r3 - r2) * pow(512, -1, 729) % 729)
    need(
        (p * rM + a - q * rM) % M == (p * rM + b - q * rM) % M == 0,
        'exact finite obligation',
    )
    need((p - q) % odd == a % odd == b % odd == 0, 'exact finite obligation')
    cases = []
    for bits in product((0, 1), repeat=4):
        w = sum(([U, V][bit] for bit in bits), ())
        g = source(w)
        gs = path(g, w)
        boundaries = gs[12:37:12]
        need(all((x % M == rM for x in boundaries)), 'exact finite obligation')
        need(len({x % D for x in boundaries}) == 1, 'exact finite obligation')
        residue = boundaries[0] % D
        hs = [(x - residue) // D for x in boundaries]
        c = ((p - q) * residue + b) // D
        need(((p - q) * residue + b) % D == 0, 'exact finite obligation')
        for i in range(2):
            need(
                q * hs[i + 1] == p * hs[i] + c + (1 - bits[i + 1]),
                'exact finite obligation',
            )
        cases.append(
            dict(
                code=''.join(map(str, bits)),
                original=g,
                boundaries=boundaries,
                residue=residue,
                c=c,
                quotients=hs,
            )
        )
    return dict(p=p, q=q, a=a, b=b, D=D, M=M, odd=odd, r2=r2, r3=r3, rM=rM, cases=cases)


def large_binary_hankel():
    p = 263
    residues = {x * x % p for x in range(1, p)}
    need(len(residues) == 131 and 0 not in residues, 'exact finite obligation')
    word = [int(i % p in residues) for i in range(2 * p - 1)]
    correlations = [sum((word[j] * word[j + d] for j in range(p))) for d in range(p)]
    need(
        correlations[0] == 131 and set(correlations[1:]) == {65},
        'exact finite obligation',
    )
    det_abs = 131 * 66**131
    need(det_abs**2 == (66 + 65 * p) * 66 ** (p - 1), 'exact finite obligation')
    need(det_abs > 8**p, 'exact finite obligation')
    g = source(word)
    gs = path(g, word)
    return dict(
        p=p,
        word=''.join(map(str, word)),
        g=g,
        last=gs[-1],
        correlation_diagonal=131,
        correlation_off_diagonal=65,
        determinant=str(det_abs),
        comparison_8p=str(8**p),
        determinant_bits=det_abs.bit_length(),
        source_bits=g.bit_length(),
    )
