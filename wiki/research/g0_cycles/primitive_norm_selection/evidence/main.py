"""Check exact masking diagnostics and retained primitive norm witnesses.

Exact integers, fractions and python-flint resultants. Full coverage checks
1525 characteristic coefficient cases, 41 coprime-total factorization cases,
two primitive rational words, a retained original-order identity, and seven
signed/multiplier controls. Uses no discovery search or private paths. Run
from the repository root with uv run --no-sync python followed by this path.
Expected runtime is a few seconds. The universal arguments are in the owning
research page; these checks do not prove the uniform integer selector.
"""

import json
from fractions import Fraction
from math import comb, gcd
from pathlib import Path

from flint import fmpq, fmpq_poly

from tools import Checker, evidence_parser


ROOT = Path(__file__).resolve().parent
CHECKER = Checker(quiet=True)
ASSETS = json.loads((ROOT / 'assets' / 'witnesses.json').read_text())


def require(condition, label):
    if not CHECKER.check(str(label), bool(condition)):
        raise ValueError(label)


def prime_divisors(n):
    result = []
    p = 2
    while p * p <= n:
        if n % p == 0:
            result.append(p)
            while n % p == 0:
                n //= p
        p += 1
    if n > 1:
        result.append(n)
    return result


def oddpart(n):
    n = abs(int(n))
    if not n:
        return 0
    return n // (n & -n)


def data(word, multiplier=3):
    k = len(word)
    a = sum(word)
    prefix = 0
    rho = 0
    for j, exponent in enumerate(word):
        rho += multiplier ** (k - 1 - j) * 2**prefix
        prefix += exponent
    return rho, 2**a - multiplier**k


def dyadic(value):
    denominator = Fraction(str(value)).denominator
    return denominator & (denominator - 1) == 0


def masking_checks():
    cases = 0
    positives = 0
    for k in range(1, 46):
        for a in range(k, 2 * k + 5):
            delta = 2**a - 3**k
            if delta <= 0:
                continue
            for q in range(1, 100, 2):
                if gcd(q, 6) != 1 or delta % q:
                    continue
                predicted = k % q == 0 and all(
                    (delta // q) % p == 0 for p in prime_divisors(q)
                )
                coefficients = [
                    Fraction(comb(k, j) * 3 ** (k - j) * delta ** (j - 1), q**j)
                    for j in range(1, k + 1)
                ]
                actual = all(c.denominator == 1 for c in coefficients)
                require(predicted == actual, ('characteristic polynomial', k, a, q))
                cases += 1
                positives += actual
    require((cases, positives) == (1525, 641), 'complete declared coefficient domain')
    return {'cases': cases, 'integral_cases': positives}


def primitive_cycle():
    forcing, start = 5, 187
    value = start
    values, word = [], []
    while value not in values:
        require(len(values) < 128, 'bounded literal fixture return')
        values.append(value)
        numerator = 3 * value + forcing
        exponent = (numerator & -numerator).bit_length() - 1
        word.append(exponent)
        value = numerator >> exponent
    require(value == start, 'literal first return')
    require(len(set(values)) == len(values), 'least period by distinct states')
    rho, delta = data(word)
    k, a = len(word), sum(word)
    g = gcd(rho, delta)
    require((k, a, delta, g) == (17, 27, 5077565, 1015513), 'exact cell')
    require(forcing * rho == start * delta, 'full numerator identity')
    require(delta // g == forcing and min(values) > 3 * forcing, 'primitive rational fixture')
    require(k % forcing != 0, 'outside integral divided-inverse mechanism')
    return {'forcing': forcing, 'values': values, 'word': word, 'K': k, 'A': a,
            'Delta': delta, 'rho': rho, 'G': g, 'q': delta // g}


def retained_identity(fixture):
    identity = ASSETS['original_order_identity']
    z = fmpq_poly([0, 1])
    k, a = fixture['K'], fixture['A']
    modulus = z**k - 2**a
    y, h, correction = (
        fmpq_poly([fmpq(c) for c in identity[key]])
        for key in ('y_z', 'h_z', 'g_z')
    )
    pword, prefix = fmpq_poly([]), 0
    for j, exponent in enumerate(fixture['word']):
        pword += 2**prefix * z**(k - 1 - j)
        prefix += exponent
    require(all(dyadic(c) for poly in (y, h, correction) for c in poly),
            'retained coefficients lie in the original dyadic order')
    require((y - h * pword - (z - 3) * correction) % modulus == 0,
            'retained literal hP plus beta g identity')
    norm = modulus.resultant(y)
    require(norm == fmpq(identity['norm']) == fixture['G'],
            'retained original-order exact norm')
    require(0 < oddpart(norm.p) < fixture['Delta'], 'strict rational certificate')
    r = pow(a, -1, k)
    s = (a * r - 1) // k
    alpha = z**r / 2**s
    require((alpha**k - 2) % modulus == 0, 'original-order alpha relation')
    require((alpha**a - z) % modulus == 0, 'inverse coordinate relation')


def cyclotomic_five(fixture):
    """The uniform coprime-cell q=5 repair, not an integer-cycle exclusion."""
    alpha = fmpq_poly([0, 1])
    cases = 0
    witness = None
    for k in range(1, 36, 2):
        f = alpha**k - 2
        pi = alpha**2 + 1
        s = sum(((-1)**j * alpha**(2*j) for j in range(k)), fmpq_poly([])) % f
        require((pi * s - 5) % f == 0, 'cyclotomic inverse numerator')
        require(f.resultant(pi) == 5, 'cyclotomic factor norm')
        for a in range(k, 2*k + 5):
            delta = 2**a - 3**k
            if gcd(k, a) != 1 or delta <= 0 or delta % 5:
                continue
            beta = (alpha**a - 3) % f
            gamma = beta * s / 5 % f
            require(all(Fraction(str(c)).denominator == 1 for c in gamma.coeffs()),
                    'integer cyclotomic quotient')
            require((pi * gamma - beta) % f == 0, 'literal beta factorization')
            require(abs(f.resultant(gamma)) == delta // 5, 'uniform quotient norm')
            cases += 1
            if (k, a) == (fixture['K'], fixture['A']):
                b, g = 948649, fixture['G']
                require(sum(int(c) * pow(b, j, g) for j, c in enumerate(gamma.coeffs())) % g == 0,
                        'primitive fixture quotient lies in original ideal')
                witness = {'gamma_alpha': [str(c) for c in gamma.coeffs()],
                           'pi_alpha': ['1', '0', '1'], 'norm_gamma': str(f.resultant(gamma))}
    require(witness == ASSETS['cyclotomic_fixture'], 'retained cyclotomic fixture')
    require(cases == 41, 'complete declared coprime-total domain')
    return {'cases': cases, 'fixture': witness}


def false_uniform_extension():
    word = [1, 2, 2, 1, 2, 1, 2, 1, 2, 1, 2, 2, 1, 2, 1, 2, 2]
    rho, delta = data(word)
    rotations = [data(word[j:] + word[:j])[0] for j in range(len(word))]
    require((rho, delta, gcd(rho, delta)) == (596624255, 5077565, 5),
            'uniform cyclotomic-quotient counterexample')
    require(len(set(rotations)) == len(word), 'counterexample least period')
    require(min(rotations) > 3 * delta, 'counterexample positive minimum')
    gamma_norm = delta // 5
    require(gamma_norm % 5 != 0, 'gamma cannot be in the ideal by index divisibility')
    alpha = fmpq_poly([0, 1])
    f = alpha**17 - 2
    pi = alpha**2 + 1
    require(f.resultant(pi) == 5, 'complementary norm-five repair')
    require((2**27 - 3**17) % 5 == 0 and rho % 5 == 0,
            'beta and P vanish in the norm-five quotient')
    return {'word': word, 'rho': rho, 'Delta': delta, 'G': 5,
            'minimum': str(Fraction(min(rotations), delta)),
            'failed_gamma_odd_norm': gamma_norm, 'repair_pi_odd_norm': 5}


def control_cycles():
    result = []
    for multiplier, forcing, start in [(3, 1, -1), (3, 1, -5), (3, 1, -17),
                                       (3, -1, 5), (3, -1, 17),
                                       (5, 1, 13), (5, 1, 17)]:
        values, word, value = [], [], start
        while value not in values:
            require(len(values) < 128, 'bounded literal control return')
            values.append(value)
            numerator = multiplier * value + forcing
            require(numerator != 0, 'control numerator nonzero')
            exponent = (numerator & -numerator).bit_length() - 1
            word.append(exponent)
            value = numerator >> exponent
        require(value == start, 'control exact return')
        rho, delta = data(word, multiplier)
        require(forcing * rho == start * delta, 'control full signed closure')
        require(gcd(rho, abs(delta)) == abs(delta), 'control full ideal retained')
        result.append({'multiplier': multiplier, 'forcing': forcing, 'start': start,
                       'values': values, 'word': word, 'Delta': delta})
    return result


def main():
    evidence_parser(__doc__.splitlines()[0], quick=False).parse_args()
    masking = masking_checks()
    fixture = primitive_cycle()
    require(fixture == ASSETS['primitive_fixture'], 'retained primitive orbit and word')
    retained_identity(fixture)
    cyclotomic = cyclotomic_five(fixture)
    require(false_uniform_extension() == ASSETS['false_uniform_extension'],
            'retained failed uniform quotient and complementary repair')
    require(control_cycles() == ASSETS['controls'], 'all seven retained literal controls')
    print(f"Coverage: {masking['cases']} coefficient cases; "
          f"{cyclotomic['cases']} coprime-total cases; "
          "two primitive rational fixtures; original-order identity; seven controls.")
    return CHECKER.finish()


if __name__ == '__main__':
    raise SystemExit(main())
