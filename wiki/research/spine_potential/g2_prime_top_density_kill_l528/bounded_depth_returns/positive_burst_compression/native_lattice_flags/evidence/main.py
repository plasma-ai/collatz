"""Exact evidence for native lattice flags, sparse minors and constant spans.

Default coverage: every strict binary window at orders 2,3,4, all maximal
minors, the specified index/real-factor/sign counterexamples, constant
spans at orders 2,3,6,12 and denominators 9,25, four cycle controls,
full TM native kernels at 6,12,18,24,32 and period-ten kernels at 9,18,24,
six stopping strata, eight structured/random controls, and the two
shifted-generator TM tests, three deterministic minor samples and the
explicit expensive coordinate flag. Decisions use exact integers and fractions;
printed logarithms are descriptive. All inputs and definitions are here
or in util/common.py. Requires the repository tools and python-flint.
Expected runtime is a few minutes and less than 4 GiB with one thread.
--quick omits n24/n32 kernels, reduces native and stratum cases and the
balance controls, but retains every small-window counterexample and
constant-span control. No cofinal bound or solution of L528 is checked.
"""
import itertools
import json
import math
import random
import sys
from fractions import Fraction

import flint
from util.common import (
    core, covol_squared, divisor, exponent, log2_fraction, matrix,
    minimum_data, require, restrict, saturated_kernel, setup, valuation,
)

from tools import Checker, evidence_parser


def small_windows():
    for n, expected_count, expected_cores in ((2, 6, 1), (3, 48, 6), (4, 384, 38)):
        count = nontrivial = 0
        for bits in itertools.product((0, 1), repeat=3 * n - 3):
            if bits[2 * n - 2] < bits[2 * n - 3]:
                continue
            count += 1
            u = exponent(bits, n)
            a = matrix(u, n)
            b = restrict(a, range(2 * n - 2))
            da, db = divisor(a), divisor(b)
            require(db % da == 0, 'Integral coordinate image index')
            nontrivial += core(db // da) != 1
            alternating = tuple(range(2, 2 * n + 1, 2))
            truncated = (2, 3) + tuple(range(5, 2 * n, 2))
            for cols in itertools.combinations(range(2, 2 * n + 1), n):
                det = int(matrix(u, n, cols).det())
                low = sum(u[i - cols[i - 1]] for i in range(1, n + 1))
                high = sum(u[i - cols[n - i]] for i in range(1, n + 1))
                if det:
                    e2 = valuation(det, 2) - 3 * low
                    e3 = valuation(det, 3) - 2 * n * max(u.values()) + 2 * high
                    require(e2 >= 0 and e3 >= 0, 'One-sided tropical valuations')
                if cols == alternating:
                    require(det != 0 and e2 == 0 and e3 == 0, 'Separated-column valuations')
                if cols == truncated:
                    require(det != 0 and e2 == 0, 'Strict truncated two-adic valuation')
        require((count, nontrivial) == (expected_count, expected_cores), 'Exhaustive native counts')
    a = matrix(exponent('001', 2), 2)
    b = restrict(a, range(2))
    require(divisor(b) // divisor(a) == 12393, 'Coordinate index 3^6 times 17')
    a = matrix(exponent('011', 2), 2)
    b = restrict(a, range(2))
    ratio = Fraction(int((a * a.transpose()).det()), int((b * b.transpose()).det()))
    require(ratio == Fraction(203562821049201, 22876792454961) and ratio > 4,
            'Real factor exceeds two')
    a = matrix(exponent('010010100', 4), 4)
    b = restrict(a, range(6))
    require(core(divisor(b) // divisor(a)) == 13, 'Truncated coordinate core thirteen')
    require(math.prod(9 ** d - 8 ** d for d in range(1, 9)) % 13 != 0, 'Outside short product')
    for bits, cols, expected in (
        ('001000', [2, 4, 6], Fraction(-118773965127680, 16677181699666569)),
        ('000001', [2, 3, 4], Fraction(-183808, 43046721)),
    ):
        u = exponent(bits, 3)
        actual = Fraction(int(matrix(u, 3, cols).det()), 9 ** (3 * max(u.values())))
        require(actual == expected < 0, 'Negative native minor')
    require(matrix(exponent('100', 2), 2, [3, 4]).det() == 0, 'Zero native subminor')
    u = exponent('000010', 3)
    det = int(matrix(u, 3, [2, 3, 5]).det())
    high = sum(u[i - [5, 3, 2][i - 1]] for i in range(1, 4))
    require(valuation(det, 3) - 6 * max(u.values()) + 2 * high == 4, 'Truncated three-adic excess')


def constant_spans():
    for denominator, e, n in itertools.product((9, 25), (0, 1), (2, 3, 6, 12)):
        p = [1]
        for i in range(1, n + 1):
            following = [0] * (len(p) + 1)
            for j, x in enumerate(p):
                following[j] -= denominator ** i * x
                following[j + 1] += 8 ** i * x
            p = following
        wmax = 2 * n * n + n
        vectors = []
        for start in range(2, n + 1):
            vector = [0] * (2 * n - 1)
            for j, x in enumerate(p):
                k = start + j
                weight = k * (k + 1) // 2 - e * k
                vector[k - 2] = x * 8 ** (wmax - weight) * denominator ** weight
            vectors.append(vector)
        k = flint.fmpz_mat(vectors)
        u = {t: t * (t - 1) // 2 + e * t for t in range(1 - 2 * n, n - 1)}
        a = matrix(u, n, denominator=denominator)
        require(not any((k * a.transpose()).entries()) and k.rank() == n - 1, 'Explicit full span')
        bound = 2 ** n * denominator ** ((5 * n * n + 3 * n) // 2)
        require(max(abs(int(x)) for x in k.entries()) <= bound, 'Explicit height bound')
        if denominator == 9:
            require(bound < 9 ** (n * n + 1) * 2 ** (16 * n * n), 'Paid ternary height')
    for multiplier, sign, orbit in (
        (3, -1, [1]), (3, -1, [5, 7, 10]),
        (5, 1, [1, 3, 8, 4, 2]), (5, 1, [13, 33, 83, 208, 104, 52, 26]),
    ):
        for x, y in zip(orbit, orbit[1:] + orbit[:1]):
            require(((multiplier * x + sign) // 2 if x % 2 else x // 2) == y, 'Literal control cycle')


def native_case(name, n, bottom=None, flag=False, tight_failure=False):
    anchor, u = setup(name, n)
    a = matrix(u, n)
    m = 2 * n - 1 if bottom is None else bottom
    b = restrict(a, range(m))
    k, gram, delta2 = saturated_kernel(b, n)
    r = m - n
    allowance = 9 ** (n * n + 1) * 2 ** (16 * n * n)
    require(max(abs(int(x)) for x in k.entries()) <= allowance, 'Finite paid span')
    least, upper2 = minimum_data(gram)
    if tight_failure:
        shortest2 = min(int(gram[i, i]) for i in range(r))
        require(delta2 > shortest2 ** r * 2 ** (2 * n * r), 'Tight balance counterexample')
    if flag:
        require((n + 1) * upper2 <= allowance ** 2, 'Paid bottom with lifting margin')
        previous = covol_squared(a)
        for width in range(2 * n - 2, m - 1, -1):
            following = covol_squared(restrict(a, range(width)))
            require((n + 1) * previous <= allowance ** 2 * following, 'Paid flag quotient')
            previous = following
    if bottom is None:
        require(upper2 <= allowance ** 2, 'Finite Euclidean Minkowski bound')
        if name == 'TM' and n == 12:
            require(delta2 > allowance ** 2, 'Covolume-alone price exceeds allowance')
        btop = restrict(a, range(2 * n - 2))
        h = divisor(btop) // divisor(a)
        expected = {('TM', 6): 70, ('TM', 12): 258, ('TM', 18): 596,
                    ('P10', 18): 602, ('TM', 24): 1072, ('TM', 32): 1910}
        if (name, n) in expected:
            require(h == 3 ** expected[name, n], 'Retained exact top index')
            require((a * a.transpose()).det() <= 4 * (btop * btop.transpose()).det(), 'Real factor at most two')
    print(json.dumps(dict(word=name, n=n, M=anchor, columns=m,
                          covol_bits=round(math.log2(delta2) / 2, 6),
                          minimum_lower_bits=round(log2_fraction(least) / 2, 6),
                          minkowski_upper_bits=round(log2_fraction(upper2) / 2, 6),
                          span_sup_bits=round(math.log2(max(abs(int(x)) for x in k.entries())), 6))), flush=True)


def shifted_generators(n):
    _, u = setup('TM', n)
    m = 2 * n - 1
    first = second = None
    def primitive(v):
        g = math.gcd(*v)
        return [x // g for x in v]
    def shifts(v, width):
        return [[0] * j + v + [0] * (width - len(v) - j) for j in range(width - len(v) + 1)]
    for width in range(1, m + 1):
        a = matrix(u, n, range(2, 2 + width), range(2 + width - 2 * n, n + 1))
        dimension = width - a.rank()
        if dimension and first is None:
            ns, _ = a.nullspace()
            first = primitive([int(ns[i, 0]) for i in range(width)])
        elif first is not None and second is None and dimension > len(shifts(first, width)):
            ns, nullity = a.nullspace()
            vectors = [primitive([int(ns[i, j]) for i in range(width)]) for j in range(nullity)]
            reduced = flint.fmpz_mat(vectors).lll()
            span = shifts(first, width)
            rank = flint.fmpz_mat(span).rank()
            candidates = [primitive([int(reduced[i, j]) for j in range(width)]) for i in range(reduced.nrows())]
            candidates = [v for v in candidates if flint.fmpz_mat(span + [v]).rank() > rank]
            require(bool(candidates), 'Second independent generator')
            second = min(candidates, key=lambda v: max(abs(x) for x in v))
    require(first is not None and second is not None, 'Both generators found')
    k = flint.fmpz_mat(shifts(first, m) + shifts(second, m))
    require(k.rank() == n - 1 and not any((k * matrix(u, n).transpose()).entries()), 'Shifted generators span')
    allowance = 9 ** (n * n + 1) * 2 ** (16 * n * n)
    if n == 12:
        require(max(abs(x) for x in first) > allowance, 'First primitive generator is unpaid')



def sampled_minors_and_flag():
    for name, n, expected in [('TM', 12, (78, 27)), ('P10', 9, (96, 47)), ('TM', 18, (60, 14))]:
        _, u = setup(name, n)
        columns = list(range(2, 2 * n + 1))
        rng = random.Random(1)
        sets = [columns[:n], columns[-n:], columns[n // 2:n // 2 + n]]
        sets += [sorted(rng.sample(columns, n)) for _ in range(150)]
        exact_two = exact_three = 0
        for cols in sets:
            det = int(matrix(u, n, cols).det())
            if not det:
                continue
            low = sum(u[i - cols[i - 1]] for i in range(1, n + 1))
            high = sum(u[i - cols[n - i]] for i in range(1, n + 1))
            e2 = valuation(det, 2) - 3 * low
            e3 = valuation(det, 3) - 2 * n * max(u.values()) + 2 * high
            require(e2 >= 0 and e3 >= 0, 'Sampled tropical inequalities')
            exact_two += e2 == 0
            exact_three += e3 == 0
        require((exact_two, exact_three) == expected, 'Retained deterministic minor counts')
    _, u = setup('TM', 18)
    removed = [22, 21, 20, 23, 19, 18, 17, 16, 15, 24, 14, 25, 13, 26, 12, 11]
    kept = [k for k in range(2, 37) if k not in removed]
    require(len(kept) == 19, 'Rank-one flag support')
    delta2 = covol_squared(matrix(u, 18, kept))
    allowance = 9 ** (18 * 18 + 1) * 2 ** (16 * 18 * 18)
    require(delta2 > allowance ** 2, 'Explicit flag rank-one tail is unpaid')


def main():
    args = evidence_parser(__doc__).parse_args()
    checker = Checker()
    sampled_minors_and_flag()
    checker.check('deterministic minor samples and explicit expensive flag', True)
    small_windows()
    checker.check('all strict small windows, sparse valuations and exact native counterexamples', True)
    constant_spans()
    checker.check('constant-window full spans and sign/multiplier controls', True)
    for n in (6, 12):
        shifted_generators(n)
    checker.check('finite shifted-generator spans and n12 price failure', True)
    full = [('TM', 6), ('TM', 12), ('P10', 9)]
    if not args.quick:
        full += [('TM', 18), ('TM', 24), ('TM', 32), ('P10', 18), ('P10', 24)]
    for name, n in full:
        native_case(name, n)
    checker.check('declared full native spans, covolume prices and top quotient splits', True)
    strata = [('TM', 12, 20), ('TM', 18, 30)]
    if not args.quick:
        strata += [('TM', 24, 40), ('TM', 32, 53), ('P10', 18, 30), ('P10', 24, 40)]
    for name, n, width in strata:
        native_case(name, n, bottom=width, flag=True)
    controls = [('p0', 12, 20)] if args.quick else [
        ('p0', 12, 20), ('p0', 18, 30), ('p0', 24, 40), ('p1', 18, 30),
        ('p01', 18, 30), ('p0011', 18, 30), ('r11', 18, 30), ('r29', 18, 30),
    ]
    for name, n, width in controls:
        native_case(name, n, bottom=width, tight_failure=name in ('p0', 'p1'))
    checker.check('declared stopping strata, flag lifting margins and balance controls', True)
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
