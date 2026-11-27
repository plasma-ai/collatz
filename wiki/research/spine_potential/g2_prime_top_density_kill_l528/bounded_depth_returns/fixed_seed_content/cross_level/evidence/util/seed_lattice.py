"""Two adjacent return forms, full odd saturation, and exact cone minima.

Arithmetic checks only. No lattice index is used as an occurrence theorem.
"""
from math import log2
from pathlib import Path
import json

from .content import word_data, require


def floor_sum(n, m, a, b):
    qa, a = divmod(a, m)
    qb, b = divmod(b, m)
    total = qa * n * (n - 1) // 2 + qb * n
    while True:
        if a >= m:
            total += (n - 1) * n * (a // m) // 2
            a %= m
        if b >= m:
            total += n * (b // m)
            b %= m
        y = a * n + b
        if y < m:
            return total
        n, b = y // m, y % m
        m, a = a, m


def triangle_count(r, modulus, height, max_a=None):
    n = height + 1 if max_a is None else max_a + 1
    return (floor_sum(n, modulus, r - 1, height)
            - floor_sum(n, modulus, r, -1))


def cone_minimum(r, modulus):
    lo, hi = 0, modulus
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if triangle_count(r, modulus, mid) > 1:
            hi = mid
        else:
            lo = mid
    height = hi
    lo, hi = -1, height
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if triangle_count(r, modulus, height, mid) > 1:
            hi = mid
        else:
            lo = mid
    A = hi
    B = (-r * A) % modulus
    if A == B == 0:
        B = modulus
    require(A + B == height and (A*r+B) % modulus == 0, 'cone witness')
    require(triangle_count(r, modulus, height-1) == 1, 'exact cone minimality')
    return height, A, B


def adjacent_module(tape, base=3, sign=1):
    M = len(tape)
    j = max(i for i in range(M-1) if tape[i] != tape[i+1])
    a, b, e, *_ = word_data(tape[:j], base, sign)
    if tape[j] == '1':
        U = ((base-2)*a, (base-2)*e)
        aa, ee = base*a, base*e
    else:
        U = (-a, sign*b-e)
        aa, ee = a, e+sign*b
    if tape[j+1] == '1':
        V = ((base-2)*aa, (base-2)*ee)
    else:
        V = (-aa, sign*2*b-ee)
    # For base 3 the one-branch factor is 1. For base 5 its common
    # factor 3 is an odd normalization, needed before the 5-saturation.
    if tape[j] == '1':
        U = tuple(x//(base-2) for x in U)
    if tape[j+1] == '1':
        V = tuple(x//(base-2) for x in V)
    U = tuple(x << (M-j-1) for x in U)
    det = U[0]*V[1]-U[1]*V[0]
    # In general the shift between the two branch fixed points is sign.
    require(abs(det) == (1 << M) * a, 'two-return module determinant')
    aa, bb, ee, *_ = word_data(tape, base, sign)
    residue = (-ee * pow(aa, -1, bb)) % bb
    require((U[0]*residue+U[1]) % bb == 0, 'old-branch precision')
    require((V[0]*residue+V[1]) % bb == 0, 'terminal-run precision')
    return dict(M=M, last_change=j, index_bits=(abs(det)//bb).bit_length(),
                residue=residue)


def literal_tape(seed, M, base=3, sign=1):
    z = seed
    bits = []
    for _ in range(M):
        bit = '1' if z % 2 == 0 else '0'
        bits.append(bit)
        z = base*z//2 if bit == '1' else (z+sign)//2
    return ''.join(bits)
