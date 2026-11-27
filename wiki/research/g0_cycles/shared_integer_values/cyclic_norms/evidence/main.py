"""Exact evidence for cyclic norm certificates and their failed variants.

Checks retained words, consecutive-degree pencil contents, neutral zero and
wrong-root witnesses, cyclic valuation surplus, coefficient-size failures,
literal controls, and finite support for the open strict bound. The full run
also checks 210 retained small-denominator sources, 500 deterministic samples,
and all 1061 specified short primitive words at nine primes. Arithmetic uses
integers, fractions and SymPy (repository dependencies), with no float decisions.
Run from the repository root with uv run --no-sync python <this path>.
Expected runtime: a few minutes. --quick omits only the three finite sweeps.
No files are written. Finite support does not prove the uniform supplier,
and these author checks provide no independent verification tier.
"""

import json
import random
from fractions import Fraction
from math import gcd
from pathlib import Path

import sympy as sp
from util import matching
from util.algebra import (
    X,
    consecutive_pencils,
    content,
    cyclic_data,
    discrepancy,
    finite_words,
    multiplication_matrix,
    neutral_norms,
    numerator,
    oddpart,
    pencil,
    prefixes,
    primitive,
    require,
    source,
    valuation,
)

from tools import Checker, evidence_parser

ASSETS = Path(__file__).resolve().parent / 'assets'
FIXTURES = json.loads((ASSETS / 'witnesses.json').read_text())


def principal_sources():
    for row in FIXTURES['principal']:
        word = row['word']
        denominator, values, _, _, common = cyclic_data(word)
        require(primitive(word) and min(word) >= 1 and min(values) > 1, 'source domain')
        require(denominator == row['D'], 'specified denominator')
        require(numerator(word) == row['N'], 'specified numerator')
        require(common == row['cyclic_gcd'], 'specified cyclic gcd')
        require(common < denominator, 'finite strict bound')
        families = consecutive_pencils(word)
        contents = [content(family) for family in families]
        require(contents == row['contents'], 'specified pencil contents')
        require(gcd(*contents) == gcd(denominator, int(numerator(word))), 'joint content')
        require([abs(family[-1]) for family in families] == [denominator, 3 * denominator],
                'leading coefficients')
        least_odd = min(oddpart(value) for family in families for value in family[:-1]
                        if value)
        require(least_odd == row['minimum_nonleading_odd'], 'coefficient-size witness')


def norm_separations():
    word = FIXTURES['surplus_word']
    denominator, values, polynomials, norms, common = cyclic_data(word)
    require(primitive(word) and min(values) == Fraction(143, 125), 'surplus domain')
    require(denominator == 7427673125 and numerator(word) == 8497258055, 'surplus source')
    require(gcd(denominator, int(numerator(word))) == 59421385, 'source gcd')
    require(common == 297106925, 'cyclic gcd has extra factor five')
    require([valuation(v, 5) for v in (denominator, numerator(word), common)] == [4, 1, 2],
            'prime-power surplus')
    simple_only = []
    added = sp.Poly(X**20 - 3 * 2**33, X, modulus=5)
    for j, polynomial in enumerate(polynomials):
        reduced = sp.Poly(polynomial.as_expr(), X, modulus=5)
        if polynomial.diff().eval(3) % 5 and sp.gcd(added, reduced).monic() == sp.Poly(X - 3, X, modulus=5):
            simple_only.append(j)
            require(valuation(norms[j], 5) == 2, 'simple-phase norm valuation')
        derivative = polynomial.diff().eval(3)
        next_derivative = polynomials[(j + 1) % len(word)].diff().eval(3)
        require((2**word[j] * next_derivative - 3 * derivative - 3**18) % 5 == 0,
                'literal derivative forcing')
    require(simple_only == [0, 2, 3, 8, 10, 15, 16], 'simple-only phases')
    physical = [125 * value for value in values]
    require(all(value.denominator == 1 for value in physical), 'offset-125 integrality')
    require(all((125 * polynomial.diff().eval(3)) % 5 == 0 for polynomial in polynomials),
            'offset removes derivative forcing modulo five')
    boundary = cyclic_data([1, 3])
    require(boundary[1] == [Fraction(5, 7), Fraction(11, 7)], 'boundary source')
    require(boundary[3] == [7, 35] and boundary[4] == boundary[0] == 7, 'boundary failure')
    word8 = [3, 2, 1, 2, 2, 1, 1, 1]
    require(neutral_norms(word8) == [1631, 69808240], 'single norm uses a wrong root')
    require(gcd(int(numerator(word8)), 1631) == 1, 'wrong-root source not integral')
    word22 = FIXTURES['principal'][-1]['word']
    h = sp.Poly(discrepancy(word22).as_expr(), X, modulus=7)
    require(gcd(*neutral_norms(word22)) == 7, 'paired norms have unrelated common prime')
    require(h.eval(5) % 7 == 6, 'actual simultaneous root is not a zero')
    require(sp.gcd(h, sp.Poly(X**22 - 2, X, modulus=7)).monic()
            == sp.Poly(X - 2, X, modulus=7), 'first unrelated root')
    require(sp.gcd(h, sp.Poly(X**35 - 3, X, modulus=7)).monic()
            == sp.Poly(X**4 + 5*X**3 + 4*X**2 + 6*X + 2, X, modulus=7),
            'second unrelated root')
    require(neutral_norms([3, 6, -4]) == [130705, 128255725], 'transversal counterexample')
    require(source([3, 6, -4])[1] == [Fraction(109), Fraction(41), Fraction(31, 16)],
            'negative label loses all-phase integrality')
    require(source([3, 2, 0])[1] == [Fraction(13), Fraction(5), Fraction(4)],
            'zero-label two-level counterexample')


def ramified_pencils():
    small = [1, 1, 1, 4]
    h_small = discrepancy(small)
    small_a, small_b = sp.Poly(X**4 - 2, X), sp.Poly(X**7 - 3, X)
    raw = [pencil(small_a, h_small, small_b), pencil(small_b, h_small, small_a)]
    require(raw == [[-343, -588, 70, -1324, -47],
                    [20440, -10619, 53214, -9940, 44576, -15015, 3640, -47]],
            'raw coefficient-size failure')
    sparse = consecutive_pencils([1, 2, 1, 2, 3])
    require([oddpart(next(value for value in sparse[0] if value)), oddpart(sparse[1][0])]
            == [35, 265], 'sparse certificate has a foreign prime')
    word = [1, 2, 2, 2, 1] + [2] * 18
    h = discrepancy(word)
    first, second = sp.Poly(X**23 - 2, X), sp.Poly(X**44 - 3, X)
    require([content(pencil(first, h, second)), content(pencil(second, h, first))]
            == [11, 121], 'coprime-count separate pencil overcount')
    word = FIXTURES['principal'][4]['word']
    total, k = sum(word), len(word)
    base3_poly = sp.Poly(sum(3**(k-1-j) * X**s for j, s in enumerate(prefixes(word)[:-1])), X)
    family = pencil(sp.Poly(X**total - 3**k, X), base3_poly, sp.Poly(X - 2, X))
    require(content(family) == 25, 'shared ramification survives the other base')
    require(content(consecutive_pencils(word)[0]) == 25, 'first base also overcounts')


def neutral_zero():
    word = FIXTURES['principal'][3]['word']
    raised = {0, 1, 4, 7, 8}
    require(word == sum(([3, 1, 1] if j in raised else [2, 2, 1] for j in range(12)), []),
            'specified primitive block word')
    coefficients = [sp.Poly(0, X) for _ in range(3)]
    terms = []
    for j, total in enumerate(prefixes(word)[:-1]):
        height, residue = divmod(3 * total - 5 * j, 3)
        require(height >= 0 and (j - residue) % 3 == 0, 'torsion normalization')
        power = ((j - residue) // 3) % 12
        coefficients[residue] += sp.Poly(2**height * X**power, X)
        terms.append((2**height, residue, power))
    s = sp.Poly(sum(X**j for j in range(12)), X)
    b = sp.Poly(sum(X**j for j in raised), X)
    require(coefficients == [s, s + b, s], 'three reduced torsion coefficients')
    phi = sp.Poly(X**4 - X**2 + 1, X)
    require(all(poly.rem(phi).is_zero for poly in coefficients), 'vanishing twelfth sector')
    require(multiplication_matrix(3, 12, -1, terms).det(method='domain-ge') == 0, 'zero norm')
    require(next(j for j, value in enumerate(consecutive_pencils(word)[0]) if value) == 12,
            'first nonzero original-pencil coefficient')
    require(abs(multiplication_matrix(3, 12, -1, [(1, 5, 0), (-3, 0, 2)]).det(method='domain-ge'))
            == 1002826869309847855, 'full denominator determinant')
    checked = 0
    for k_total in range(2, 17):
        for e_total in range(k_total, 2 * k_total + 1):
            common = gcd(k_total, e_total)
            if common == 1:
                continue
            k, e = k_total // common, e_total // common
            u, v, divisor = map(int, sp.gcdex(e, k))
            require(divisor == 1, 'coprime reduced counts')
            matrix = multiplication_matrix(k, common, u, [(1, e, 0), (-3, 0, v)])
            require(abs(matrix.det(method='domain-ge')) == abs(2**e_total - 3**k_total),
                    'torsion determinant grid')
            checked += 1
    require(checked == 71, 'complete determinant grid')


def literal_controls():
    for row in FIXTURES['controls']:
        denominator, values, _, _, common = cyclic_data(row['word'], row['m'], row['c'])
        require(values == [Fraction(value) for value in row['values']], 'physical control values')
        require(all(value > 0 and value.denominator == 1 and value.numerator % 2 for value in values),
                'one positive odd integer cycle')
        require(common == row['cyclic_gcd'] and common % abs(denominator) == 0,
                'physical norm control survives')
    denominator, values, _, _, common = cyclic_data([1, 1, 1, 4], forcing=47)
    require(values == list(map(Fraction, (65, 121, 205, 331))) and common % denominator == 0,
            'offset-47 physical clearing')
    # A real transient has literal rows but no closed-word endpoint identity.
    current, word = 27, []
    for _ in range(10):
        value = 3 * current + 1
        exponent = valuation(value, 2)
        current = value // 2**exponent
        word.append(exponent)
    require(current != 27 and numerator(word) != 27 * (2**sum(word) - 3**len(word)),
            '27 transient cannot supply cyclic closure')
    packet = [2, 1, 1, 2, 1, 1, 2, 3]
    require(numerator(packet) == 13015 and 65 * (2**sum(packet) - 3**len(packet)) == 106015,
            'product-balanced packet does not join at 65')
    word41 = FIXTURES['small_prime_word']
    denominator, values = source(word41)
    require(min(values) > 1 and min(word41) > 0, 'small-prime source domain')
    require(denominator == 420491770248316829 and numerator(word41) == 1111593133704987772777,
            'small-prime source')
    require(gcd(denominator, int(numerator(word41))) == 19 * 29 * 17021,
            'simultaneous small-prime cancellation')


def finite_cyclic_bounds():
    words = json.loads((ASSETS / 'small_denominator_words.json').read_text())
    require(len(words) == 210 and len({tuple(word) for word in words}) == 210, 'fixture domain')
    for word in words:
        denominator, values, _, _, common = cyclic_data(word)
        require(primitive(word) and min(values) > 1 and common < denominator, 'retained finite bound')
    rng = random.Random(2522)
    checked = 0
    for _ in range(5000):
        if checked == 500:
            break
        k = rng.randrange(3, 37)
        total = (3**k).bit_length() + rng.randrange(2)
        points = (0, *sorted(rng.sample(range(1, total), k - 1)), total)
        word = [points[j + 1] - points[j] for j in range(k)]
        if not primitive(word) or min(source(word)[1]) <= 1:
            continue
        denominator, _, _, _, common = cyclic_data(word)
        require(common < denominator, 'deterministic sample bound')
        checked += 1
    require(checked == 500, 'complete deterministic sample')


def factor_cover_checks():
    factor_cache = {}

    def examine(word, prime):
        k, total = len(word), sum(word)
        key = k, total, prime
        if key not in factor_cache:
            added = sp.Poly(X**(k + 1) - 3 * pow(2, total, prime), X, modulus=prime)
            factor_cache[key] = [factor.monic() for factor, _ in added.factor_list()[1]]
        polynomials = []
        for j in range(k):
            sums = prefixes(word[j:] + word[:j])[:-1]
            polynomials.append(sp.Poly.from_list([pow(2, s, prime) for s in sums], X, modulus=prime))
        covered, degrees = set(), []
        for factor in factor_cache[key]:
            if factor.degree() == 1 and factor.eval(3) % prime == 0:
                continue
            zeros = [j for j, polynomial in enumerate(polynomials) if polynomial.rem(factor).is_zero]
            if not zeros:
                continue
            degree = factor.degree()
            gaps = [(zeros[(j+1) % len(zeros)] - zeros[j]) % k or k for j in range(len(zeros))]
            require(min(gaps) >= degree + 1 and len(zeros) <= k // (degree + 1), 'foreign zero spacing')
            covered.update(zeros)
            degrees.append(degree)
        full = len(covered) == k
        if total < 2 * k:
            require(not (full and len(degrees) <= 2), 'two-factor cover exclusion')
            require(not (full and degrees == [2, 2, 2]), 'three-quadratic cover exclusion')
        return full, degrees

    words = fields = active_large = 0
    for word in finite_words(9):
        words += 1
        for prime in (5, 7, 11, 13, 17, 19, 23, 29, 31):
            full, degrees = examine(word, prime)
            require(not full, 'finite complete-factor noncoverage')
            active_large += len(degrees) >= 3
            fields += 1
    require((words, fields) == (1061, 9549), 'complete finite factor domain')
    require(active_large >= 15, 'domain includes larger active families')
    require(examine([1, 3], 7) == (True, [1, 1]), 'two-factor boundary witness')


def main():
    args = evidence_parser(__doc__).parse_args()
    checker = Checker()
    jobs = [
        ('principal cyclic norms and complete pencil contents', principal_sources),
        ('wrong-root, prime-power and boundary counterexamples', norm_separations),
        ('single-anchor and two-base ramification failures', ramified_pencils),
        ('primitive neutral zero and torsion determinant grid', neutral_zero),
        ('signed, changed-multiplier, offset and transient controls', literal_controls),
        ('complete adaptive-zero slope modules at every phase',
         lambda: matching.adaptive_zeros(FIXTURES['principal'])),
        ('positive-height selector and Farey-parent obstruction', matching.selector_checks),
    ]
    if args.quick:
        print('REDUCED RUN: retained-source, sample and finite-factor sweeps omitted')
    else:
        jobs += [
            ('210 retained sources and 500 deterministic cyclic-bound samples', finite_cyclic_bounds),
            ('1061 primitive words and 9549 complete factor checks', factor_cover_checks),
        ]
    for name, run in jobs:
        try:
            run()
            checker.check(name, True)
        except (ValueError, ArithmeticError, OSError) as error:
            checker.check(name, False, str(error))
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
