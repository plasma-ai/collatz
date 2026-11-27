"""Exact evidence for L12758--L12767 at the finite domains stated beside this file.

No finite prefix is asserted to be acquired by an ordinary Collatz source.
All retained coefficient bases are checked for completeness over Z, not just Q.
"""

import json
import sys
from fractions import Fraction
from math import gcd, prod
from pathlib import Path

from flint import fmpz_mat, fmpz_poly, nmod_mat
from tools import Checker, evidence_parser

from util.geometry import circuit_quotients, constant_fibres, degree_obstruction, relative_initial
from util.model import (
    delta, endpoint, exponents, in_kernel, index, kernel, matching_columns,
    matrix, norm, originals, price, profiles, repeated_section, require,
    restore, row, subcolumns, tail, valuation, word,
)

ASSETS = Path(__file__).resolve().parent / 'assets'
Q = Fraction(8, 9)
ZETA = Fraction(128, 243)
CSTAR = Fraction(243, 115)
BETA = (129 - CSTAR) / (129 + CSTAR)
BOUND = 72 * prod((1 + Q ** r) / (1 - Q ** r) ** 2 for r in range(1, 25))
T = fmpz_poly([0, 1])


def load(name):
    return json.loads((ASSETS / name).read_text())


def native_minors():
    for n in (2, 3, 4, 6, 10, 16, 24, 32):
        for label in ('zero', 'ones', 'left', 'right', 'struct', 'TM'):
            for boundary in (0, 1):
                bits = word(n, label)
                bits[6 * n] = boundary
                for base in (3, 5):
                    mat = matrix(n, bits, base)
                    aug = fmpz_mat([row(n, bits, i, base) for i in range(n + 1)])
                    require(int(subcolumns(aug, range(0, 2 * n + 1, 2)).det()) % base != 0,
                            'augmented even minor is a native unit')
                    odd = fmpz_mat([[mat[n - 1 - a, 2 * c + 1] for c in range(n)] for a in range(n)])
                    want = 2 * sum(bits[9 * n - 3 * a - 1] for a in range(n))
                    require(valuation(odd.det(), base) == want, 'odd-minor native multiplicity')
                    require(int(subcolumns(mat, range(2, 2 * n + 1, 2)).det()) % 2 != 0,
                            'deletion even minor is a binary unit')
                    g0 = endpoint(n, bits, base)
                    require(g0 % 2 == 1 and valuation(g0, base) <= want, 'complete endpoint ideal bound')


def affine_rows():
    cases = load('affine_sections.json')
    require(len(cases) == 9, 'nine full affine witnesses')
    for case in cases:
        n, bits, vec = case['n'], case['prefix'], case['row']
        require(bits == word(n, case['label']), 'affine prefix definition')
        require(case['multiple'] == 1 and endpoint(n, bits) == case['g0'] == vec[0],
                'complete primitive affine endpoint')
        in_kernel(n, bits, vec)
        require(tail(n, vec) < BETA * vec[0], 'weak-tail section criterion')
        first, second = originals(n, bits, vec)
        bill = 2 * (129 + CSTAR) * 3 ** (68 * n * n + 46 * n) * Q ** (n * n) * vec[0]
        require(second > 0 and 0 < abs(first - 129 * second) < bill < price(n, vec)[1],
                'full original weak-tail bill')
        if case['label'] == 'mask237124727':
            require(norm(n, vec) > 2 ** n * vec[0], 'strong endpoint box does not cover this useful row')


def coefficient_basis(case):
    """A modular lower rank plus an exact primitive kernel proves completeness."""
    n, bits, cutoff = case['n'], case['prefix'], case['cutoff']
    require(bits == word(n, case['label']), 'coefficient prefix definition')
    lower, upper = profiles(n)
    weights = [upper[k] - lower[k] for k in range(2 * n + 1)]
    caps = [cutoff + (weights[k] if case['weighted'] else 0) for k in range(2 * n + 1)]
    slots = [(j, k) for j in range(max(caps) + 1) for k in range(2 * n + 1) if j <= caps[k]]
    pos = {jk: i for i, jk in enumerate(slots)}
    exponent = exponents(n, bits)
    require(all(0 <= e <= n * (n + 1) for r in exponent for e in r), 'symbolic exponent range')
    vectors, units3, units5 = [], [], []
    for polynomials in case['basis']:
        require(len(polynomials) == 2 * n + 1, 'complete polynomial row')
        vec = [0] * len(slots)
        for k, pol in enumerate(polynomials):
            require(not pol or pol[-1] != 0, 'canonical polynomial coefficient list')
            require(len(pol) - 1 <= caps[k], 'weighted coefficient box')
            for j, value in enumerate(pol):
                vec[pos[j, k]] = value
        vectors.append(vec)
        polys = list(map(fmpz_poly, polynomials))
        for a in range(n):
            require(not sum(T ** exponent[a][k] * polys[k] for k in range(2 * n + 1)),
                    'exact polynomial kernel identity')
        constant = sum(pol[0] for k, pol in enumerate(polynomials) if pol and exponent[n][k] == 0)
        if constant % 3:
            units3.append(polynomials)
        if constant % 5:
            units5.append(polynomials)
    basis = fmpz_mat(vectors)
    rank = basis.nrows()
    require(basis.rank() == rank, 'independent retained coefficient rows')
    require(index(basis) == 1, 'all coefficient primes restored: primitive Z row lattice')
    equations = n * (max(caps) + max(map(max, exponent)) + 1)
    constraints = nmod_mat(equations, len(slots), 1000003)
    for col, (j, k) in enumerate(slots):
        for a in range(n):
            constraints[(j + exponent[a][k]) * n + a, col] = 1
    require(constraints.rank() == len(slots) - rank, 'complete rational coefficient kernel dimension')
    require(units3, 'ternary native unit in every retained coefficient space')
    return units3, units5


def original_control(n, bits, polynomials, base, weighted, paid):
    vec, _, _ = restore(n, bits, polynomials, base, weighted)
    require(delta(n, bits, vec, base) == 0, 'native-unit cancellation depth zero')
    first, second = originals(n, bits, vec, base)
    require(valuation(first, base) < valuation(second, base), 'complete original native escape')
    require(all(first - pin * second != 0 for pin in (0, 129, -127)), 'fixed positive and signed pin controls')
    bill, precision = price(n, vec, base)
    require(abs(first - 129 * second) <= bill, 'full direct original bill')
    require((bill < precision) == paid, 'expected ternary payment / native-five failure')
    return vec


def polynomial_sections():
    weighted_records = {}
    native_five_fixtures = set()
    for name in ('unweighted_sections.json', 'weighted_sections.json'):
        for case in load(name):
            n, bits = case['n'], case['prefix']
            units3, units5 = coefficient_basis(case)
            candidates = [(norm(n, restore(n, bits, pol, weighted=case['weighted'])[0]), pol) for pol in units3]
            _, best = min(candidates, key=lambda pair: pair[0])
            vec = original_control(n, bits, best, 3, case['weighted'], True)
            if units5:
                original_control(n, bits, units5[0], 5, case['weighted'], False)
                native_five_fixtures.add((name, n, case['label']))
            # This boundary bit does not occur in the imposed equations, but does occur in row zero.
            boundary = bits[:]
            boundary[6 * n] = 1
            boundary_exponent = exponents(n, boundary)
            require(boundary_exponent[:n] == exponents(n, bits)[:n], 'boundary leaves equations unchanged')
            boundary_units = [pol for pol in case['basis'] if sum(p[0] for k, p in enumerate(pol)
                              if p and boundary_exponent[n][k] == 0) % 3]
            require(boundary_units, 'the complete coefficient space also has a boundary unit')
            best_boundary = min(boundary_units, key=lambda pol: norm(n, restore(n, boundary, pol,
                                                                                 weighted=case['weighted'])[0]))
            original_control(n, boundary, best_boundary, 3, case['weighted'], True)
            if case['weighted']:
                weighted_records[n, case['label'], case['cutoff']] = (len(case['basis']), norm(n, vec))
    low, high = weighted_records[10, 'expensive', 1], weighted_records[10, 'expensive', 2]
    require(low[0] == 1 and high[0] == 12 and low[1] > 2 ** 300 * high[1],
            'minimal weighted degree does not minimize primitive original price')
    require(len(native_five_fixtures) == 10, 'native-five control for every word in each family')


def direct_annihilators():
    for case in load('integral_annihilators.json'):
        n, bits, polynomials = case['n'], case['prefix'], case['polynomials']
        require(bits == word(n, case['label']), 'annihilator prefix definition')
        exponent = exponents(n, bits)
        product = prod((T ** j - 1 for j in range(1, 2 * n + 1)), start=fmpz_poly([1]))
        polys = list(map(fmpz_poly, polynomials))
        for a in range(n + 1):
            value = sum(T ** exponent[a][k] * polys[k] for k in range(2 * n + 1))
            require(value == (product if a == n else 0), 'integral polynomial annihilator certificate')
        original_control(n, bits, polynomials, 3, False, True)


def repeated_windows():
    def check(n, bits):
        vec = repeated_section(n, bits)
        require(tail(n, vec) <= BOUND * ZETA * Q ** (6 * n) * vec[0], 'repeated-window tail bound')
        require(norm(n, vec) <= BOUND * vec[0] * Q ** (-n * n), 'repeated-window coefficient price')
    for n in range(2, 7):
        for mask in range(1 << n):
            bits = word(n, 'zero')
            for j in range(n):
                bits[8 * n + j] = (mask >> j) & 1
            check(n, bits)
    for n in (2, 3, 4, 6, 10, 12):
        for pos in range(6 * n, 9 * n):
            for background in (0, 1):
                bits = [background] * (9 * n + 2)
                bits[pos] = 1 - background
                check(n, bits)
    for n in (3, 4, 6, 10, 24, 32):
        for phase in (0, 1):
            check(n, [(j + phase) % 2 for j in range(9 * n + 2)])
    for n, label, largest in ((3, 'mask54', 2), (4, 'mask204', 2), (6, 'mask21845', 6),
                               (10, 'mask237124727', 2), (10, 'expensive', 6)):
        require(len(matching_columns(n, word(n, label))) == largest, 'exact repeated-window scope')
    for base, n, label in ((3, 6, 'mask21845'), (3, 6, 'near_right'), (3, 12, 'near_right'),
                            (5, 6, 'near_right')):
        bits = word(n, label)
        vec = repeated_section(n, bits, base)
        cstar = Fraction(1, 1 - Fraction(128, base ** 5))
        beta = (129 - cstar) / (129 + cstar)
        require(tail(n, vec, base) < beta * vec[0], 'native control weak tail')
        first, second = originals(n, bits, vec, base)
        bill = 2 * (129 + cstar) * base ** (68 * n * n + 46 * n) * Fraction(8, base * base) ** (n * n) * vec[0]
        require(0 < abs(first - 129 * second) < bill, 'complete repeated-window original')
        require((bill < price(n, vec, base)[1]) == (base == 3), 'repeated-window native payment control')
    require(Q ** 25 / (1 - Q) < Fraction(1, 2) and BOUND * ZETA * Q ** 282 < BETA,
            'exact universal repeated-window threshold 47')


def near_right_ideals():
    for n in (2, 3, 4, 6, 8, 10, 12, 16, 24):
        bits = word(n, 'near_right')
        mat = matrix(n, bits)
        full = index(mat)
        one = index(subcolumns(mat, range(1, 2 * n + 1)))
        two = index(subcolumns(mat, range(2, 2 * n + 1)))
        d0 = prod(9 ** j - 8 ** j for j in range(1, n - 1))
        d1 = 9 * prod(9 ** j - 8 ** j for j in range(1, n))
        require(one == full * d0 and two == one * d1, 'complete near-right projection ideals')
        theta1 = Fraction(1, 9 ** (n - 1)) * Q ** (8 * n) * ZETA
        require(theta1 * d1 / d0 == 9 * ZETA * Q ** (8 * n) * (1 - Q ** (n - 1)),
                'relative projection identity')
        if n == 12:
            require(theta1 * d1 / 2 > 2 ** 145, 'large absolute radius does not bound relative radius')


def exact_failures():
    for n, mask, g0, proposed in ((3, 54, 81, 153), (4, 204, 5, 33201),
                                 (6, 21845, 712385, 2150849260665)):
        require(endpoint(n, word(n, 'mask' + str(mask))) == g0 and proposed % g0 != 0,
                'retained narrow endpoint divisor failure')
    for mask, det in ((0, 712385), (2, -327879)):
        mat = matrix(3, word(3, 'mask' + str(mask)))
        require(int(subcolumns(mat, (2, 4, 6)).det()) == det, 'real even-minor sign failure')
    factor = T ** 4 - T - 1
    determinant = T - 2 * T ** 3 + T ** 6 + T ** 7 - T ** 8
    require(determinant == -T * (T - 1) ** 2 * (T + 1) * factor, 'noncyclotomic chart factor')
    product = prod((T ** j - 1 for j in range(1, 7)), start=fmpz_poly([1]))
    require(factor.gcd(product) == 1 and gcd(2143, prod(9 ** j - 8 ** j for j in range(1, 7))) == 1,
            'noncyclotomic pivot denominator survives specialization')
    for n in (7, 8, 10, 16, 24, 32):
        require(len(matching_columns(n, word(n, 'TM'))) < n, 'fixed Thue-Morse word fails repeated-window admission')
    bits = word(4, 'mask204')
    mat = matrix(4, bits)
    ranks = [nmod_mat([[int(mat[i, k]) % 5 for k in cols] for i in range(4)], 5).rank()
             for cols in (range(9), range(1, 9))]
    require(ranks == [4, 3] and endpoint(4, bits) == 5, 'vertical prime five remains in the complete deletion quotient')
    bits = word(2, 'zero')
    bits[13] = 1
    require(row(2, bits, 0) == [59049, 5832, 576, 4608, 32768], 'row-zero plateau counterexample')
    vec = [0, -64, 173384, -2128761, 3810745, 1681984, -184041, 81, 0]
    shifted = [0, 0, -2448880128, 81905214528, -893875258944, 19754902080, 7750582272, -10469888, 4096]
    bits = word(4, 'zero')
    in_kernel(4, bits, vec)
    in_kernel(4, bits, shifted)
    require(sum(a * v for a, v in zip(row(4, bits, 0), vec)) == 0 and any(originals(4, bits, vec)),
            'row-zero kernel need not annihilate complete originals')
    require(norm(4, shifted) == 46656 * norm(4, vec), 'upward shift expands the coefficient norm')


def pin_controls():
    n, bits = 4, word(4, 'right')
    basis = kernel(matrix(n, bits))
    original_rows = [originals(n, bits, [int(basis[i, k]) for k in range(2 * n + 1)])
                     for i in range(basis.nrows())]
    for pin in (129, -127):
        values = fmpz_mat([[a - pin * b for a, b in original_rows]])
        pinned = kernel(values) * basis
        # Weighted reduction makes the boundary and zero-original controls small enough to inspect.
        lower, upper = profiles(n)
        weights = [upper[k] - lower[k] for k in range(2 * n + 1)]
        scales = [9 ** (max(weights) - w) for w in weights]
        reduced = fmpz_mat([[pinned[i, k] * scales[k] for k in range(2 * n + 1)]
                            for i in range(pinned.nrows())]).lll()
        saw_nonzero, saw_zero = False, False
        for i in range(reduced.nrows()):
            require(all(int(reduced[i, k]) % scales[k] == 0 for k in range(2 * n + 1)), 'weighted unscaling')
            vec = [int(reduced[i, k]) // scales[k] for k in range(2 * n + 1)]
            in_kernel(n, bits, vec)
            first, second = originals(n, bits, vec)
            require(first == pin * second and delta(n, bits, vec) >= 12 * n + 3,
                    'pin-compatible rows lie outside the escape criterion')
            saw_nonzero |= first != 0 or second != 0
            saw_zero |= first == second == 0
        require(saw_nonzero and saw_zero, 'both genuine pin and zero-original controls retained')


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    sys.set_int_max_str_digits(0)
    checker = Checker()
    for name, check in (
        ('native and binary complete-minor bounds at both bases and both boundary bits', native_minors),
        ('nine complete affine fibres and exact weak-tail original payments', affine_rows),
        ('thirteen complete integral coefficient spaces, weighted prices and controls', polynomial_sections),
        ('two integral polynomial annihilator certificates', direct_annihilators),
        ('358 repeated-window constructions, multiplicities and original controls', repeated_windows),
        ('near-right complete ideals and relative projection formula', near_right_ideals),
        ('retained exact failures and vertical-prime control', exact_failures),
        ('source-compatible positive/signed pin and zero-original controls', pin_controls),
        ('path matching initial coefficients and full native resonance controls', relative_initial),
        ('exact prescribed constant fibres and complete native image indices', constant_fibres),
        ('Gaussian rows and exact one-bit degree obstruction', degree_obstruction),
        ('circuit quotients and tested local saturation families', circuit_quotients),
    ):
        try:
            check()
        except Exception as error:
            checker.check(name, False, f'{type(error).__name__}: {error}')
        else:
            checker.check(name, True)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
