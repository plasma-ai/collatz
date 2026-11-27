"""Exact endpoint corrections and a bounded numerical Fourier first test.

The Fourier numbers are exploratory double precision, not certificates.
Everything labelled exact uses integers or fractions. No ordinary source is
extended beyond its actual guard.
"""
from checks import require
import json
import math
import sys
from fractions import Fraction as F
from itertools import product
import numpy as np

def emit(**row):
    print(json.dumps(row, default=str), flush=True)

def circular_cover(intervals):
    """Length of the smallest closed circular arc covering the intervals."""
    pieces = []
    for lo, hi in intervals:
        if hi - lo >= 1:
            return F(1)
        integer = lo.numerator // lo.denominator
        lo, hi = (lo - integer, hi - integer)
        if hi <= 1:
            pieces.append((lo, hi))
        else:
            pieces.extend(((lo, F(1)), (F(0), hi - 1)))
    merged = []
    for lo, hi in sorted(pieces):
        if merged and lo <= merged[-1][1]:
            merged[-1] = (merged[-1][0], max(hi, merged[-1][1]))
        else:
            merged.append((lo, hi))
    gaps = [merged[i + 1][0] - merged[i][1] for i in range(len(merged) - 1)]
    gaps.append(1 + merged[0][0] - merged[-1][1])
    return 1 - max(gaps)

def geometry():
    a, b, M = (243, 128, 115)
    modulus = b * M
    state = [next((y for y in range(modulus) if y % M == 106 and (a * y + M * e) % b == 0)) for e in (0, 1)]
    centers = [state[e] + e for e in (0, 1)]
    require('state == [2176, 10111]', state == [2176, 10111])
    require('centers == [2176, 10112]', centers == [2176, 10112])
    require('math.gcd(centers[1] - centers[0], modulus) == b', math.gcd(centers[1] - centers[0], modulus) == b)
    x = F(b, a)
    rows = []
    for k in range(1, M + 1):
        t = F(k, modulus)
        length = circular_cover([(t * centers[0], t * (centers[0] + x)), (t * (centers[1] - x), t * centers[1])])
        require('length >= F(2, a) > F(1, a)', length >= F(2, a) > F(1, a))
        rows.append((length, k))
    best = min(rows)
    require('best == (F(2, a), M)', best == (F(2, a), M))
    emit(test='GE_one_step_residue_arc', exact=True, states=state, centers=centers, center_difference=centers[1] - centers[0], complementary_difference=modulus - centers[1] + centers[0], multipliers_checked=len(rows), minimum_cover=best[0], k=best[1], narrowing_to_one_over_a=False)

def integer_lengths():
    count = 0
    for a, b in ((9, 8), (243, 128), (2187, 2048), (3, 2), (5, 2)):
        best = None
        for coeff in product(range(-2, 3), repeat=5):
            if not any(coeff):
                continue
            P = [0] * 6
            for j, c in enumerate(coeff):
                P[j] -= a * c
                P[j + 1] += b * c
            nonzero = [z for z in P if z]
            require('nonzero[0] % a == 0 and nonzero[-1] % b == 0', nonzero[0] % a == 0 and nonzero[-1] % b == 0)
            length = sum(map(abs, P))
            require('length >= a + b', length >= a + b)
            best = length if best is None else min(best, length)
            count += 1
        require('best == a + b', best == a + b)
        emit(test='integer_annihilator_length', exact=True, a=a, b=b, minimum_in_test=best, universal_bound=a + b)
    emit(test='integer_annihilator_checks', exact=True, checks=count)

def survivor_residues(a, b, M, N):
    modulus = b ** N
    c = [-M * pow(b, j, modulus) * pow(a, -j - 1, modulus) % modulus for j in range(N)]
    residues = [0]
    for z in c:
        residues += [(v + z) % modulus for v in residues]
    require('len(set(residues)) == 2 ** N', len(set(residues)) == 2 ** N)
    return (c, residues)

def fourier():
    for N in range(1, 8):
        a, b, M = (9, 8, 1)
        modulus = b ** N
        coeff, residues = survivor_residues(a, b, M, N)
        absolute_sum = 0.0
        test_sources = [1, 7, 8, 63, 61132856]
        transforms = np.zeros(len(test_sources), dtype=np.complex128)
        for start in range(0, modulus, 65536):
            h = np.arange(start, min(start + 65536, modulus), dtype=np.int64)
            values = np.ones(len(h), dtype=np.complex128)
            for c in coeff:
                phases = h * c % modulus
                values *= 1 + np.exp(2j * np.pi * phases / modulus)
            absolute_sum += np.abs(values).sum()
            for i, y in enumerate(test_sources):
                transforms[i] += (values * np.exp(-2j * np.pi * (h * y % modulus) / modulus)).sum()
        transforms /= modulus
        exact = [int(y % modulus in set(residues)) for y in test_sources]
        require('max((abs(z - expected) for z, expected in zip(transforms, exact))) < 1e-08', max((abs(z - expected) for z, expected in zip(transforms, exact))) < 1e-08)
        L1 = absolute_sum / modulus
        require('L1 >= 1 - 1e-10', L1 >= 1 - 1e-10)
        positive_min = min((z for z in residues if z)) if N else None
        emit(test='absolute_Fourier', numerical=True, a=a, b=b, N=N, frequencies=modulus, L1=L1, independent_model=(4 / math.pi) ** N, nontrivial_absolute_bound=L1 - (2 / b) ** N, exact_positive_minimum=positive_min, inverse_at_sources=exact, sources=test_sources, maximum_inverse_error=max((abs(z - v) for z, v in zip(transforms, exact))))

def signed_recursion():
    """Exact phase-preserving recursion, tested without numerical Fourier."""
    tests = 0
    for a, b, M in ((9, 8, 1), (243, 128, 115), (2187, 2048, 1), (3, 2, 1), (3, 2, -1), (5, 2, 1)):
        previous = {0}
        for N in range(1, 8):
            _, residues = survivor_residues(a, b, M, N)
            current = set(residues)
            values = list(range(-30, 31)) + residues[:8] + [b ** N, b ** N - 1]
            for y in values:
                actual = int(y % b ** N in current)
                rhs = sum((int((a * y + M * e) // b % b ** (N - 1) in previous) for e in (0, 1) if (a * y + M * e) % b == 0))
                require('actual == rhs', actual == rhs)
                tests += 1
            require('b ** N % b ** N in current', b ** N % b ** N in current)
            if M == a - b:
                require('-1 % b ** N in current', -1 % b ** N in current)
            if (a, b, M) == (3, 2, -1):
                require('1 % b ** N in current', 1 % b ** N in current)
            if b == 2:
                require('len(current) == b ** N', len(current) == b ** N)
            previous = current
    emit(test='phase_preserving_recursion', exact=True, checks=tests, contraction_estimate=False, controls='positive finite all-zero, negative fixed, signed positive fixed, complete three/five')

def repetitions():
    specs = [(9, 8, 1, 61132856, 8), (243, 128, 115, 2608289966896035103518189240573311, 18), (2187, 2048, 1, 1701280529502199655554463744, 8), (3, 2, 1, 1, 250)]
    checks = 0
    for a, b, M, y0, guard in specs:
        ys, e = ([y0], [])
        for _ in range(guard):
            digit = next((v for v in (0, 1) if (a * ys[-1] + M * v) % b == 0))
            e.append(digit)
            ys.append((a * ys[-1] + M * digit) // b)
        xi = F(y0) + F(M, a - b)
        repeats = 0
        for m in range(1, min(16, guard) + 1):
            for j in range(guard - m + 1):
                for i in range(j):
                    same = e[i:i + m] == e[j:j + m]
                    require('same == ((ys[j] - ys[i]) % b ** m == 0)', same == ((ys[j] - ys[i]) % b ** m == 0))
                    if same:
                        require('b ** m <= ys[j] - ys[i] < xi * F(a, b) ** j', b ** m <= ys[j] - ys[i] < xi * F(a, b) ** j)
                        repeats += 1
                    checks += 1
        emit(test='ordinary_repetition_floor', exact=True, a=a, b=b, source=y0, guard=guard, repeated_factors=repeats, sigma=math.log(b) / math.log(a / b))
    emit(test='repetition_congruences', exact=True, checks=checks)
if __name__ == '__main__':
    mode = sys.argv[1] if len(sys.argv) > 1 else 'exact'
    if mode == 'exact':
        geometry()
        integer_lengths()
    elif mode == 'fourier':
        fourier()
    elif mode == 'signed':
        signed_recursion()
        repetitions()
