#!/usr/bin/env python3
"""Exact finite checks for L798 and the AC-to-SM composition.

Domain: the complement-splice construction in L798, all choices of its first
three eligible flips and three deterministic longer choice streams. Arithmetic
is integral throughout each verdict. The exact infinite proof is L798's
_proof.md; no finite prefix proves its infinite claims.

Checks: construction geometry, the complete unshifted order window for
Q=1+X^L, degree, height and sums modulo 5 and 23; direct convolution at the
first window; mutations at both order endpoints and a wrong sign; all agreement
runs and depth collisions on three finite prefixes; exclusion of the prescribed
PB4 prefix there; density and distinct-choice controls. Bounds on scores use
the proved rational lower bound log_2(243/128)>9/10. Decimal scores are not used.

Dependencies: repository tools.Checker and evidence_parser, otherwise stdlib.
Usage from the repository root: uv run --no-sync python <this file> [--quick]
Expected runtime: a few seconds, with --quick reducing the run-scan length.
"""

import itertools
import re
import sys

from tools import Checker, evidence_parser


def base_word(length):
    word = []
    run = 1
    while len(word) < length:
        word.extend([1] * run)
        word.append(0)
        run += 1
    return word[:length]


def eligible_middle(base, cursor, size):
    """First full base 1-run in the first half, including both base boundaries."""
    for start in range(cursor, cursor + size // 2):
        if base[start] != 1 or (start and base[start - 1] != 0):
            continue
        end = start
        while end < len(base) and base[end] == 1:
            end += 1
        if end <= cursor + size // 2 and end - start >= 21:
            return (start + end - 1) // 2 - cursor
    return None


def ac_word(length, choices):
    """Build actual C copies and fresh W blocks, retaining their coordinates."""
    base = base_word(4 * length + 200)
    word = base[:64]
    cursor = 64
    last_w_start = 0
    stages = []
    eligible = 0
    while len(word) < length:
        P = len(word)
        L = (P + 1) // 2 + 1
        r = P // 2
        tail_start = P - L
        word.extend(1 - bit for bit in word[tail_start:P])
        w_start = len(word)
        fresh = base[cursor:cursor + 2 * P]
        mid = eligible_middle(base, cursor, 2 * P)
        flipped = False
        if mid is not None:
            flipped = bool(choices(eligible))
            eligible += 1
            if flipped:
                fresh[mid] = 0
        word.extend(fresh)
        stages.append(dict(P=P, L=L, r=r, tail_start=tail_start,
                           previous_w_start=last_w_start, w_start=w_start,
                           base_start=cursor, flip=mid if flipped else None,
                           eligible_middle=mid))
        last_w_start = w_start
        cursor += 2 * P
    return word[:length], stages


def runs(bits):
    """Every maximal agreement interval, including prefix-truncated ones."""
    n = len(bits)
    packed = int(''.join(map(str, reversed(bits))), 2)
    for shift in range(1, n):
        width = n - shift
        diff = (packed ^ (packed >> shift)) & ((1 << width) - 1)
        word = format(diff, f'0{width}b')[::-1]
        for match in re.finditer('0+', word):
            start, end = match.span()
            yield shift, start, end - start


def kernel_residual(bits, r, L, sign=1):
    return [(-1) ** bits[j] + sign * (-1) ** bits[j - L]
            for j in range(2 * r + 1, 3 * r + 1)]


def selection_checks(bits, stages):
    geometry = membership = mutations = True
    checked = 0
    for stage in stages:
        P, L, r = (stage[key] for key in ('P', 'L', 'r'))
        geometry &= stage['tail_start'] >= stage['previous_w_start']
        geometry &= 1 <= L <= 2 * r and P <= 2 * r + 1 and 3 * r < P + L
        if 3 * r >= len(bits):
            continue
        checked += 1
        residual = kernel_residual(bits, r, L)
        membership &= not any(residual)
        mutations &= any(kernel_residual(bits, r, L, sign=-1))
        for j in (2 * r + 1, 3 * r):
            corrupt = list(bits)
            corrupt[j] ^= 1
            mutations &= any(kernel_residual(corrupt, r, L))
    return geometry, membership, mutations, checked


def main():
    args = evidence_parser(__doc__).parse_args()
    checker = Checker()
    checker.check('exact score enclosure: 9/10 < log2(243/128) < 1',
                  243 ** 10 > 2 ** 79 and 243 < 256)
    N = 3000 if args.quick else 9000
    samples = []
    for name, choices in (('no flips', lambda _: 0),
                          ('all flips', lambda _: 1),
                          ('alternating flips', lambda i: i % 2)):
        bits, stages = ac_word(N, choices)
        geometry, member, mutated, count = selection_checks(bits, stages)
        checker.check(f'{name}: copied-tail geometry and every completed kernel window ({count})',
                      geometry and member and count == (3 if args.quick else 4))
        checker.check(f'{name}: wrong sign and both endpoint corruptions detected', mutated)
        expected = [(64, 33, 32), (225, 114, 112), (789, 396, 394), (2763, 1383, 1381)]
        checker.check(f'{name}: first four stages have the stated coordinates',
                      [(s['P'], s['L'], s['r']) for s in stages[:4]] == expected)
        # A dense convolution implementation checks the sparse interpretation once.
        r, L = 32, 33
        q = [0] * (2 * r + 1)
        q[0] = q[L] = 1
        a = [(-1) ** bit for bit in bits]
        checker.check(f'{name}: direct convolution, height 1, sum 2 at r=32',
                      max(map(abs, q)) == 1 and sum(q) == 2
                      and all(sum(q[k] * a[j-k] for k in range(2*r+1)) == 0
                              for j in range(2*r+1, 3*r+1))
                      and all(sum(q) % p != 0 for p in (5, 23)))
        max_agreement_bound = -10 ** 9
        late_bound = -10 ** 9
        for k, i, R in runs(bits):
            bound = 70 * R - 9 * (i + k)  # ten times an upper bound for the score
            max_agreement_bound = max(max_agreement_bound, bound)
            if 4 * (i + k) >= N:
                late_bound = max(late_bound, bound)
        checker.check(f'{name}: all prefix agreement scores < 100; late scores < 0',
                      max_agreement_bound < 1000 and late_bound < 0,
                      f'upper bounds x10: {max_agreement_bound}, late {late_bound}')
        depth = [letter for bit in bits for letter in (bit, 1-bit)]
        max_depth_bound = max(70 * M - 9 * (s + h) for h, s, M in runs(depth))
        checker.check(f'{name}: all prefix depth collision main terms < 100',
                      max_depth_bound < 2000, f'upper bound x20: {max_depth_bound}')
        target = ''.join(map(str, base_word(55)))
        checker.check(f'{name}: no b[0:55] occurrence starting at 64 or later',
                      ''.join(map(str, bits)).find(target, 64) == -1)
        zeros = bits.count(0)
        checker.check(f'{name}: both symbols occupy more than 1/12 of this prefix',
                      12 * zeros > N and 12 * (N - zeros) > N)
        samples.append(bits)
    checker.check('three choice streams produce distinct prefixes',
                  len({tuple(word) for word in samples}) == 3)

    # All three early eligible choices. In this finite batch the chosen flips
    # precede the next copied tails, so copied-flip coverage is not exercised.
    prefixes = set()
    all_choices_ok = True
    choices_count = 0
    for directives in itertools.product((0, 1), repeat=3):
        bits, stages = ac_word(10000, lambda i, d=directives: d[i] if i < len(d) else 0)
        geometry, member, mutated, count = selection_checks(bits, stages)
        all_choices_ok &= geometry and member and mutated and count == 4
        prefixes.add(tuple(bits))
        choices_count += 1
    checker.check('all eight first-three-flip choices retain selection and are distinct',
                  all_choices_ok and choices_count == 8 and len(prefixes) == 8)
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
