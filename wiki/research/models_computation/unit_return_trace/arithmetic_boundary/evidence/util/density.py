"""Exact all-depth residue densities, without traversing a Collatz graph.

Digits a >= 1 have probability 2/3**a. At depth k the affine maps
z -> (m*z + sign)/2**a act on Z/(m**k). For m=3,5, powers of 2
enumerate the units. A cyclic geometric convolution is evaluated by
an integer recurrence; every density has one common denominator.
"""
from checks import require
from fractions import Fraction
import json
import math
from pathlib import Path

BASE = Path(__file__).resolve().parents[1] / "output"
BASE.mkdir(exist_ok=True)
HEIGHTS = (255, 1023, 4095, 16383)


def next_density(m, sign, old, den):
    modulus = m * len(old)
    period = (m - 1) * len(old)
    orbit = []
    y = 1
    for _ in range(period):
        orbit.append(y)
        y = 2 * y % modulus
    require(y == 1 and len(set(orbit)) == period, 'density.py: y == 1 and len(set(orbit)) == period')
    f = [old[((y - sign) // m) % len(old)] if (y - sign) % m == 0 else 0
         for y in orbit]
    factor = 3**period - 1
    # S_0 = sum_{a=1}^period 3^(period-a) f_a.
    current = 0
    for a in range(1, period + 1):
        current = 3 * current + f[a % period]
    start = current
    nums = [0] * modulus
    for j, y in enumerate(orbit):
        nums[y] = 2 * current
        current = 3 * current - factor * f[(j + 1) % period]
    require(current == start and min(nums) >= 0, 'density.py: current == start and min(nums) >= 0')
    new_den = den * factor
    require(sum(nums) == new_den, 'density.py: sum(nums) == new_den')
    return nums, new_den


def log_fraction(n, d):
    return math.log(n) - math.log(d) if n else None


def value(nums, den, x):
    modulus = len(nums)
    residue = x.numerator * pow(x.denominator, -1, modulus) % modulus
    return Fraction(modulus * nums[residue], den)


def compact_fraction(f):
    return dict(log=float(log_fraction(f.numerator, f.denominator)),
                value=float(f), numerator_bits=f.numerator.bit_length(),
                denominator_bits=f.denominator.bit_length()) if f else dict(value=0)


def experiment(m, sign, depth, points):
    nums, den = [1], 1
    history = []
    previous = {str(x): Fraction(1) for x in points}
    for k in range(1, depth + 1):
        nums, den = next_density(m, sign, nums, den)
        row = dict(k=k, modulus=len(nums), denominator_bits=den.bit_length(), points={})
        for x in points:
            f = value(nums, den, x)
            row['points'][str(x)] = compact_fraction(f)
            row['points'][str(x)]['step_ratio'] = float(f / previous[str(x)]) if previous[str(x)] else None
            previous[str(x)] = f
        if m == 3 and sign == 1:
            row['heights'] = {}
            for height in HEIGHTS:
                ns = range(3, height + 1, 2)
                nmax = max(ns, key=lambda n: nums[n % len(nums)])
                f = value(nums, den, Fraction(nmax))
                # These are literal positive representatives, not centered residues.
                row['heights'][height] = dict(argmax=nmax, **compact_fraction(f))
            # An exact positive integer follows the negative fixed-point word
            # for k inverse steps. Its height grows with k; it is not fixed.
            witness = 2 * 3**k - 1
            require(value(nums, den, Fraction(witness)) >= 2**k, 'density.py: value(nums, den, Fraction(witness)) >= 2**k')
            row['moving_height_witness'] = dict(n=witness, density_lower_bound=2**k)
        history.append(row)
        print(m, sign, k, len(nums), {x: round(v['value'], 7) for x, v in row['points'].items()}, flush=True)
    return history


def solve_profile(Q, m=3, sign=1):
    # Q_i*x_i - m*x_(i-1) = sign.
    r = len(Q)
    def propagate(start):
        x = start
        for i in range(1, r):
            x = (m*x + sign) / Q[i]
        return (m*x + sign) / Q[0]
    c = propagate(Fraction(0))
    slope = propagate(Fraction(1)) - c
    x = c / (1 - slope)
    values = [x]
    for i in range(1, r):
        values.append((m*values[-1] + sign)/Q[i])
    require(all(Q[i]*values[i] - m*values[i-1] == sign for i in range(r)), 'density.py: all(Q[i]*values[i] - m*values[i-1] == sign for i in range(r))')
    return values


if __name__ == '__main__':
    # A positive rational cycle with growth > 1 is an additional integrality control.
    high_Q = (4, 2, 4, 2, 4)
    high = solve_profile(high_Q)
    require(min(high) > 1 and all(x.denominator > 1 for x in high), 'density.py: min(high) > 1 and all(x.denominator > 1 for x in high)')
    p3 = [Fraction(n) for n in (1, 5, 7, 11, 19, 25, 27, 31, 103, 161, 3053)]
    p3 += [Fraction(19, 5), Fraction(5, 7), min(high)]
    results = dict(high_rational=dict(Q=high_Q, values=[str(x) for x in high],
                  cycle_density_factor=str(Fraction(6**len(high_Q), 3**8))))
    results['plus3'] = experiment(3, 1, 10, p3)
    results['minus3'] = experiment(3, -1, 9, [Fraction(n) for n in (1, 5, 7, 17, 91)])
    results['plus5'] = experiment(5, 1, 6, [Fraction(n) for n in (1, 13, 17, 27, 33, 43, 83)])
    (BASE/'density.json').write_text(json.dumps(results, indent=2))
