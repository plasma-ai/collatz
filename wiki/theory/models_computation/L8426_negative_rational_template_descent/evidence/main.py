"""Exact author evidence for L8426 and its ordinary-source compression control.

The proof supplies the infinite reduction, conditional on L328's published
logarithm input. This entry point recomputes the integer tail inequalities,
exact gap reduction, every remaining core, and every integer guard. It also
runs a less-pruned whole-winding check and the native controls. No independent
verification or proof of the external logarithm theorem is claimed.

Arithmetic: integers and Fraction. Dependencies: standard library and tools.
Coverage: full; no quick mode. Expected runtime: under a minute.
No cached output or external data is read. Checks survive python -O.
"""

import json
from fractions import Fraction
from itertools import combinations
from math import gcd

from tools import Checker, evidence_parser

checker = Checker(quiet=True)


def require(condition, label):
    if not checker.check(label, bool(condition)):
        raise ValueError(label)


def word_data(word):
    A, B, C = 1, 1, 0
    for bit in word:
        if bit == '1':
            A, C = 3 * A, 3 * C + B
        B *= 2
    return A, B, C


def literal(x, word, multiplier=3, offset=1):
    x = Fraction(x)
    rows = [x]
    for bit in word:
        require(x.denominator % 2 == 1, 'odd denominator')
        require(x.numerator % 2 == int(bit), 'physical parity')
        x = (multiplier * x + offset) / 2 if bit == '1' else x / 2
        rows.append(x)
    return rows


def reduction():
    require(27 < 32, 'K>=6 ensures z<1/2')
    require(
        2 ** (20 * 648) >= 3 ** (10 * 648) * 1080**20 * 648**266,
        'logarithm tail at 648',
    )
    require(2**20 * 648**266 > 3**10 * 649**266, 'tail ratio monotonicity')
    C, reductions = 648, []
    while True:
        gap, j, n = min(
            (
                Fraction(2 ** (A := 3**j).bit_length() - A, 2 ** A.bit_length()),
                j,
                A.bit_length(),
            )
            for j in range(1, C)
        )
        d = 0
        while gap * 4 ** (d + 1) < 3 ** (d + 1):
            d += 1
        require(gap * 2 ** (2 * d + 1) > 3**d, 'partial-winding K bound')
        new_C = 2 * d + 1
        reductions.append([C, new_C, j, n, d])
        if new_C >= C:
            break
        C = new_C
    require(
        reductions
        == [
            [648, 47, 306, 485, 23],
            [47, 31, 41, 65, 15],
            [31, 25, 29, 46, 12],
            [25, 23, 17, 27, 11],
            [23, 23, 17, 27, 11],
        ],
        'complete gap reductions',
    )
    require(gap == Fraction(5077565, 134217728), 'final gap')
    return gap, d, C, reductions


def enumerate_guards(partial):
    gap, max_k, cut, reductions = reduction()
    cores = pruned = tested = 0
    rectangles = []
    for k in range(1, max_k + 1):
        max_r = 1
        while gap * 2 ** (k * (max_r + 1)) < 3**k:
            max_r += 1
        rectangles.append([k, max_r])
        for p in range(k, (3**k).bit_length()):
            for positions in combinations(range(p), k):
                Q = ''.join('1' if j in positions else '0' for j in range(p))
                A, B, C = word_data(Q)
                require(A > B, 'expanding core')
                require(0 < C <= 2 ** (p - k) * (3**k - 2**k), 'carry bound')
                a = C // gcd(C, A - B)
                cores += 1
                for r in range(2, max_r + 1):
                    for s in range(p if partial else 1):
                        P = Q * r + Q[:s]
                        AA, BB, CC = word_data(P)
                        K, L = P.count('1'), len(P)
                        if partial and (K >= cut or gap * BB >= a):
                            pruned += 1
                            continue
                        for b in range(max(0, AA.bit_length() - L), 2 * K - L + 1):
                            modulus = BB << b
                            D = modulus - AA
                            require(D > 0, 'contracting full word')
                            x = (-CC * pow(AA, -1, modulus)) % modulus or modulus
                            require(D * x > CC, 'all ordinary representatives descend')
                            tested += 1
                            # All partial cases, plus an independent integer
                            # affine endpoint on the larger whole-run census.
                            if partial:
                                rows = literal(x, P + '0' * b)
                                require(
                                    all(v.denominator == 1 and v > 0 for v in rows),
                                    'ordinary positive source throughout',
                                )
                                require(rows[-1] < x, 'literal endpoint descent')
                            else:
                                require(
                                    (AA * x + CC) % modulus == 0,
                                    'whole-word endpoint guard',
                                )
                                require(
                                    (AA * x + CC) // modulus < x,
                                    'whole-word endpoint descent',
                                )
    require(cores == 27324, 'all finite cores')
    require(
        rectangles == [[1, 6], [2, 3], [3, 3]] + [[k, 2] for k in range(4, 12)],
        'complete repeat ranges',
    )
    require(
        (pruned, tested) == ((426269, 222) if partial else (0, 257841)),
        'complete guard counts',
    )
    return dict(
        partial=partial,
        cores=cores,
        pruned=pruned,
        guards=tested,
        reductions=reductions,
    )


def controls():
    cycles = [
        (Fraction(5, 7), '1100', 3, 1),
        (Fraction(19, 5), '11100', 3, 1),
        (5, '110', 3, -1),
        (17, '11110111000', 3, -1),
        (13, '1110000', 5, 1),
        (17, '1100100', 5, 1),
        (1, '10' * 5, 3, 1),
        (5, '1100', 3, 7),
        (19, '11100', 3, 5),
    ]
    for x, word, m, c in cycles:
        rows = literal(x, word, m, c)
        require(rows[-1] == x and all(v > 0 for v in rows), 'native control cycle')
    require((Fraction(5, 7) + 1) / 4 == Fraction(3, 7), '5/7 noninteger pivot')
    require((Fraction(19, 5) + 1) / 8 == Fraction(3, 5), '19/5 noninteger pivot')
    require(
        (3 * 13 + 1) // 8 == 5 and 5 * (128 - 125) == 2**4 - 1,
        'multiplier-five pivot equality',
    )
    Q = '1011'
    A, B, C = word_data(Q)
    require(Fraction(-C, A - B) == Fraction(-29, 11), 'seven-quarter reference')
    word = Q + Q[:3] + '0'
    rows = literal(9, word)
    require(
        rows[-1] == 10 and word_data(word)[:2] == (243, 256),
        'seven-quarter endpoint counterexample',
    )
    return len(cycles)


def compression_control():
    phases = []
    for start in (-1, -5, -17):
        v = start
        while True:
            phases.append(v)
            v = (3 * v + 1) // 2 if v % 2 else v // 2
            if v == start:
                break
    require(len(phases) == 15, 'all unit negative phases')
    max_length = max_ones = 0
    for shift in range(4):
        for start in phases:
            v, length, ones = start, 0, 0
            while length < 100 and v % 2 == int('1110'[(shift + length) % 4]):
                bit = v % 2
                ones += bit
                length += 1
                v = (3 * v + 1) // 2 if bit else v // 2
            require(length < 100, 'finite phase mismatch')
            max_length, max_ones = max(max_length, length), max(max_ones, ones)
    require((max_length, max_ones) == (8, 6), 'uniform unit-template match bound')
    literal(-25, '1110111')
    samples = []
    for r in range(1, 61):
        b = (27**r).bit_length() - 4 * r
        word = '1110' * r + '0' * b
        A, B, C = word_data(word)
        x = (-C * pow(A, -1, B)) % B or B
        rows = literal(x, word)
        require(rows[-1] < x, 'ordinary repeated-core source descends')
        require((11 * x + 19) % 16**r == 0, 'same-source rational-template pivot')
        t = (11 * x + 19) // 16**r
        require(
            27**r * t - 19 == 11 * 2**b * rows[-1],
            'complete literal zero-tail equation',
        )
        a, den = 1, 1
        for index, bit in enumerate(word):
            a *= 3 ** int(bit)
            den *= 2
            require(
                a >= den if index < len(word) - 1 else a < den,
                'first multiplier crossing',
            )
        if r in (1, 2, 3, 7):
            samples.append([r, b, x, int(rows[-1]), (r + 1) // 2])
    return dict(max_match=max_length, max_ones=max_ones, ordinary_samples=samples)


def coverage_control():
    word = '11011111010110111011110100111011011111100111100010101000100'
    rows = literal(27, word)
    require(len(word) == 59 and rows[-1] == 23, 'uncovered ordinary first crossing')
    A, B = 1, 1
    for j, bit in enumerate(word):
        A *= 3 ** int(bit)
        B *= 2
        require(A >= B if j < len(word) - 1 else A < B, '27 first-crossing multiplier')
    phases = []
    for start in (-1, -5, -17):
        v = start
        while True:
            phases.append(v)
            v = (3 * v + 1) // 2 if v % 2 else v // 2
            if v == start:
                break
    best = [len(word) + 1] * (len(word) + 1)
    best[0] = 0
    for j in range(len(word)):
        if word[j] == '0':
            best[j + 1] = min(best[j + 1], best[j])
        for start in phases:
            v = start
            for h in range(j, len(word)):
                bit = v % 2
                if bit != int(word[h]):
                    break
                v = (3 * v + 1) // 2 if bit else v // 2
                best[h + 1] = min(best[h + 1], best[j] + 1)
    require(best[-1] == 9, '27 requires nine original template runs')
    trailing = len(word) - len(word.rstrip('0'))
    for b in range(trailing + 1):
        P = word[:-b] if b else word
        for p in range(1, len(P) // 2 + 1):
            Q = P[:p]
            a, den, _ = word_data(Q)
            if a > den:
                require(
                    any(P[j] != Q[j % p] for j in range(len(P))),
                    '27 has no two-winding decomposition',
                )
    A, B, C = word_data(word)
    require(
        (-C * pow(A, -1, B)) % B == 27 and (B - A) * 27 > C,
        'complete 27 cylinder strictly descends',
    )
    return dict(x=27, y=23, length=59, unit_runs=9, two_winding_decompositions=0)


def single_winding_first_test():
    """A bounded observation for the open first-crossing extension."""
    checked = maximum = 0
    for start in range(3, 100001, 2):
        x, A, B = start, 1, 1
        for n in range(1, 2001):
            bit = x % 2
            A *= 3**bit
            B *= 2
            x = (3 * x + 1) // 2 if bit else x // 2
            if A < B:
                require(x < start, 'finite first-crossing scout descends')
                maximum = max(maximum, n)
                checked += 1
                break
        else:
            require(False, 'finite first-crossing scout reaches its crossing')
    require((checked, maximum) == (49999, 135), 'finite scout scope')
    return dict(
        odd_sources=checked,
        upper_source=100000,
        step_cap=2000,
        largest_crossing=maximum,
    )


def main():
    evidence_parser(__doc__.splitlines()[0], quick=False).parse_args()
    print(
        json.dumps(
            dict(
                partial=enumerate_guards(True),
                whole=enumerate_guards(False),
                controls=controls(),
                compression=compression_control(),
                coverage=coverage_control(),
                single_winding_scout=single_winding_first_test(),
            ),
            sort_keys=True,
        )
    )
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
