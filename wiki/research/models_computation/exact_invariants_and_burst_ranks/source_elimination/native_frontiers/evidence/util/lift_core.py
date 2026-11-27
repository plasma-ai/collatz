"""Exact arithmetic for the prescribed two-wait source."""
import sys
from functools import lru_cache
from pathlib import Path
from fractions import Fraction

ROOT = next(p for p in Path(__file__).resolve().parents if (p/'pyproject.toml').is_file() and (p/'wiki').is_dir())
FIXED = ROOT / 'wiki/research/models_computation/exact_invariants_and_burst_ranks/source_elimination/ordinary_bank_reductions/evidence/util'
sys.path.insert(0, str(FIXED))
from fixed_input import target_parameter

N = 527 + 243 * (1 << 3940) * target_parameter()
A0, B0, K0 = 16384, -29567, 8
THETA = Fraction(512, 729)


def need(condition, message):
    if not condition:
        raise RuntimeError(message)


def val3(x):
    need(x != 0, 'valuation of zero needs an explicit separate case')
    v = 0
    while x % 3 == 0:
        x //= 3
        v += 1
    return v


@lru_cache(None)
def pow2source(k):
    return pow(2, N % (2 * 3 ** (k - 1)), 3 ** k)


@lru_cache(None)
def ymod(k):
    d = 3 ** K0
    raw = (A0 * pow2source(k + K0) + B0) % (3 ** k * d)
    need(raw % d == 0, 'ordinary fixed entry')
    return raw // d


def state_mod(state, digits):
    A, B, k = state
    d = 3 ** k
    raw = (A * pow2source(k + digits) + B) % (d * 3 ** digits)
    need(raw % d == 0, 'entire actual affine divisor')
    return raw // d


def run_length(state, digits=128):
    raw = (state_mod(state, digits) + 1) % (3 ** digits)
    need(raw != 0, 'odd run exhausted precision, not a negative conclusion')
    return val3(raw)


def step_even(state, a):
    A, B, k = state
    return A << a, B << a, k


def step_odds(state, v):
    A, B, k = state
    need(run_length(state) >= v, 'all odd letters native')
    return A << v, ((B + 3 ** k) << v) - 3 ** (k + v), k + v


def affine_sign(a, b):
    if not a:
        return (b > 0) - (b < 0)
    if a < 0:
        return -affine_sign(-a, -b)
    if b >= 0:
        return 1
    bound = -b / a
    need(N >= max(0, bound.numerator.bit_length() - bound.denominator.bit_length() + 2),
         'source exponent must certify dominance')
    return 1


def price(state):
    A, B, k = state
    d = 3 ** k
    return affine_sign(Fraction(A, d) - THETA, Fraction(B, d) + Fraction(1129, 729))


def first_roots(digits):
    """Least positive a_v, all v through digits; no all-v conclusion."""
    yy = ymod(digits)
    need(yy % 3 != 0, 'entry is a ternary unit')
    a = 1 if yy % 3 == 1 else 2
    period, power = 2, 3
    modulus = 3 ** digits
    z, g = pow(2, a, modulus) * yy % modulus, 4
    roots = []
    for v in range(1, digits + 1):
        need((z + 1) % power == 0, 'first root')
        roots.append((a, period))
        if v == digits:
            break
        newpower = power * 3
        choices = [j for j in range(3) if (z * pow(g, j, newpower) + 1) % newpower == 0]
        need(len(choices) == 1, 'unique Hensel digit')
        digit = choices[0]
        a += digit * period
        z = z * pow(g, digit, modulus) % modulus
        g = pow(g, 3, modulus)
        period *= 3
        power = newpower
    return roots


def z_lift_mod(v, av, period, k, digits):
    modulus = 3 ** (v + digits)
    raw = (pow(2, av + period * k, modulus) * ymod(v + digits) + 1) % modulus
    need(raw % (3 ** v) == 0, 'first block division before second guard')
    return ((raw // (3 ** v)) * pow(2, v, 3 ** digits) - 1) % (3 ** digits)


def lift_k(v, av, period, b, w):
    k, p = 0, 1
    for j in range(1, w + 1):
        modulus = p * 3
        target = -pow(pow(2, b, modulus), -1, modulus) % modulus
        choices = [k + d * p for d in range(3)
                   if z_lift_mod(v, av, period, k + d * p, j) == target]
        need(len(choices) == 1, 'permutation supplies one second-guard lift')
        k = choices[0]
        p = modulus
    return k
