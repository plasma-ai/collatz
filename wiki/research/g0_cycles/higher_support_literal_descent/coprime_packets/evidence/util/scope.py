"""Counterexamples and finite first tests, not ordinary-source exclusions."""

from itertools import product
from collections import Counter
from math import lcm

from arithmetic import (C, E, F, Q, T, actual, compose, core6, decode, lines,
                        need, numerator, phases)


def native_failure():
    values, word = actual(103, 3, 53)
    need(word == (1, 2, 2, 2, 1, 1, 1, 1, 2, 2, 3, 1, 3, 1, 1, 2, 3),
         'native-53 word')
    need((len(word), sum(word), min(values), max(values)) == (17, 29, 103, 757),
         'native-53 original data')
    d = 2**sum(word) - 3**len(word)
    integral = {}
    for i, x in enumerate(values):
        rotated = word[i:] + word[:i]
        carry = Q(2*numerator(rotated) + 11*d, 9)
        target, failure = decode(carry, len(word), sum(word))
        need(target is None, 'no literal same-count target at any rotation')
        seed = T[0]*x + T[1]*53
        if seed.denominator == 1:
            integral[x] = int(seed)
        if x == 181:
            need(failure == ('nonpositive tail', 5, -95190), 'named decoding failure')
    need(integral == dict(zip((181, 307, 487, 757, 289, 199, 325),
                              (105, 133, 173, 233, 129, 109, 137))), 'seven integer seeds')
    # Changed counts remain possible: native 5's word 113 maps to the fixed word 3.
    chart = (Q(1, 4), Q(-3, 4))
    target_map, source_map = lines((3,))[-1], lines((1, 1, 3))[-1]
    left = compose(target_map, chart)
    need((left[0]-chart[0], left[1]-chart[1]) ==
         (source_map[0]-1, source_map[1]), 'changed-count point residual')
    need(phases((1, 1, 3), 5) == [19, 31, 49] and phases((3,), 5) == [1],
         'changed-count literal native fixture')


def solve(matrix, vector):
    """Exact elimination; a nonzero pivot at every column also certifies uniqueness."""
    n = len(matrix)
    rows = [[Q(x) for x in row] + [Q(b)] for row, b in zip(matrix, vector)]
    for col in range(n):
        pivot = next((i for i in range(col, n) if rows[i][col]), None)
        need(pivot is not None, 'nonsingular clock matrix')
        rows[col], rows[pivot] = rows[pivot], rows[col]
        divisor = rows[col][col]
        rows[col] = [x/divisor for x in rows[col]]
        for i in range(n):
            if i != col:
                factor = rows[i][col]
                rows[i] = [a-factor*b for a, b in zip(rows[i], rows[col])]
    return [row[-1] for row in rows]


def clock_example():
    sw, tw = E(0) + C, F(0) + C
    k = len(sw)
    matrix = [[1]*k]
    for t in range(1, k):
        matrix.append([matrix[-1][i]*2**sw[(i+t-1) % k] for i in range(k)])
    target_clock = [1]
    for e in tw[:-1]:
        target_clock.append(target_clock[-1]*2**e)
    weights = solve(matrix, target_clock)
    denominator = lcm(*(w.denominator for w in weights))
    need(min(weights) < 0 and denominator == 4091921579596 and
         core6(denominator) == 1022980394899, 'signed nonsmooth synchronous vector')
    sp, tp = phases(sw), phases(tw)
    transported = weights[:]
    for t in range(k):
        need(sum(transported) == 1, 'transport mass')
        need(sum(transported[i]*sp[(i+t) % k] for i in range(k)) == tp[t],
             'transported actual target phase')
        transported = [w*Q(2**sw[(i+t) % k], 2**tw[t])
                       for i, w in enumerate(transported)]
    need(transported == weights, 'transported clock seam')
    # Formal payment can descend at multiplier three away from the pole.
    source = tuple(map(int, '1212221221222'))
    target = tuple(map(int, '1122122122213'))

    def normalized(word):
        a, k, prefix, exponents = sum(word), len(word), 0, []
        for i, e in enumerate(word):
            exponents.append(a*(k-1-i)+k*prefix)
            prefix += e
        return Counter(e-min(exponents) for e in exponents)

    polynomial = Counter()
    for i, coefficient in {0: 1, 1: 1, 3: -1, 4: -1, 6: 1}.items():
        for j, value in normalized(source).items():
            polynomial[i+j] += coefficient*value
    need({i: c for i, c in polynomial.items() if c} == normalized(target),
         'normalized formal payment counterexample')
    sp, tp = phases(source), phases(target)
    need(min(sp) == Q(7870111, 2599981) and max(sp) == Q(17018285, 2599981)
         and max(tp) == Q(16958381, 2599981) and max(tp) < max(sp),
         'actual rational descent of the formal example')


def local_rigidity():
    solutions = 0
    for p, q, r in product(range(-8, 9), repeat=3):
        if Q(2)**r - 3*Q(2)**q + 2*Q(2)**p == 0:
            need((q, r) in ((p, p), (p+1, p+2)), 'three-value classification')
            solutions += 1
    need(solutions == 32, 'complete bounded exponent-triple domain')
