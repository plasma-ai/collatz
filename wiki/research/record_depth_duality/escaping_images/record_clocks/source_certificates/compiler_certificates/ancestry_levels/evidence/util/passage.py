"""Exact finite algorithms; failures remain active under Python -O."""

from fractions import Fraction as F
from itertools import product
from .common import affine, native
from .optimizer import predecessor

S = '0001111111110011'
V = '111111111101110001111011100011110111011100001100'


def first_passage(code, word, test_g):
    Y = 2 * test_g - 5
    n, H, B = affine(native(code))
    z = F(3**H * Y + B, 2**n)
    den0 = z.denominator.bit_length() - 1
    if not z.denominator == 2**den0:
        raise ArithmeticError('z.denominator == 2 ** den0')
    steps, odds = (0, 0)
    for bit in word[::-1]:
        if z < 1:
            break
        if not z >= 1:
            raise ArithmeticError('z >= 1')
        before = z
        z = (2 * z - 1) / 3 if bit == '1' else 2 * z
        steps += 1
        odds += int(bit)
        if not z.denominator & z.denominator - 1 == 0:
            raise ArithmeticError('z.denominator & z.denominator - 1 == 0')
        if before.denominator > 1:
            if not z.denominator * 2 == before.denominator:
                raise ArithmeticError('z.denominator * 2 == before.denominator')
        elif not (z.denominator == 1 and z >= 1):
            raise ArithmeticError('z.denominator == 1 and z >= 1')
    if not F(1, 3) <= z < 1:
        raise ArithmeticError('F(1, 3) <= z < 1')
    if not steps < den0 <= 3 * len(code):
        raise ArithmeticError('steps < den0 <= 3 * len(code)')
    if not odds <= H:
        raise ArithmeticError('odds <= H')
    suffix = word[-steps:]
    a, c = predecessor(code, suffix)
    if not a * Y + c == z:
        raise ArithmeticError('a * Y + c == z')
    return dict(
        test_g=test_g,
        source_value=str(z),
        inverse_length=steps,
        denominator_exponent=den0,
        odd_budget=odds,
        suffix_length=len(suffix),
    )


def sample_first_passage():
    checked = 0
    for t in range(1, 8):
        for bits in product('01', repeat=t):
            code = ''.join(bits)
            n, H, B = affine(native(code))
            for M in (3, 4, 8, 17):
                y = F(3**H * (2 * M - 5) + B, 2**n)
                stack = [(y, 0, 0)]
                while stack:
                    z, ell, j = stack.pop()
                    if ell >= min(n, 12) or z.denominator == 1 or z < 1:
                        continue
                    den = z.denominator
                    for bit in (0, 1):
                        if bit and j == H:
                            continue
                        w = (2 * z - 1) / 3 if bit else 2 * z
                        if w.denominator & w.denominator - 1:
                            continue
                        if not w.denominator * 2 == den:
                            raise ArithmeticError('w.denominator * 2 == den')
                        if w < 1:
                            if not (bit == 1 and F(1, 3) <= w < 1):
                                raise ArithmeticError('bit == 1 and F(1, 3) <= w < 1')
                            if not ell + 1 < n:
                                raise ArithmeticError('ell + 1 < n')
                        stack.append((w, ell + 1, j + bit))
                        checked += 1
    return checked
