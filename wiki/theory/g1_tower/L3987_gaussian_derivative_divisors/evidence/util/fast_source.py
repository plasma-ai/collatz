"""The complete literal source, using FLINT for the large modular inverse."""
from proof_checks import require, checker
from flint import fmpz

def evalmod(poly, x, modulus):
    require(modulus > 0 and modulus & modulus - 1 == 0, 'modulus > 0 and modulus & modulus - 1 == 0')
    mask = modulus - 1
    value = 0
    x &= mask
    for c in reversed(list(poly)):
        require(c.q == 1, 'c.q == 1')
        value = value * x + int(c) & mask
    return value

def source(bits, name='tm'):
    modulus = fmpz(2) ** bits
    A, C, t, i = (fmpz(27), fmpz(19), 4, 0)
    while t < bits:
        d, h = (7 + 5 * i + (i.bit_count() % 2 if name == 'tm' else 0), 5 + i)
        slope = fmpz(3) ** (d + 3 * h)
        deposit = fmpz(27) ** h * (fmpz(3) ** d - fmpz(2) ** d) + fmpz(2) ** (d + 1) * 23 * (fmpz(32) ** h - fmpz(27) ** h) // 5
        C = (slope * C + fmpz(2) ** t * deposit) % modulus
        A = A * slope % modulus
        t += d + 1 + 5 * h
        i += 1
    return int(-C * pow(A, -1, modulus) % modulus)

def literal(bits):
    letters = '1110'
    i = 0
    while len(letters) < bits:
        letters += '1' * (7 + 5 * i + i.bit_count() % 2) + '0' + '11010' * (5 + i)
        i += 1
    A, C, t = (1, 0, 0)
    for bit in letters[:bits]:
        if bit == '1':
            C = 3 * C + 2 ** t
            A *= 3
        t += 1
    return -C * pow(A, -1, 2 ** bits) % 2 ** bits
