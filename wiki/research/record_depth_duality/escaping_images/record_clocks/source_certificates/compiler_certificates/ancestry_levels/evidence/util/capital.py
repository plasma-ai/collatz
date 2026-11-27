"""Exact finite algorithms; failures remain active under Python -O."""

from fractions import Fraction as F


def account(prefix, u):
    if len(prefix) <= u:
        return F(8, 9) ** u
    tail = prefix[u:]
    if '1' in tail:
        return F(0)
    return F(8, 9) ** u * 2 ** len(tail)


def envelope(code):
    run = 0
    largest = F(9)
    for n, b in enumerate(code, 1):
        run = run + 1 if b == '0' else 0
        capital = F(9, 5) * F(8, 9) ** n * (4 + F(9, 4) ** run)
        largest = max(largest, capital)
    level = 3 + largest / 8
    integer = (level.numerator + level.denominator - 1) // level.denominator
    return (largest, integer)
