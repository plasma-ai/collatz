"""Exact witnesses for alpha decay, threshold scope and finite endpoints.

Deterministic author checks, normally under a second. The probability
argument is in ../phase_scope.md; these checks do not enumerate a band or
verify the whole L620 statement. Only the retained constant derivation is
imported. Every numerical comparison below uses integers or Fraction.
"""

from fractions import Fraction
import importlib.util
from pathlib import Path


ADAPTER = Path('collatz/theory/g0_cycles/L369_corner_slice_2e58/evidence/bounded_scanner/util/certified.py')


def check(condition, label):
    if not condition:
        raise ValueError(label)
    print('PASS ' + label)


def valuation(x):
    x = Fraction(x)
    if x == 0 or x.denominator % 2 == 0:
        raise ValueError('expected a nonzero 2-adic integer with odd denominator')
    numerator = abs(x.numerator)
    return (numerator & -numerator).bit_length() - 1


def odd_step(x):
    numerator = 3 * x + 1
    a = valuation(numerator)
    if a < 1:
        raise ValueError('state was not a 2-adic unit')
    return numerator / (1 << a), a


def ceil(x):
    return -(-x.numerator // x.denominator)


def main():
    root = next(p for p in Path(__file__).resolve().parents if (p / ADAPTER).is_file())
    spec = importlib.util.spec_from_file_location('_phase_scope_constants', root / ADAPTER)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    constants = module.constants()
    floor = int(constants['floor_T_prime'])
    k = int(constants['K'])
    q = Fraction(2, 3)

    x = Fraction(-8531, 8019)
    check(x == -1 - Fraction(1 << 9, 11 * 3**6) and valuation(x + 1) == 9,
          'exact phase belongs to r=5, g=3')
    y = x
    initial = []
    for _ in range(9):
        y, a = odd_step(y)
        initial.append(a)
    check(initial == [1] * 8 + [2] and y == Fraction(-19, 11),
          'initial word is eight ones then two')
    periodic = []
    states = []
    for _ in range(3):
        y, a = odd_step(y)
        periodic.append(a)
        states.append(y)
    check(periodic == [1, 1, 2] and states == [Fraction(-23, 11), Fraction(-29, 11), Fraction(-19, 11)],
          'rational phase has the exact periodic continuation')
    ratio = 2 * q**3
    alpha = sum((1 << i) * q**(4 + 3 * i) for i in range(70))
    limit = q**4 / (1 - ratio)
    check(0 < ratio < 1 and alpha == q**4 * (1 - ratio**70) / (1 - ratio)
          and alpha < limit == Fraction(16, 33) < 1,
          'all finite alpha sums lie below the exact limit 16/33')
    modulus = 1 << 300
    residue = x.numerator * pow(x.denominator, -1, modulus) % modulus
    check(residue == 683330437253992713812460269587383371147081927791665857863975284794024902901032016415181311,
          'rational phase agrees with the retained 300-bit witness')

    # Squaring positive quantities certifies the radical moment bounds.
    check(1547**2 < 2 * 1094**2 and 3 * 129**2 < 2 * 158**2,
          'A < 547/1000 and B < 79/50 by exact integer comparisons')
    rho_bound = Fraction(547, 1000) * Fraction(79, 50)
    check(rho_bound == Fraction(43213, 50000) < 1,
          'strict geometric upper decay bound')

    for d in range(1, 41):
        for nu in range(1, 9):
            # Minimal D and E on the late-crossing cylinder already fail H.
            if Fraction(3, 2)**d >= ((1 << nu) - 1) * 3**(d + nu - 1):
                raise ValueError('late-crossing threshold unexpectedly held')
    check(True, 'late-crossing threshold endpoint comparisons')
    check(k > 76 and floor + (1 << 55) < 1 << 75,
          'the late-crossing class has zero occupancy in the examined slice')

    # Exact extrema over every rational F in [floor(F), floor(F)+1),
    # rather than a grid of interior samples. Count x == -1 mod 2^21.
    cumulative = []
    for r in (20, 21):
        factor = 1 + q**r
        low = (Fraction(floor) * factor).__floor__()
        high = ceil(Fraction(floor + 1) * factor) - 1
        low_count = (low + 1) // (1 << 21)
        high_count = (high + 1) // (1 << 21)
        check(low_count == high_count, f'band-{r} endpoint count is constant over the full floor interval')
        cumulative.append(low_count)
    check(cumulative[0] - cumulative[1] == 537027836109,
          'exact band-20 population from floor(F) alone')
    print('PASS all phase-scope and finite-endpoint checks; no Haar-to-finite inference')


if __name__ == '__main__':
    main()
