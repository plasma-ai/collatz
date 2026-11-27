"""Finite-pool interface restrictions and explicitly local pole controls.

These controls do not construct an ordinary closed source.
"""

import json
from fractions import Fraction as F
from math import gcd
from pathlib import Path


def core(x):
    a, b = x.numerator, x.denominator
    for p in (2, 3):
        while a % p == 0:
            a //= p
        while b % p == 0:
            b //= p
    return F(a, b)


def crt_add(value, modulus, residue, prime):
    return value + modulus * (
        (residue - value) * pow(modulus, -1, prime) % prime
    ), modulus * prime


def affine_power(a, b, n, mod):
    A, B = 1, 0
    while n:
        if n % 2:
            A, B = a * A % mod, (a * B + b) % mod
        a, b = a * a % mod, (a * b + b) % mod
        n //= 2
    return A, B


def closed_residue(J, m, l, p, coordinate):
    mod = p**3

    def coefficients(label):
        n, b = 21 + label, 36 + label
        inv = pow(pow(2, b, mod), -1, mod)
        a = pow(3, n, mod) * inv % mod
        c = (
            (
                (16 * pow(3, label, mod) - 81 * pow(2, label, mod))
                if coordinate == 'Z'
                else pow(2, label, mod) * 1004872583
            )
            * inv
            % mod
        )
        return a, c

    A0, B0 = affine_power(*coefficients(4), J - m, mod)
    A1, B1 = affine_power(*coefficients(l), m, mod)
    A, B = A1 * A0 % mod, (A1 * B0 + B1) % mod
    d = (1 - A) % mod

    def val(x):
        if not x:
            return 3
        v = 0
        while x % p == 0:
            v += 1
            x //= p
        return v

    vd, vb = val(d), val(B)
    value = None
    if vd == vb and vd < 3:
        value = (B // p**vb) * pow(d // p**vd, -1, p) % p
    return dict(
        prime=p,
        coordinate=coordinate,
        denominator_valuation=vd,
        forcing_valuation=vb,
        closed_unit_residue=value,
    )


def decode(r, n, b):
    word = []
    for k in range(n, 1, -1):
        d = (r - 3 ** (k - 1)) % 2**b
        if not d:
            return None
        e = (d & -d).bit_length() - 1
        if e < 1 or e > b - (k - 1):
            return None
        word.append(e)
        r, b = d >> e, b - e
    if b < 1 or r != 1:
        return None
    return word + [b]


def rational_edge(H, y, label, rho):
    n, b = 21 + label, 36 + label
    f = 16 * 3**label - 81 * 2**label
    paid = H * f
    if paid.denominator != 1:
        return None
    r = (paid.numerator - 3**n * y) * pow(251, -1, 2**b) % 2**b
    w = decode(r, n, b)
    if w is None:
        return None
    yp = F(251 * rho(w) - paid + 3**n * y, 2**b)
    if yp.denominator != 1 or yp.numerator % 2 != 1:
        return None
    return int(yp), w


def check_controls(data, need, rho):
    rows = data['binary_witnesses']
    need(
        len({core(F(row['H'])) for row in rows}) == 30,
        'thirty different rational 2,3 cores',
    )
    for row in rows:
        supported = []
        for label in list(range(35)) + [64, 128, 256]:
            edges = [rational_edge(F(row['H']), y, label, rho) for y in (27781, 29287)]
            if all(edges):
                supported.append(label)
        need(
            supported == [4, 4 + row['r']],
            'finite pool supports only its own binary language',
        )
    row = json.loads((Path(__file__).parent.parent / 'assets/pole.json').read_text())
    r, p, H = row['r'], row['p'], F(row['H'])
    for prime, order in ((29, 28), (71, 7)):
        c = pow(2, 40, prime) * pow(pow(3, 25, prime), -1, prime) % prime
        need(
            pow(c, order, prime) == 1
            and all(pow(c, k, prime) != 1 for k in range(1, order)),
            'common-prime control orders',
        )
    small_J = 21
    small_D = 2 ** (40 * small_J + r) - 3 ** (25 * small_J + r)
    need(
        small_D > 0 and gcd(small_D, 3**r - 2**r) == 71,
        'positive odd conductor can retain exactly prime 71',
    )
    z, zp, N, Np = (F(row[k]) for k in ('Z', 'Znext', 'N', 'Nnext'))
    l = 4 + r
    need(
        all(x > 0 and x.denominator == 1 for x in (z, zp, N, Np)),
        'ordinary finite source window',
    )
    need(
        2 ** (36 + l) * zp == 3 ** (21 + l) * z + 16 * 3**l - 81 * 2**l,
        'window inverse transport',
    )
    need(
        N == (3**21 * z + 16) / 251 and Np == (3**21 * zp + 16) / 251,
        'window N reconstruction',
    )
    need(
        int(z) % 251 == int(zp) % 251 == 184 and int(z) % 81 == int(zp) % 81 == 0,
        'window source residues',
    )
    need(int(z) % 29 == int(zp) % 29 == 0, 'window pays good prime 29')
    need((int(N) & -int(N)).bit_length() - 1 == l, 'window exact label')
    target = (H * z + 27781) / 251
    need(
        target == F(row['target']) and target.denominator == p,
        'target retains common prime on ordinary window',
    )
    J, m = row['resonant_aggregate']['J'], row['resonant_aggregate']['m']
    need(
        J == 47518826196569 and J % 2 == 1 and J % 7 == 0 and r * m == 1398020 * 7,
        'resonant large rational control',
    )
    need(2 * r * m < J and 2**81 > 3**51, 'rational control positive conductor')
    need(
        closed_residue(J, m, l, p, 'Z') == row['whole_word_p_local'],
        'closed rational source is unit at missing prime',
    )
    need(
        row['whole_word_p_local']['closed_unit_residue'] == 50
        and H.denominator % p == 0
        and H.numerator % p != 0,
        'target pole persists after rational closure',
    )
    for expected in row['other_prime_calibrations']:
        need(
            closed_residue(J, m, l, expected['prime'], 'N') == expected,
            'selected prime-local N admissions',
        )
