"""Exact finite algorithms; failures remain active under Python -O."""

from fractions import Fraction as F
from .common import affine, native


def optimum(code, cap=400000):
    S = native(code)
    n, H, B = affine(S)
    M = 3**H
    c = B * pow(2, -n, M) % M
    baseline = F(3**H + B, 2**n)
    best, best_word = (baseline, S)
    count = 0
    capped = False

    def visit(j, ell, offset, residue, inverse_word):
        nonlocal best, best_word, count, capped
        count += 1
        if count > cap:
            capped = True
            return
        value = F(3**j + offset, 2**ell)
        if value > best:
            best, best_word = (value, inverse_word[::-1])
        if j == H or residue % 3 == 0:
            return
        e = 0 if residue % 3 == 2 else 1
        modulus = 3 ** (H - j)
        while True:
            jj, ll = (j + 1, ell + e + 1)
            BB = 2 ** (e + 1) * offset + 3**j
            value2 = F(3**jj + BB, 2**ll)
            upper = value2 + F(3**jj, 2**ll) * 2 * F(3, 2) ** (H - jj)
            if upper <= best:
                break
            cc = (2 * pow(2, e, modulus) * residue - 1) % modulus
            if not cc % 3 == 0:
                raise ArithmeticError('cc % 3 == 0')
            visit(jj, ll, BB, cc // 3, inverse_word + '0' * e + '1')
            if capped:
                return
            e += 2

    visit(0, 0, 0, c, '')
    ell, j, BV = affine(best_word)
    if not best == F(3**j + BV, 2**ell):
        raise ArithmeticError('best == F(3 ** j + BV, 2 ** ell)')
    source_floor = F(2**n * best - B, 3**H)
    return dict(
        code=code,
        native_floor=str(source_floor),
        g_floor=str((source_floor + 5) / 2),
        native_word=best_word,
        nodes=count,
        capped=capped,
    )


def predecessor(code, V):
    n, H, B = affine(native(code))
    ell, j, BV = affine(V)
    return (F(3**H * 2**ell, 3**j * 2**n), F(2**ell * B - 2**n * BV, 3**j * 2**n))


def strip(code, V):
    removed = 0
    while code and V.endswith(native(code[-1])):
        code = code[:-1]
        V = V[:-3]
        removed += 1
    return (code, V, removed)


def replay(code, V):
    P = 0
    for i, e in enumerate(code):
        P = 9 * P + int(e) * 8**i
    modulus = 8 ** len(code)
    r = -P * pow(9 ** len(code), -1, modulus) % modulus
    r = r or modulus
    while 2 * r - 5 < 1:
        r += modulus
    a, c = predecessor(code, V)
    for lift in (0, 1):
        g = r + lift * modulus
        Y = 2 * g - 5
        z = a * Y + c
        if not (z.denominator == 1 and z >= 1):
            raise ArithmeticError('z.denominator == 1 and z >= 1')
        for bit in V:
            if not z % 2 == int(bit):
                raise ArithmeticError('z % 2 == int(bit)')
            z = (3 * z + 1) / 2 if bit == '1' else z / 2
        if not z == F(2 * (9 ** len(code) * g + P), modulus) - 5:
            raise ArithmeticError('z == F(2 * (9 ** len(code) * g + P), modulus) - 5')
    return dict(native_predecessor=[str(a), str(c)], g_residue=r, modulus=modulus)
