"""Exact same-source lane arithmetic; all imports resolve from this tree."""

import importlib.util
from math import gcd
from pathlib import Path

from flint import fmpz_poly, nmod_poly

SHARED = Path(__file__).resolve().parents[3]
SOURCE = SHARED / 'paired_anchors/evidence/util/arithmetic.py'
SPEC = importlib.util.spec_from_file_location('paired_anchor_arithmetic', SOURCE)
if SPEC is None or SPEC.loader is None:
    raise ImportError(str(SOURCE))
A = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(A)
X = fmpz_poly([0, 1])


def lane(n, m, i, j, first, second):
    """Build the literal source, including its closing label and allowed cut."""
    p, q = len(first), len(second)
    base = A.balanced(n, m)
    A.require(gcd(n, m) == gcd(p, q) == 1, 'coprime structural periods')
    A.require(0 < i < n and 0 < j < n and i != j, 'distinct nonzero lanes')
    A.require(base[i] == base[j] == 2, 'stable lane phases')
    A.require(set(first + second) <= {0, 1}, 'binary lane entries')
    A.require(A.primitive(first) and A.primitive(second), 'full lane periods')
    eps = base * (p*q)
    powers = [0] * len(eps)
    for b in range(p*q):
        powers[n*b+i] = first[b % p]
        powers[n*b+j] = second[b % q]
    f = [2**v for v in powers]
    word = [e + powers[(k+1) % len(eps)] - powers[k]
            for k, e in enumerate(eps)]
    A.require(1 <= min(word) and max(word) <= 3, 'positive literal labels')
    A.require(A.normalize(word) == (word, eps, f), 'actual normalized entry')
    A.require(A.stabilize(f, eps)[0] == f, 'stable power entry')
    # A period has length divisible by n because m/n is reduced.
    for d in range(1, p*q):
        if p*q % d == 0:
            A.require(any(powers[k] != powers[(k+n*d) % len(eps)]
                          for k in range(len(eps))), 'no proper block period')
    return word, eps, f


def source_summary(word):
    """Transport every phase, using constant storage even for large sources."""
    d = 2**sum(word) - 3**len(word)
    s, numerator = 0, 0
    for e in word:
        numerator = 3*numerator + 2**s
        s += e
    start, least, largest = numerator, numerator, numerator
    for e in word:
        numerator, remainder = divmod(3*numerator+d, 2**e)
        A.require(remainder == 0, 'exact unit numerator transport')
        least, largest = min(least, numerator), max(largest, numerator)
    A.require(numerator == start and d > 0, 'positive closed source')
    return d, start, least, largest


def denominator_factors(n, m, p, q):
    a, b = 3**n, 2**m
    d = b**(p*q) - a**(p*q)
    dp, dq, d1 = b**p-a**p, b**q-a**q, b-a
    s, rem = divmod(dp*dq, d1)
    A.require(rem == 0 and d % s == 0, 'integral denominator factorization')
    return d, d//s, s


def factors(n, m, p, q, f, eps):
    k, total = len(eps), sum(eps)
    f0 = X**k-2**total
    numerator = f0*(X**n-2**m)
    denominator = (X**(n*p)-2**(m*p))*(X**(n*q)-2**(m*q))
    h, rem = divmod(numerator, denominator)
    polynomial = A.polynomial(f, eps)
    A.require(rem == 0 and f0 % h == polynomial % h == 0, 'exact cyclic factor')
    return h, polynomial//h


def evaluate(values, eps, point, modulus):
    result, s = 0, 0
    for v, e in zip(values, eps):
        result = (point*result + v*pow(2, s, modulus)) % modulus
        s += e
    return result


def modular_polynomial(values, eps, prime):
    s, coefficients = 0, []
    for v, e in zip(values, eps):
        coefficients.append(v*pow(2, s, prime) % prime)
        s += e
    return nmod_poly(coefficients[::-1], prime)


def geom(a, b, length, modulus):
    result = 0
    for j in range(length):
        result = (a*result + pow(b, j, modulus)) % modulus
    return result


def lifted_log(unit, target, t):
    ell = 0
    for j in range(t):
        modulus = 5**(j+2)
        choices = [ell+d*5**j for d in range(5)
                   if pow(unit, ell+d*5**j, modulus) == target % modulus]
        A.require(len(choices) == 1, 'unique principal-unit logarithm digit')
        ell = choices[0]
    return ell


def family(t, n=17, m=27, i=1, j=15):
    p, q, modulus = 7, 3*5**t, 5**(t+1)
    eps = A.balanced(n, m)
    prefixes = A.ALGEBRA.prefixes(eps)
    a, b = pow(-3, n, modulus), pow(2, m, modulus)
    r = b*pow(a, -1, modulus) % modulus
    gp = geom(a, b, p, modulus)
    p0 = evaluate([1]*n, eps, -3, modulus)
    ci = pow(2, prefixes[i], modulus)*pow(-3, n-1-i, modulus) % modulus
    cj = pow(2, prefixes[j], modulus)*pow(-3, n-1-j, modulus) % modulus
    target = -p0*pow(ci, -1, 5) % 5
    locations = {0: (0, 1), 1: (6,), 2: (4, 6), 3: (1, 3), 4: (5,)}[target]
    first = [int(k in locations) for k in range(p)]
    up = sum(first[k]*pow(b, k, modulus)*pow(a, p-1-k, modulus)
             for k in range(p)) % modulus
    eta = -2*(p0*gp+ci*up)*pow(cj*gp*(1-r), -1, modulus) % modulus
    A.require(eta % 5 == 0, 'principal-unit target')
    ell = lifted_log(-r % modulus, (1-eta) % modulus, t)
    if ell % 2 == 0:
        ell += 5**t
    A.require(0 < ell < q and ell % 2 == 1, 'opposite-parity marks')
    second = [int(k in (0, ell)) for k in range(q)]
    word, eps, f = lane(n, m, i, j, first, second)
    return word, eps, f, ell
