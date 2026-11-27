"""Exact first test for the positive-linear cone refinement."""
import json
from fractions import Fraction
from util.common import C, verify

def gauss(N, U):
    first, second = ([-N, 1], [1 << U, 0])
    norm = lambda row: sum((x * x for x in row))
    while True:
        if norm(second) < norm(first):
            first, second = (second, first)
        n = norm(first)
        dot = sum((a * b for a, b in zip(first, second)))
        quotient = (2 * dot + n) // (2 * n)
        if not quotient:
            break
        second = [b - quotient * a for a, b in zip(first, second)]
    verify(norm(first) <= norm(second), 'norm(first) <= norm(second)')
    verify(2 * abs(sum((a * b for a, b in zip(first, second)))) <= norm(first), '2 * abs(sum((a * b for a, b in zip(first, second)))) <= norm(first)')
    return (first, second)

def nearest(q):
    return (2 * q.numerator + q.denominator) // (2 * q.denominator)

def run():
    for U in (32, 71, 128, 256):
        for label, rho in [('zero', Fraction(0)), ('one', Fraction(1)), ('positive rational', Fraction(1, 3)), ('negative rational', Fraction(-1, 3)), ('three phase', C.seed(U))]:
            if isinstance(rho, Fraction):
                N = rho.numerator * pow(rho.denominator, -1, 1 << U) % (1 << U)
            else:
                N = rho
            first, second = gauss(N, U)
            determinant = first[0] * second[1] - first[1] * second[0]
            verify(abs(determinant) == 1 << U, 'abs(determinant) == 1 << U')
            size = sum(map(abs, first)) + sum(map(abs, second))
            target = size + 1
            a = Fraction(target * (second[1] - second[0]), determinant)
            b = Fraction(target * (first[0] - first[1]), determinant)
            a, b = (nearest(a), nearest(b))
            row = [a * first[j] + b * second[j] for j in range(2)]
            verify(all((2 * abs(row[j] - target) <= size for j in range(2))), 'all((2 * abs(row[j] - target) <= size for j in range(2)))')
            candidates = [row]
            for candidate in (first, second, [-x for x in first], [-x for x in second]):
                if min(candidate) > 0:
                    candidates.append(candidate)
            row = min(candidates, key=lambda r: sum(r))
            verify(min(row) > 0, 'min(row) > 0')
            verify((row[0] + row[1] * N) % (1 << U) == 0, '(row[0] + row[1] * N) % (1 << U) == 0')
            norm = sum(row)
            lambda_squared = sum((c * c for c in first))
            verify(norm * norm * lambda_squared <= 256 * (1 << 2 * U), 'norm * norm * lambda_squared <= 256 * (1 << 2 * U)')
            if isinstance(rho, Fraction) and rho >= 0:
                verify(norm * max(rho.numerator, rho.denominator) >= 1 << U, 'norm * max(rho.numerator, rho.denominator) >= 1 << U')
            print(json.dumps(dict(U=U, label=label, norm_bits=norm.bit_length(), margin=U - norm.bit_length(), shortest_squared_bits=lambda_squared.bit_length())), flush=True)
    print('positive cone tests passed')
