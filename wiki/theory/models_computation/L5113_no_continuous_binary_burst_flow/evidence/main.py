"""Check finite expanding-center constructions and arithmetic corrections.

From the repository root:
uv run --no-sync python wiki/theory/models_computation/L5113_no_continuous_binary_burst_flow/evidence/main.py

Construct all 64 centers for j=1,...,4 and odd residues modulo 32. Check
their rational signs, binary residues, ternary units and actual positive
integer Q paths. Check the three displayed correction-failure formulas
on the specified parameter sets, the sparse two-burst formula for odd
r=3,...,51, and all four control cycles. Only integer and Fraction
arithmetic is used. Runtime is a few seconds or less. The infinite
density and continuity proof is in _proof.md, not inferred from this grid.
"""

from fractions import Fraction
from math import gcd

from tools import Checker, evidence_parser


def valuation(n, p):
    if n <= 0:
        raise ValueError('positive integer required')
    k = 0
    while n % p == 0:
        n //= p
        k += 1
    return k, n


def quotient(n):
    if n <= 0 or n % 2 == 0:
        raise ValueError('positive odd integer required')
    k, u = valuation(n + 1, 2)
    s, v = valuation(u, 3)
    return k + s, v


def successor(y):
    j, v = y
    _, n = valuation(3**j * v - 1, 2)
    return quotient(n)


def shortcut(n):
    return (3 * n + 1) // 2 if n % 2 else n // 2


def burst(n, a=3, c=1):
    while n % 2:
        n = (a * n + c) // 2
    while n % 2 == 0:
        n //= 2
    return n


def check_center(check, j, residue):
    precision = 5
    v = residue
    while v % 3 == 0:
        v += 2**precision
    n = 2**j * v - 1
    bits = []
    for _ in range(j + precision + 1):
        bits.append(n % 2)
        n = shortcut(n)
    k = 1
    while 3 ** (sum(bits) + k) <= 2 ** (len(bits) + k + 1):
        k += 1
    bits += [1] * k + [0]
    odd, b = 0, 0
    for length, bit in enumerate(bits):
        if bit:
            odd += 1
            b = 3 * b + 2**length
    length = len(bits)
    d = 3**odd - 2**length
    center = Fraction(-b, d)
    z = (center + 1) / 2**j
    check.check('negative expanding center', d > 0 and center < -1 and z < 0)
    check.check('center denominator and ternary unit',
                z.denominator % 2 == 1 and gcd(z.numerator * z.denominator, 3) == 1)
    check.check('prescribed odd binary ball',
                z.numerator * pow(z.denominator, -1, 32) % 32 == residue)

    modulus = 2 ** (length + precision + 2)
    actual_v = z.numerator * pow(z.denominator, -1, modulus) % modulus
    while actual_v % 3 == 0:
        actual_v += modulus
    start = 2**j * actual_v - 1
    n = start
    for bit in bits:
        check.check('actual positive integer follows parity word', n > 0 and n % 2 == bit)
        n = shortcut(n)
    end = n
    check.check('start quotient', quotient(start) == (j, actual_v))
    check.check('same final j and real expansion', quotient(end)[0] == j and end > start)
    check.check('affine endpoint identity', 2**length * end == 3**odd * start + b)
    count = sum(bit and (i == 0 or bits[i - 1] == 0) for i, bit in enumerate(bits))
    current = quotient(start)
    for _ in range(count):
        check.check('path avoids absorbing fiber', current != (1, 1))
        current = successor(current)
    check.check('complete quotient path endpoint', current == quotient(end))


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    check = Checker(quiet=True)
    count = 0
    for j in range(1, 5):
        for residue in range(1, 32, 2):
            check_center(check, j, residue)
            count += 1
    check.check('complete declared center grid', count == 64)

    for modulus in (6, 12, 24, 96, 192, 3**4 * 2**7):
        for t in (1, 2, 7, 101):
            v, u = 8 * modulus * t - 1, 9 * modulus * t - 1
            check.check('same residue expanding edge',
                        successor((2, v)) == (2, u) and u > v and v % modulus == u % modulus)
    for t in range(30):
        if t % 3 == 1:
            continue
        v, u = 64 * t + 29, 108 * t + 49
        check.check('first valuation correction failure',
                    successor((3, v)) == (3, u) and u > v
                    and valuation(v + 1, 2)[0] == valuation(u + 1, 2)[0] == 1)
    for t in range(16):
        v, u = 1057 + 6144 * t, 1505 + 8748 * t
        check.check('diagonal valuation correction failure',
                    successor((6, v)) == (6, u) and u > v
                    and valuation(601 * v + 1, 2)[0] == valuation(601 * u + 1, 2)[0] == 1)
    for r in range(3, 52, 2):
        first = (3**r - 1) // 2
        second = (3 ** (r + 1) - 1) // 2 ** (2 + valuation(r + 1, 2)[0])
        check.check('sparse one-burst formula', successor((r, 1)) == (1, (3**r + 1) // 4))
        check.check('sparse second-burst formula',
                    burst(first) == second and successor(successor((r, 1))) == quotient(second))
    for a, c, cycle in ((3, -1, (5,)), (3, -1, (17, 41)),
                        (5, 1, (13,)), (5, 1, (17, 27))):
        check.check('actual control cycle', all(burst(n, a, c) == cycle[(i + 1) % len(cycle)]
                                               for i, n in enumerate(cycle)))
    print('64 exact centers and integer paths; arithmetic correction families and four controls.')
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
