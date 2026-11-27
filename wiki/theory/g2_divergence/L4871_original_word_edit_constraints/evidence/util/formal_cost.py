"""Exact finite evidence helpers; domains and limitations are on the owning page."""
from fractions import Fraction
from fractions import Fraction as F
from pathlib import Path
import itertools
import random
import runpy


def need(condition, message):
    if not condition:
        raise ValueError(message)

def height(i):
    return 4 + i.bit_length() - 1

def run_checks():
    x, k, S = (F(4), 0, F(4))
    rows, last_gap, max_one_run, run = ([], None, 0, 0)
    first_parity_failure = None
    for i in range(1, 513):
        A = F(2 ** k, 3 ** i)
        need(A == S / (3 * x), 'Exact obligation: A == S / (3 * x)')
        H = height(i)
        need(H <= x <= 2 * H, 'Exact obligation: H <= x <= 2 * H')
        if first_parity_failure is None and (x.denominator != 1 or x.numerator % 2 != 1):
            first_parity_failure = dict(odd_index=i, value=str(x))
        next_H = height(i + 1)
        gap = 1 if 3 * x + 1 < 4 * next_H else 2
        need(not last_gap == gap == 1, 'Exact obligation: not last_gap == gap == 1')
        run += 1
        max_one_run = max(max_one_run, run)
        if gap == 2:
            run = 0
        if i in (1, 2, 4, 8, 16, 32, 64, 128, 256, 512):
            rows.append(dict(i=i, H=H, x=str(x), A=str(A), A_numerator_bits=A.numerator.bit_length(), A_denominator_bits=A.denominator.bit_length()))
        S += A
        x = (3 * x + 1) / 2 ** gap
        k += gap
        last_gap = gap
    need(max_one_run <= 2, 'Exact obligation: max_one_run <= 2')
    need(first_parity_failure == dict(odd_index=1, value='4'), "Exact obligation: first_parity_failure == dict(odd_index=1, value='4')")
    need(A > 100, 'Exact obligation: A > 100')
    return first_parity_failure
