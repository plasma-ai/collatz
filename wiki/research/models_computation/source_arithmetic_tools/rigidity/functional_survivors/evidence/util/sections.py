"""Exact branch-cluster ranks and full-price section-bank tests."""
from common import require
from collections import Counter
from fractions import Fraction
from itertools import product
from pathlib import Path
import json
PRIMES = (1000000007, 1000000009)
NATIVE = ((9, 8), (243, 128), (2187, 2048))

def native_prefix(p, q, s, cap):
    ys, word = ([s], [])
    for _ in range(cap):
        e = -ys[-1] % q
        if e > 1:
            break
        numerator = p * ys[-1] + (p - q) * e
        require(numerator % q == 0, 'numerator % q == 0')
        word.append(e)
        ys.append(numerator // q)
    return (ys, word)

def rank_mod(matrix, prime):
    a = [list(row) for row in matrix]
    if not a:
        return 0
    rank = 0
    for col in range(len(a[0])):
        pivot = next((j for j in range(rank, len(a)) if a[j][col] % prime), None)
        if pivot is None:
            continue
        a[rank], a[pivot] = (a[pivot], a[rank])
        inv = pow(a[rank][col], -1, prime)
        a[rank] = [x * inv % prime for x in a[rank]]
        for j in range(rank + 1, len(a)):
            scalar = a[j][col] % prime
            if scalar:
                a[j] = [(x - scalar * y) % prime for x, y in zip(a[j], a[rank])]
        rank += 1
        if rank == len(a):
            break
    return rank

def offsets(p, q, w):
    d = len(w) - 1
    c = p - q
    result = [q ** (d - 1) * w[d]]
    for t in range(1, d + 1):
        value = p ** (t - 1) * q ** (d - t) * w[d - t]
        value -= c * sum((p ** (t - 1 - h) * q ** (d - t - 1 + h) * w[d - t + h] for h in range(1, t)))
        result.append(value)
    return result

def rank_case(p, q, words, d):
    ranks = []
    for prime in PRIMES:
        full, reduced = ([], [])
        for word in words:
            ds = offsets(p, q, word)
            row = [0] * (2 * (d + 1))
            for t, shift in enumerate(ds):
                row[2 * t + word[d - t]] = pow(2, shift, prime)
            for t in range(d):
                power = p ** t * q ** (d - 1 - t)
                factor = pow(2, power, prime)
                require((factor * (row[2 * t] - row[2 * t + 2]) + row[2 * t + 1] - row[2 * t + 3]) % prime == 0, '(factor * (row[2 * t] - row[2 * t + 2]) + row[2 * t + 1] - row[2 * t + 3]) % prime == 0')
            full.append(row)
            reduced.append([row[2 * t] for t in range(d + 1)] + [row[1]])
        rf, rr = (rank_mod(full, prime), rank_mod(reduced, prime))
        require(rf == rr <= d + 2, 'rf == rr <= d + 2')
        ranks.append(rf)
    return ranks

def finite_words(tape, d):
    return sorted({tuple(tape[i:i + d + 1]) for i in range(len(tape) - d)})

def resonance_checks():
    actual, actual_word = native_prefix(3, 2, 1, 1500)
    fixed, fixed_word = native_prefix(9, 8, 891711488, 100)
    require(len(actual_word) == 1500 and len(fixed_word) == 18, 'len(actual_word) == 1500 and len(fixed_word) == 18')
    thue = [n.bit_count() % 2 for n in range(8192)]
    fib = [0]
    while len(fib) < 8192:
        fib = [v for x in fib for v in ((0, 1) if x == 0 else (0,))]
    rows = []
    for p, q in ((3, 2),) + NATIVE:
        for d in range(1, 9):
            for name, tape in (('full', None), ('thue', thue), ('fibonacci', fib), ('actual_q2_source1', actual_word)):
                words = list(product((0, 1), repeat=d + 1)) if tape is None else finite_words(tape, d)
                ranks = rank_case(p, q, words, d)
                require(max(ranks) == d + 2, 'max(ranks) == d + 2', (p, q, d, name, ranks))
                rows.append(dict(p=p, q=q, d=d, word_set=name, rows=len(words), ranks=ranks))
    local = []
    for d in range(1, 7):
        local.append(dict(d=d, ranks=rank_case(9, 8, finite_words(fixed_word, d), d)))
    alternate = [0, 1] * 100
    periodic = [dict(d=d, ranks=rank_case(9, 8, finite_words(alternate, d), d)) for d in range(1, 7)]
    require(periodic[0]['ranks'] == [2, 2], "periodic[0]['ranks'] == [2, 2]")
    for p, q, ys, w in ((3, 2, actual, actual_word), (9, 8, fixed, fixed_word)):
        ks = [(y + e) // q for y, e in zip(ys, w)]
        for d in range(1, 7):
            for j in range(d, len(w)):
                ds = offsets(p, q, w[j - d:j + 1])
                for t in range(d + 1):
                    require(p ** t * q ** (d - t) * ks[j - t] == q ** (d - 1) * ys[j] + ds[t], 'p ** t * q ** (d - t) * ks[j - t] == q ** (d - 1) * ys[j] + ds[t]')
    return dict(full_rank_cases=rows, fixed_source=891711488, fixed_native_windows=local, periodic_control=periodic)

def bank_checks():
    reports = []
    for p, q, s, cap in ((3, 2, 1, 1500), (9, 8, 891711488, 100), (9, 8, 8 ** 256, 300)):
        ys, word = native_prefix(p, q, s, cap)
        doubling = 1
        while p ** doubling < 2 * q ** doubling:
            doubling += 1
        for level in range(0, 450):
            M = q ** level
            if M < s or M > ys[-1]:
                continue
            crossing = next((j for j, y in enumerate(ys) if y >= M))
            require(1 <= ys[crossing] // M <= 1, '1 <= ys[crossing] // M <= 1')
            small = [(y % M, y // M) for y in ys[crossing:] if y // M < 32]
            counts = Counter((k for r, k in small))
            require(max(counts.values()) <= doubling, 'max(counts.values()) <= doubling')
            norm = sum((Fraction(1, 2 ** k) for r, k in small), Fraction(0))
            require(Fraction(1, 2) <= norm <= doubling, 'Fraction(1, 2) <= norm <= doubling')
            require(len(small) <= 5 * doubling, 'len(small) <= 5 * doubling')
            tail_bound = Fraction(doubling, 2 ** 31)
            require(all((y == M * (y // M) + y % M for y in ys[crossing:])), 'all((y == M * (y // M) + y % M for y in ys[crossing:]))')
            reports.append(dict(p=p, q=q, source=s, level=level, M=M, crossing=crossing, endpoint=ys[crossing], quotient=1, residue=ys[crossing] - M, prefix_count=crossing, small_terms=len(small), norm=str(norm), tail_bound=str(tail_bound), smallest_lift_exponent=ys[crossing], smallest_lift_bill_over_divisor='1'))
    require(reports, 'reports')
    return reports

def truncated_module_fixture():
    p, q, s = (9, 8, 891711488)
    ys, w = native_prefix(p, q, s, 100)
    out = []
    for L in (3, 8, 12, 18):
        for d in range(1, 5):
            for t in range(d):
                scale = p ** t * q ** (d - 1 - t)
                poly = Counter()
                for j in range(L):
                    for degree, coefficient in ((scale * (ys[j] + 1), 1), (scale * (ys[j + 1] + 1), -1)):
                        poly[degree] += coefficient
                        if poly[degree] == 0:
                            del poly[degree]
                require(poly == Counter({scale * (s + 1): 1, scale * (ys[L] + 1): -1}), 'poly == Counter({scale * (s + 1): 1, scale * (ys[L] + 1): -1})')
                out.append(dict(L=L, d=d, t=t, scale=scale, source_exponent=scale * (s + 1), endpoint_exponent=scale * (ys[L] + 1)))
    return out
