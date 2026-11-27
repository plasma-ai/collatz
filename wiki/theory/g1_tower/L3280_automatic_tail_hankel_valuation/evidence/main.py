"""Finite exact checks for the automatic reset-tail Hankel valuation.

Run from the repository root with uv run --no-sync python <this path>.
Uses python-flint and the repository Checker; no external input files.
Full coverage: binary orders through 64; A=3,5 both signs through 64;
A=7,9,17 at positive sign through 16. Quick mode limits orders to 8.
The all-order statement and formal H1 have separate mathematical proofs.
"""

import sys

from flint import fmpz_mat

from tools import Checker, evidence_parser


def tm(j):
    return j.bit_count() % 2


def depth(j):
    return 1+j+tm(j)


def v2(value):
    value = abs(int(value))
    if not value:
        raise ArithmeticError('finite valuation requested at zero')
    return (value & -value).bit_length()-1


def hankel(values, n):
    return fmpz_mat([[values[i+j] for j in range(n)] for i in range(n)])


def binary_check(n, checker):
    signed = [(-1)**tm(j) for j in range(2*n-1)]
    transition = [(tm(j)+tm(j+1)) % 2 for j in range(2*n-1)]
    checker.check(f'binary transition determinant n={n}',
                  int(hankel(transition, n).det()) % 2 == 1)
    checker.check(f'signed determinant n={n}',
                  v2(hankel(signed, n).det()) == n-1)


def prefix_banks(n, a, multiplier, sign, precision):
    last = a+2*n-2
    S, T, E = [0], [0], [0]
    j = 0
    while j <= last or T[j] < T[last]+precision:
        S.append(S[-1]+depth(j))
        T.append(T[-1]+1+depth(j+1))
        E.append(multiplier**depth(j)*E[-1]+sign*(1 << T[-2]))
        j += 1
    total_precision = T[last]+precision
    modulus = 1 << total_precision
    rho = -E[-1]*pow(pow(multiplier, S[-1], modulus), -1, modulus) % modulus
    values = []
    for j in range(a, last+1):
        numerator = (pow(multiplier, S[j], modulus)*rho+E[j]) % modulus
        if numerator % (1 << T[j]):
            raise ArithmeticError('prefix bank is not integral at 2')
        values.append((numerator >> T[j]) % (1 << precision))
    return values


def tail_bank(j, multiplier, sign, precision):
    modulus = 1 << precision
    clock, exponent, r, value = 0, depth(j), j, 0
    while clock < precision:
        value -= sign*(1 << clock)*pow(pow(multiplier, exponent, modulus), -1, modulus)
        r += 1
        clock += 1+depth(r)
        exponent += depth(r)
    return value % modulus


def bank_check(n, multiplier, sign, checker):
    s = v2(multiplier-1)
    required = max(2*n, s*(n-1))
    a = 1 << (required-1).bit_length()
    precision = s*(n-1)+32
    values = prefix_banks(n, a, multiplier, sign, precision)
    tails = [tail_bank(j, multiplier, sign, precision)
             for j in range(a, a+2*n-1)]
    label = f'n={n}, A={multiplier}, eta={sign}, a={a}'
    checker.check(f'same-bank prefix and tail agree {label}', values == tails)
    determinant = int(hankel(values, n).det())
    checker.check(f'raw valuation {label}',
                  determinant != 0 and v2(determinant) == s*(n-1))


def main():
    args = evidence_parser('Check automatic reset-tail Hankel valuations.').parse_args()
    checker = Checker()
    orders = [1, 2, 4, 8] if args.quick else [1, 2, 4, 8, 16, 32, 64]
    for n in orders:
        binary_check(n, checker)
        for multiplier in (3, 5):
            for sign in (1, -1):
                bank_check(n, multiplier, sign, checker)
        if n <= 16:
            for multiplier in (7, 9, 17):
                bank_check(n, multiplier, 1, checker)
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
