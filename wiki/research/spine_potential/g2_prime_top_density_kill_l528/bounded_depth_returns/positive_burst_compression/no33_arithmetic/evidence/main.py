"""Replay finite accelerated-source, Gaussian, local Padé and obstruction checks.

Exact integers/Fractions, with SymPy only for polynomial common content.
Run from the repository root with uv run --no-sync python <this path>.
Default: all retained inputs, including the large Thue--Morse crossover;
--quick: M=128 only for pattern exhaustion, crossover M<=160, symbolic n<=4.
Expected full runtime: a few minutes, one thread. No orbit exclusion or
asymptotic theorem is inferred from the finite tests; see the owning page.
"""

from __future__ import annotations

import json
from fractions import Fraction
from itertools import product
from math import gcd, isqrt
from pathlib import Path
import sys

from tools import Checker, evidence_parser

BASE = Path(__file__).resolve().parent
sys.path.insert(0, str(BASE / 'util'))

import arithmetic
import core
import gaussian
import kernel
import local
import monge
import symbolic
import windows
from checks import require


def source_checks(cases):
    rows = cases['finite_sources']
    require(len(rows) == 47, '47 retained finite source witnesses')
    for length, source, prefix in rows:
        require(length == len(prefix), 'source witness length')
        require(set(prefix) <= {'2', '3'} and '33' not in prefix, 'no-33 word')
        word, _ = arithmetic.itinerary(source)
        require(word[:length] == list(map(int, prefix)), 'ordinary witness itinerary')
        require(arithmetic.least_source(list(map(int, prefix))) == source,
                'least residue of this one cylinder, without global minimality claim')
    b = arithmetic.b_checks(rows)
    require(b['transitions'] == {1: 289, -1: 86}, 'accelerated transition coverage')
    require(b['converse_inputs'] == {1: 1463, -1: 1464}, 'converse input coverage')
    arithmetic.recurrences(rows)
    word, us = arithmetic.itinerary(2047)
    require(word[:3] == [2, 2, 2] and (us[1] - us[0]) // 128 == 2,
            'collision debt not divisible by three')
    word, us = arithmetic.itinerary(875343788259)
    debts = [(us[j] - us[0]) // 32 for j in (7, 15)]
    require(debts == [66226487296, 332808453157] and gcd(*debts) == 1,
            'collision debts with no common content')
    filters = arithmetic.finite_filters()
    require(filters['odd_modulus_32_cycles'] == {5: 5, 23: 23, 115: 115, 91: 12, 10465: 1380},
            'finite odd-modulus periods')


def control_checks():
    expected = [(5, 3, -1, [(2, 1)]), (1, 5, 1, [(2, 3)]),
                (13, 5, 1, [(3, 4)]), (17, 5, 1, [(2, 2), (1, 2)])]
    for source, multiplier, sign, bursts in expected:
        require(arithmetic.cycle(source, multiplier, sign) == bursts,
                'complete native control cycle')


def gaussian_checks(cases):
    require(len(cases['gaussian']) == 20, 'unequal-degree coverage')
    for want in cases['gaussian']:
        got = gaussian.one(want['multiplier'], want['a'], want['b'], want['m'], want['n'])
        require(got == want, 'full primitive Gaussian row')
    require(5**13 < 2**31, 'positive unequal-degree quinary margin')
    q = Fraction(8, 9)
    require(core.convolution([1, -q], [1, 1, q*q], 2) == q*q-q != 0,
            'unchanged Gaussian form fails under a binary perturbation')
    result = core.periodic_split()
    require(result['published_window_certified_through'] == 9 and
            result['published_window_fails_at'] == 10, 'periodic split arithmetic')


def window_checks(cases):
    want = cases['windows']
    require(windows.uniform_constant() == want['uniform_bound'], 'uniform height constant')
    require(windows.endpoint_regression() == want['endpoint_regression'],
            'even terminal is insufficient: exact retained counterexample')
    require(windows.window_rows() == want['original_source_windows'],
            'same-original prices and complete terminal depth-three guards')


def splitting_checks(cases):
    require(windows.automatic_split() == cases['windows']['automatic_split'],
            'binary splitting and fully paid truncation rows')
    require(len(kernel.weighted_kernel()) == 5, 'five weighted-kernel determinant widths')
    value = monge.check_monge()
    require(value['mixed_difference_checks'] == 1024, 'mixed-difference coverage')
    require(value['determinant'] == '-18253611008/2541865828329', 'negative full minor')


def solver_checks():
    for matrix, rhs in [([[0, 1], [2, 3]], [1, 4]),
                        ([[1, 2], [2, 4]], [1, 2]), ([[Fraction(1, 3)]], [2])]:
        require(local.solve(matrix, rhs) == core.solve_reference(matrix, rhs),
                'fraction-free/reference pivot and singular agreement')
    q = Fraction(8, 9)
    for pattern in product((0, 1), repeat=4):
        c = [0]
        for bit in pattern:
            c.append(c[-1] + bit)
        matrix = [[q**(-k*i+k*(k+1)//2+c[2+i-k]-c[2+i])
                   for k in (1, 2)] for i in (1, 2)]
        require(local.solve(matrix, [-1, -1]) == core.solve_reference(matrix, [-1, -1]),
                'all normalized degree-two systems agree with rational elimination')


def bounded_checks(cases, quick):
    require(len(cases['orders']) == 6, 'small-order input domain')
    for want in cases['orders']:
        m, n = want['m'], want['n']
        if quick and m != 128:
            continue
        values, singular = [], 0
        for pattern in product((0, 1), repeat=2*n):
            bits = [0] * (m+n+20)
            bits[m-n:m+n] = pattern
            value = local.row(bits, m, n)
            if value.get('singular'):
                singular += 1
            else:
                values.append((pattern, value))
        best = max(values, key=lambda item: item[1]['gain_lower'])
        got = {'m': m, 'n': n, 'patterns': 2**(2*n), 'singular': singular,
               'best_pattern': list(best[0]), 'largest_gain_lower': best[1]['gain_lower'],
               'best_row': best[1]}
        require(got == want, 'exhaustive local patterns including singular systems')


def crossover_checks(cases, quick):
    require([(r['m'], r['n']) for r in cases['crossover']] ==
            [(40, 8), (80, 12), (160, 16), (320, 24), (640, 32), (1280, 48), (1800, 48)],
            'retained crossover domain')
    for want in cases['crossover']:
        m, n = want['m'], want['n']
        if quick and m > 160:
            continue
        bits = [j.bit_count() % 2 for j in range(m+n+20)]
        require(local.row(bits, m, n) == want, 'full primitive Thue--Morse crossover row')


def symbolic_checks(cases, quick):
    choices = {'ramp': [0]*100, 'alternating': [j % 2 for j in range(100)],
               'thue_morse': [j.bit_count() % 2 for j in range(100)],
               'random_prefix': cases['random_bits']}
    require(len(cases['symbolic']) == 24 and len(cases['random_bits']) == 100,
            'symbolic input coverage')
    for want in cases['symbolic']:
        if quick and want['n'] > 4:
            continue
        got = {'scheme': want['scheme'], 'm': 20,
               **symbolic.example(choices[want['scheme']], 20, want['n'])}
        require(got == want, 'full polynomial gcd rather than only q=1 content')


def complexity_checks():
    word = []
    for i in range(7500):
        for d in (2, 3):
            bit = isqrt(d*(i+1)**2) - isqrt(d*i*i) - 1
            require(bit in (0, 1), 'mechanical binary increment')
            word.extend((2+bit, 2))
    require(all(a != 3 or b != 3 for a, b in zip(word, word[1:])), 'no consecutive threes')
    counts = [len({tuple(word[i:i+ell]) for i in range(len(word)-ell+1)})
              for ell in (16, 32, 64, 128, 256)]
    require(counts == [100, 324, 1156, 4356, 15262], 'finite zero-entropy example counts')


def main():
    args = evidence_parser(__doc__).parse_args()
    checker = Checker()
    cases = json.loads((BASE / 'assets' / 'cases.json').read_text())
    if args.quick:
        print('Reduced coverage: local M=128; crossover M<=160; symbolic n<=4.', flush=True)
    groups = [
        ('ordinary source algebra, converse and debts', lambda: source_checks(cases)),
        ('complete native cycle controls', control_checks),
        ('Gaussian forms and periodic splitting arithmetic', lambda: gaussian_checks(cases)),
        ('uniform same-original windows and terminal regression', lambda: window_checks(cases)),
        ('weighted splitting, kernel determinants and negative minor', lambda: splitting_checks(cases)),
        ('fraction-free solver reference checks', solver_checks),
        ('exhaustive bounded local orders', lambda: bounded_checks(cases, args.quick)),
        ('full primitive crossover rows', lambda: crossover_checks(cases, args.quick)),
        ('polynomial common-content checks', lambda: symbolic_checks(cases, args.quick)),
        ('formal quadratic-complexity example', complexity_checks),
    ]
    for name, run in groups:
        try:
            run()
        except Exception as exc:
            checker.check(name, False, f'{type(exc).__name__}: {exc}')
            return checker.finish()
        checker.check(name, True)
        sys.stdout.flush()
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
