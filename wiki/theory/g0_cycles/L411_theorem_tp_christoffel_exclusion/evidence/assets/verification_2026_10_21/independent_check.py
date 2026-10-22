#!/usr/bin/env python3
"""Independent finite attacks on the L411 subject frozen 2026-10-21.

Subject: wiki/theory/g0_cycles/L411_theorem_tp_christoffel_exclusion/_index.md
and the supplied positive_block_cones proof extraction.

Python standard library only. Run with python -I -S -O independent_check.py.
No files are read or written. Default is the complete finite domain specified
below, not a proof of the unbounded theorem. Failure exits nonzero, including
under optimization. --negative-control selects a deliberate failing input.

Primitive: exact Gaussian elimination of simultaneous cyclic branch equations,
including their determinant; no chronological affine matrix product or
positional numerator sum. Short lower words are selected from all binary words
by integer prefix inequalities. Grid coverage uses a Diophantine solve for the
second numerator rather than a Cartesian search over two slope lists.
"""

from __future__ import annotations

import argparse
from fractions import Fraction
from functools import cache
from itertools import product
import json
from math import gcd
import sys


def require(condition: bool, message: str) -> None:
    if not condition:
        raise ValueError(message)


@cache
def cycle(word: str, offset: int = 1) -> tuple[int, int, tuple[Fraction, ...]]:
    """Return D, rho, and the cyclic solution from a simultaneous system."""
    require(bool(word) and set(word) <= {'0', '1'}, 'nonempty binary word')
    require(offset in (-1, 1), 'offset must be -1 or 1')
    size = len(word)
    matrix = [[Fraction(0) for _ in range(size + 1)] for _ in range(size)]
    for i, bit in enumerate(word):
        matrix[i][i] -= 3 if bit == '1' else 1
        matrix[i][(i + 1) % size] += 2
        matrix[i][size] = Fraction(offset * int(bit))
    determinant = Fraction(1)
    for col in range(size):
        pivot_row = next((i for i in range(col, size) if matrix[i][col]), None)
        require(pivot_row is not None, 'singular cyclic system')
        if pivot_row != col:
            matrix[col], matrix[pivot_row] = matrix[pivot_row], matrix[col]
            determinant = -determinant
        pivot = matrix[col][col]
        determinant *= pivot
        for row in range(col + 1, size):
            if matrix[row][col] == 0:
                continue
            factor = matrix[row][col] / pivot
            for j in range(col + 1, size + 1):
                matrix[row][j] -= factor * matrix[col][j]
            matrix[row][col] = Fraction(0)
    values = [Fraction(0)] * size
    for i in range(size - 1, -1, -1):
        values[i] = (matrix[i][size] - sum(matrix[i][j] * values[j]
                    for j in range(i + 1, size))) / matrix[i][i]
    conductor = (-1) ** (size - 1) * determinant
    numerator = conductor * values[0]
    require(conductor.denominator == numerator.denominator == 1,
            'nonintegral determinant/numerator')
    return int(conductor), int(numerator), tuple(values)


def columns(word: str, offset: int = 1) -> tuple[int, int]:
    return cycle(word, offset)[:2] if word else (0, 0)


def equations(word: str, offset: int, values: tuple[Fraction, ...]) -> None:
    for i, bit in enumerate(word):
        lhs = 2 * values[(i + 1) % len(word)]
        rhs = (3 if bit == '1' else 1) * values[i] + offset * int(bit)
        require(lhs == rhs, f'cyclic branch equation failed: {word}, i={i}')


def lower(word: str) -> bool:
    size, ones, prefix = len(word), word.count('1'), 0
    if gcd(size, ones) != 1:
        return False
    for t, bit in enumerate(word, 1):
        prefix += int(bit)
        if not size * prefix <= t * ones < size * (prefix + 1):
            return False
    return True


def split_check(word: str, split: int, offset: int, wrong_plus: bool = False) -> int:
    d, r = columns(word, offset)
    da, ra = columns(word[:split], offset)
    db, rb = columns(word[split:], offset)
    form = ra * db + rb * da if wrong_plus else ra * db - rb * da
    require(form % gcd(d, r) == 0,
            f'ENGINE divisibility failed: word={word}, split={split}, X={form}')
    return form


def commutator(u: str, v: str, wrong_sign: bool = False) -> None:
    a, b, k, ell = len(u), len(v), u.count('1'), v.count('1')
    det = a * ell - k * b
    require(abs(det) == 1 and lower(u) and lower(v), 'adjacent lower words required')
    du, ru = columns(u)
    dv, rv = columns(v)
    expected = 3 ** k * 2 ** (b - 1) if det == 1 else -3 ** ell * 2 ** (a - 1)
    if wrong_sign:
        expected = -expected
    require(du * rv - ru * dv == expected, f'commutator sign/value failed: {u}, {v}')
    first, second = (u, v) if det == 1 else (v, u)
    require(lower(first + second), 'mediant lower word failed')
    changes = [i for i, (x, y) in enumerate(zip(first + second, second + first)) if x != y]
    require(changes == [len(second) - 1, len(second)], 'adjacent exchange failed')


def half_bound(word: str, offset: int) -> None:
    d, r = columns(word, offset)
    require(2 * gcd(d, r) <= abs(d), f'half bound failed: word={word}, c={offset}, D={d}, rho={r}')


def residue_word(p: int, q: int) -> str:
    size, residue, bits = p + q, 0, []
    for _ in range(size):
        residue += p
        bit = int(residue >= size)
        residue -= size * bit
        bits.append(str(bit))
    require(residue == 0, 'residue construction did not close')
    return ''.join(bits)


def census(pmax: int, qmax: int, emax: int, q2_min: int = 1) -> dict[str, int]:
    pairs, fence, word_set = 0, 0, set()
    for q in range(1, qmax + 1):
        for p in range(1, pmax + 1):
            if gcd(p, q) != 1:
                continue
            du = 2 ** (p + q) - 3 ** p
            for q2 in range(q2_min, qmax + 1):
                for determinant in (-1, 1):
                    numerator = p * q2 - determinant
                    if numerator % q:
                        continue
                    p2 = numerator // q
                    if not 1 <= p2 <= pmax or gcd(p2, q2) != 1:
                        continue
                    dv = 2 ** (p2 + q2) - 3 ** p2
                    if du * dv <= 0:
                        continue
                    if abs(du * dv) < 2:
                        fence += 1
                        continue
                    pairs += 1
                    if pmax == 13 and qmax == 8 and emax == 3:
                        u, v = residue_word(p, q), residue_word(p2, q2)
                        for m, n in product(range(1, emax + 1), repeat=2):
                            word_set.add(u * m + v * n)
    result = {'ordered_pairs': pairs, 'signed_cases': 2 * pairs * emax ** 2,
              'same_sign_pairs_removed_by_product_fence': fence}
    if word_set:
        classes = {min(w[j:] + w[:j] for j in range(len(w))) for w in word_set}
        result.update(distinct_words=len(word_set), distinct_rotation_classes=len(classes))
    return result


def negative_control(name: str) -> None:
    if name == 'equations':
        values = list(cycle('01')[2])
        values[0] += 1
        equations('01', 1, tuple(values))
    elif name == 'engine':
        split_check('0000101', 5, 1, wrong_plus=True)
    elif name == 'commutator':
        commutator('0', '001', wrong_sign=True)
    elif name == 'bound':
        # 01 and 1 are adjacent, but have opposite signs and product magnitude 1.
        # This tests a false raw inequality, not the theorem's implication.
        half_bound('011', 1)
    elif name == 'census':
        result = census(13, 8, 3, q2_min=2)
        require(result['signed_cases'] == 4176, f'omitted q2=1 changed census: {result}')
    else:
        raise ValueError('unknown negative control')
    raise RuntimeError('negative control unexpectedly passed')


def run() -> dict[str, object]:
    words = [''.join(bits) for size in range(1, 9) for bits in product('01', repeat=size)]
    statistics = {'binary_words': len(words), 'signed_systems': 0, 'split_checks': 0,
                  'rotation_checks': 0, 'integral_systems': 0, 'adjacent_ordered_pairs': 0,
                  'tp_signed_cases': 0, 'tp_endpoint_signed_cases': 0,
                  'tp_negative_conductor_signed_cases': 0}
    for word in words:
        for offset in (-1, 1):
            d, r, values = cycle(word, offset)
            equations(word, offset, values)
            require(d == 2 ** len(word) - 3 ** word.count('1'), 'conductor determinant mismatch')
            denominator = abs(d) // gcd(d, r)
            require(all(x.denominator == denominator for x in values), 'rotation denominator mismatch')
            if denominator == 1:
                require(all(int(x) % 2 == int(bit) for x, bit in zip(values, word)),
                        'integral fixed point has wrong branch parity')
                statistics['integral_systems'] += 1
            for j, value in enumerate(values):
                rd, rr, rotated = cycle(word[j:] + word[:j], offset)
                require(rd == d and rotated[0] == value and gcd(rd, rr) == gcd(d, r),
                        'cyclic rotation mismatch')
                statistics['rotation_checks'] += 1
            for split in range(len(word) + 1):
                split_check(word, split, offset)
                statistics['split_checks'] += 1
            statistics['signed_systems'] += 1
    floor_words = [word for word in words if len(word) <= 6 and lower(word)]
    for u, v in product(floor_words, repeat=2):
        if abs(len(u) * v.count('1') - u.count('1') * len(v)) != 1:
            continue
        commutator(u, v)
        statistics['adjacent_ordered_pairs'] += 1
        du, _ = columns(u)
        dv, _ = columns(v)
        if du * dv <= 0 or abs(du * dv) < 2:
            continue
        for m, n in product(range(1, 3), repeat=2):
            word = u * m + v * n
            for offset in (-1, 1):
                half_bound(word, offset)
                d, r, values = cycle(word, offset)
                equations(word, offset, values)
                g = gcd(d, r)
                qu, qv = columns(u * m)[0] // du, columns(v * n)[0] // dv
                require(qu > 0 and qv > 0 and qu % g == qv % g == 0,
                        'two-run geometric quotient divisibility failed')
                require(3 * g <= abs(d), 'stronger two-run bound failed')
                require(all(x.denominator > 1 for x in values), 'integral rotation found')
                statistics['tp_signed_cases'] += 1
                if '0' in (u, v) or '1' in (u, v):
                    statistics['tp_endpoint_signed_cases'] += 1
                if du < 0:
                    statistics['tp_negative_conductor_signed_cases'] += 1
    quick, full = census(13, 8, 3), census(21, 13, 4)
    require(quick == {'ordered_pairs': 232, 'signed_cases': 4176,
                     'same_sign_pairs_removed_by_product_fence': 0,
                     'distinct_words': 1900, 'distinct_rotation_classes': 856},
            f'quick scope mismatch: {quick}')
    require(full == {'ordered_pairs': 640, 'signed_cases': 20480,
                    'same_sign_pairs_removed_by_product_fence': 0},
            f'full scope mismatch: {full}')
    large_gcd_word = '0' * 10 + '001' * 2
    for offset in (-1, 1):
        d, r, values = cycle(large_gcd_word, offset)
        equations(large_gcd_word, offset, values)
        require((d, r, gcd(d, r)) == (65527, offset * 45056, 11),
                'shared geometric-factor witness mismatch')
        require(all(x.denominator == 5957 for x in values),
                'large-gcd rotation denominator mismatch')
        half_bound(large_gcd_word, offset)
    witness_rows = {}
    for word in ('0', '1', '01', '10', '011', '0000101', '0001', '01111'):
        d, r, values = cycle(word)
        witness_rows[word] = {'D': d, 'rho': r, 'gcd': gcd(d, r),
                              'cyclic_values': [str(x) for x in values]}
    return {'arithmetic': 'exact integers and Fraction Gaussian elimination',
            'domain': 'all binary words length 1..8; all adjacent lower words length 1..6; m,n=1..2; both offsets',
            'coverage': statistics, 'grid_coverage_reproduction': {'quick': quick, 'full': full},
            'targeted_shared_factor_case': {'u': '0', 'v': '001', 'm': 10, 'n': 2,
                                           'D': 65527, 'rho_plus': 45056, 'gcd': 11,
                                           'reduced_denominator': 5957, 'offsets_checked': [-1, 1]},
            'witnesses': witness_rows,
            'limitation': 'Finite attack evidence only; universal claims require the report derivations.'}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--negative-control', choices=('equations', 'engine', 'commutator', 'bound', 'census'))
    args = parser.parse_args()
    try:
        if args.negative_control:
            negative_control(args.negative_control)
        else:
            print(json.dumps(run(), indent=2))
    except ValueError as error:
        print(f'FAIL: {error}', file=sys.stderr)
        return 1
    except RuntimeError as error:
        print(f'CONTROL ERROR: {error}', file=sys.stderr)
        return 2
    return 0


if __name__ == '__main__':
    sys.exit(main())
