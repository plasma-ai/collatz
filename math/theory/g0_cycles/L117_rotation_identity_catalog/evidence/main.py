#!/usr/bin/env python3
"""Evidence for L117 (rotation identity catalog).

What this checks
----------------
1. Integer cycles: the trivial positive T-cycle (gap vector (2)) and
   the three negative-side integer T-cycles through -1, -5, -17
   (D < 0). Full catalog: (R1) integer and mod-D forms with the
   whole-loop consistency 3^K 2^{-n} == 1 (mod D), divisibility
   propagation (D | rho^(j) for every j at once), (R2) product
   identity, (R3) polynomial form, (R4) symmetric relation, (R6)
   scaling; (R5) on the positive side, via certified rational
   enclosures of ln 2 and ln 3 (atanh series with exact tail bounds).
2. Word-universality: seeded random cyclic gap vectors on both sign
   sides of D -- the same identities for the forced rational solution
   of every word; (R5) whenever D > 0 (all odd elements positive).
3. Profile-blindness witness: a tower-shaped word (a long unit-gap
   run) whose solution ascends monotonically through > 7 orders of
   magnitude while the whole catalog holds.

Exact arithmetic only (int / fractions.Fraction; no floats in any
check). Deterministic (seeded). Exit 0 iff all checks pass.

Runtime: < 1 s (--quick, 60 random words; default = 500 words).
"""

import random
import sys
from fractions import Fraction

from tools import Checker, evidence_parser

# certified enclosure precision: series tails below 2^-PREC
PREC = 160


def atanh_enclosure(x, terms):
    """Certified [lo, hi] for atanh(x), 0 < x < 1 rational: partial
    sum plus the exact geometric tail bound
    x^(2m+1) / ((2m+1)(1-x^2))."""
    x = Fraction(x)
    partial = Fraction(0)
    for i in range(terms):
        partial += x ** (2 * i + 1) / (2 * i + 1)
    tail = x ** (2 * terms + 1) / ((2 * terms + 1) * (1 - x * x))
    return partial, partial + tail


# ln 2 = 2 atanh(1/3), ln 3 = 2 atanh(1/2); enough terms for 2^-PREC
LN2_LO, LN2_HI = (2 * v for v in atanh_enclosure(Fraction(1, 3), PREC))
LN3_LO, LN3_HI = (2 * v for v in atanh_enclosure(Fraction(1, 2), PREC))


def lambda_enclosure(n, k):
    """Certified [lo, hi] for Lambda = n ln 2 - k ln 3 (n, k > 0)."""
    return n * LN2_LO - k * LN3_HI, n * LN2_HI - k * LN3_LO


def rho_of_gaps(gaps):
    """rho^(1) = sum_i 3^(K-i) 2^(G_(i-1)) of the gap vector."""
    total, big_g = 0, 0
    k = len(gaps)
    for i, gap in enumerate(gaps):
        total += 3 ** (k - 1 - i) * 2 ** big_g
        big_g += gap
    return total


def rotations_of_gaps(gaps):
    """All K rotation values rho^(j), each computed independently
    from its rotated gap vector (no use of (R1))."""
    return [rho_of_gaps(gaps[j:] + gaps[:j]) for j in range(len(gaps))]


def elementary_symmetric(values):
    """e_0..e_K of the sequence, exact (Fractions or ints)."""
    coefficients = [Fraction(1)]
    for value in values:
        coefficients.append(Fraction(0))
        for t in range(len(coefficients) - 1, 0, -1):
            coefficients[t] += coefficients[t - 1] * value
    return coefficients


def catalog_holds(gaps):
    """(R1)-(R4), (R6) for the forced solution of the gap vector;
    (R5) too when D > 0. Returns (ok, detail)."""
    k, n = len(gaps), sum(gaps)
    d = 2 ** n - 3 ** k
    if d == 0:
        return True, 'degenerate rung skipped'
    rho = rotations_of_gaps(gaps)
    y = [Fraction(r, d) for r in rho]
    # (R1) integer form, all j cyclically
    if any(2 ** gaps[j] * rho[(j + 1) % k] != 3 * rho[j] + d
           for j in range(k)):
        return False, '(R1) integer form fails'
    # (R1) mod-D multiplicative form and whole-loop consistency
    modulus = abs(d)
    if modulus > 1:
        for j in range(k):
            lhs = rho[(j + 1) % k] % modulus
            rhs = 3 * pow(2, -gaps[j], modulus) * rho[j] % modulus
            if lhs != rhs:
                return False, '(R1) mod-D form fails'
        if 3 ** k * pow(2, -n, modulus) % modulus != 1 % modulus:
            return False, '(R1) whole-loop consistency fails'
    # (R1) divisibility propagation: all-or-nothing across the orbit
    divisible = [r % d == 0 for r in rho]
    if any(divisible) and not all(divisible):
        return False, '(R1) divisibility propagation fails'
    # (R2) product identity
    lhs = 1
    for r in rho:
        lhs *= 3 * r + d
    rhs = 2 ** n
    for r in rho:
        rhs *= r
    if lhs != rhs:
        return False, '(R2) fails'
    # (R3) polynomial form 3^K P(-1/3) = 2^n P(0)
    p_third = Fraction(1)
    p_zero = Fraction(1)
    for value in y:
        p_third *= Fraction(-1, 3) - value
        p_zero *= -value
    if 3 ** k * p_third != 2 ** n * p_zero:
        return False, '(R3) fails'
    # (R4) symmetric relation sum 3^t e_t = D e_K
    e = elementary_symmetric(y)
    if sum(3 ** t * e[t] for t in range(k)) != d * e[k]:
        return False, '(R4) fails'
    # (R6) scaling e_t(rho) = D^t e_t(y)
    e_rho = elementary_symmetric(rho)
    if any(e_rho[t] != d ** t * e[t] for t in range(k + 1)):
        return False, '(R6) fails'
    # (R5) two-sided margin link, positive side only
    if d > 0:
        p_1 = sum(Fraction(1) / value for value in y)
        p_2 = sum(Fraction(1) / value ** 2 for value in y)
        if e[k] != 0 and p_1 != e[k - 1] / e[k]:
            return False, '(R5) Newton ratio p_1 = e_(K-1)/e_K fails'
        lam_lo, lam_hi = lambda_enclosure(n, k)
        if not (p_1 / 3 - p_2 / 18 <= lam_lo and lam_hi <= p_1 / 3):
            return False, '(R5) two-sided bound fails'
        if not (3 * lam_lo - p_1 >= -(p_1 ** 2) / 6
                and 3 * lam_hi - p_1 <= p_1 ** 2 / 6):
            return False, '(R5) coefficient-ratio corollary fails'
    return True, ''


def main():
    parser = evidence_parser('Verify the L117 rotation identity '
                             'catalog in exact arithmetic.')
    arguments = parser.parse_args()
    checker = Checker()

    # 1. integer cycles: trivial positive + the three negative-side
    integer_cycles = {
        'trivial cycle (y = 1)': ((2,), 1),
        'negative cousin (y = -1)': ((1,), -1),
        'negative cousin (y = -5)': ((1, 2), -5),
        'negative cousin (y = -17)': ((1, 1, 1, 2, 1, 1, 4), -17),
    }
    for label, (gaps, start) in integer_cycles.items():
        k, n = len(gaps), sum(gaps)
        d = 2 ** n - 3 ** k
        rho = rotations_of_gaps(gaps)
        checker.check(f'{label}: integer solution y_1 = {start}',
                      Fraction(rho[0], d) == start)
        checker.check(f'{label}: D | rho^(j) for every j',
                      all(r % d == 0 for r in rho))
        ok, detail = catalog_holds(gaps)
        checker.check(f'{label}: full catalog', ok, detail)
    checker.check('sign uniformity: cousins sit on the D < 0 side',
                  all(2 ** sum(g) - 3 ** len(g) < 0
                      for g, _ in list(integer_cycles.values())[1:]))

    # 2. word-universality on seeded random gap vectors
    count = 60 if arguments.quick else 500
    rng = random.Random(20260723)
    tested = positive_side = 0
    all_ok = True
    for _ in range(count):
        k = rng.randint(1, 10)
        gaps = [rng.randint(1, 5) for _ in range(k)]
        if 2 ** sum(gaps) == 3 ** k:
            continue
        ok, detail = catalog_holds(gaps)
        if not ok:
            checker.check(f'random word {tuple(gaps)}', False, detail)
            all_ok = False
        tested += 1
        if 2 ** sum(gaps) > 3 ** k:
            positive_side += 1
    checker.check(f'random words: catalog on {tested} words '
                  f'({positive_side} with D > 0, R5 included)',
                  all_ok and positive_side > 0
                  and positive_side < tested)

    # 3. profile-blindness witness: tower-shaped word
    tower = [1] * 45 + [16, 15]
    k, n = len(tower), sum(tower)
    d = 2 ** n - 3 ** k
    checker.check('tower word: positive side (D > 0)', d > 0)
    y = [Fraction(r, d) for r in rotations_of_gaps(tower)]
    run = y[:46]  # solutions along the unit-gap run
    checker.check('tower word: minima ascend monotonically along '
                  'the run', all(a < b for a, b in zip(run, run[1:])))
    checker.check('tower word: ascent spans > 7 orders of magnitude',
                  max(run) / min(run) > 10 ** 7)
    ok, detail = catalog_holds(tower)
    checker.check('tower word: full catalog (profile blindness)',
                  ok, detail)

    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
