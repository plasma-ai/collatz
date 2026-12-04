"""Compile an actual-source norm witness without storing the full source list.

This is the L9663 formula with sparse streaming evaluation. It keeps the exact
original denominator and all coefficients. No numerical predicate is used.
"""

from common import HERE, ROOT, WORD, require

import json
import os
from pathlib import Path
import sys
from chan import gmpy2, mpz
from screen_fast import compose


def add(out, index, value):
    out[index] = out.get(index, mpz(0)) + value
    if not out[index]:
        del out[index]


def window(w, start, length):
    letters = [w[(start + j) % len(w)] for j in range(length)]
    E, P, S = compose(letters)
    return (E, S)


def chosen_rotations(w, indices):
    A, P, rho = compose(w)
    D = (mpz(1) << A) - P
    n = rho
    values = {}
    for i, e in enumerate(w):
        if i in indices:
            values[i] = n
        new = 3 * n + D
        require('compile_sparse: new % (1 << e) == 0', new % (1 << e) == 0)
        n = new >> e
    require(
        'compile_sparse: n == rho and set(values) == set(indices)',
        n == rho and set(values) == set(indices),
    )
    return (D, values)


def centered_inverse(t, m, mod):
    if mod == 1:
        return mpz(0)
    a = t * gmpy2.invert(m, mod) % mod
    return a - mod if 2 * a > mod else a


def compile_word(w, row):
    K = len(w)
    anchor = int(row['label'][1:])
    k = 0
    if row['label'].startswith('q'):
        k = 1
        while w[(anchor + k - 1) % K] == 1:
            k += 1
    A0, P0, rho0 = compose(w)
    D = (mpz(1) << A0) - P0
    t = mpz(row['t'])
    scale = mpz(row['scale'])
    eps = row['shift']
    C = (mpz(1) << k) * (scale - eps * t) + (t if k else 0)
    b = row['raw_v2'] + k
    j = row['raw_v3']
    A = mpz(3) ** j
    B = mpz(1) << b
    previous = (anchor - j) % K
    E, S = window(w, previous, j)
    R = mpz(1) << E
    ell = L = 0
    while L < b:
        L += w[(anchor + ell) % K]
        ell += 1
    following = (anchor + ell) % K
    LL, T = window(w, anchor, ell)
    require('compile_sparse: LL == L', LL == L)
    G = mpz(3) ** ell
    H = mpz(1) << L
    alpha = centered_inverse(t, R * B, A)
    eta = centered_inverse(t, G * A, B)
    beta, rem = divmod(t - alpha * R * B - eta * G * A, A * B)
    require('compile_sparse: rem == 0', rem == 0)
    gamma = eta * (H // B)
    constant, rem = divmod(C + alpha * B * S - eta * A * T, A * B)
    require('compile_sparse: rem == 0', rem == 0)
    h = w.index(1)
    u = {h: mpz(-3), (h + 1) % K: mpz(2)}
    v = {}
    for ix, value in ((previous, alpha), (anchor, beta), (following, gamma)):
        add(v, ix, value)
    for ix, value in u.items():
        add(v, ix, constant * value)
    indices = set(v) | set(u) | {anchor}
    DD, nums = chosen_rotations(w, indices)
    require('compile_sparse: DD == D', DD == D)
    dot = lambda coeffs: sum((c * nums[ix] for ix, c in coeffs.items()), mpz(0))
    require('compile_sparse: dot(u) == D', dot(u) == D)
    raw = t * nums[anchor] + C * D
    require(
        'compile_sparse: raw % (A * B) == 0 and dot(v) == raw // (A * B)',
        raw % (A * B) == 0 and dot(v) == raw // (A * B),
    )
    normalized = dot(v)
    require(
        'compile_sparse: 0 < abs(normalized) < D and normalized % 2',
        0 < abs(normalized) < D and normalized % 2,
    )
    literal = dict(u)
    for ix, value in v.items():
        add(literal, ix, -(1 if normalized > 0 else -1) * value)
    literal_num = dot(literal)
    require(
        'compile_sparse: literal_num == D - abs(normalized) and 0 < literal_num < D',
        literal_num == D - abs(normalized) and 0 < literal_num < D,
    )
    require(
        'compile_sparse: sum(literal.values()) % 2 == 0 and len(literal) <= 5',
        sum(literal.values()) % 2 == 0 and len(literal) <= 5,
    )
    mass = sum(map(abs, v.values()))
    height = max(map(abs, v.values()))
    ceil = lambda a, b: (a + b - 1) // b
    mass_bound = ceil(abs(t) + 5 * abs(C), A * B) + ceil(
        A + R + G + H + 5 * (abs(S) + abs(T)), 2
    )
    height_bound = ceil(abs(t) + 3 * abs(C), A * B) + ceil(
        A + R + G + H + 3 * (abs(S) + abs(T)), 2
    )
    require(
        'compile_sparse: mass <= mass_bound and height <= height_bound',
        mass <= mass_bound and height <= height_bound,
    )
    result = dict(
        K=K,
        A=A0,
        source_channel=row['label'],
        depth=row['depth'],
        forward_length=ell,
        forward_weight=L,
        backward_length=j,
        backward_weight=E,
        mass=str(sum(map(abs, literal.values()))),
        height=str(max(map(abs, literal.values()))),
        support=len(literal),
        mass_bits=sum(map(abs, literal.values())).bit_length(),
        height_bits=max(map(abs, literal.values())).bit_length(),
        original_D=str(D),
        literal_numerator=str(literal_num),
        literal_ratio=float(literal_num / D),
        coefficients={str(ix): str(c) for ix, c in sorted(literal.items())},
        mass_bound=str(mass_bound + 5),
        height_bound=str(height_bound + 3),
    )
    return result
