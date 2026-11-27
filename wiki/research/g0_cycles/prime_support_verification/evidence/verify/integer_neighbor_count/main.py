"""Independent L7856 reproduction by ternary radicands and smooth integers.

From the repository root:
  uv run --no-sync python wiki/research/g0_cycles/prime_support_verification/evidence/verify/integer_neighbor_count/main.py

Exact integers and fractions; only tools.Checker/evidence_parser are imported.
Default coverage: all ternary labels for the seven displayed supports, a direct
smooth-integer census through each independently obtained maximum, nonsquare
radicands through 50 by direct coefficient search, and the native controls.
Typically under a minute. No finite test proves the universal theorem; the
report supplies that argument. No author routine or result file is imported.
Disposable sets are written beside this program in output/independent.json.
"""

from __future__ import annotations

import itertools
import json
from fractions import Fraction
from functools import cache
from math import isqrt, lcm, prod
from pathlib import Path

from tools import Checker, evidence_parser


def require(ok, detail):
    if not ok:
        raise ValueError(str(detail))


@cache
def least_unit(d):
    """Reconstruct each convergent backwards; stop at the first norm-one hit."""
    floor = isqrt(d)
    require(d > 1 and floor * floor != d, ('nonsquare radicand', d))
    coefficients = []
    shift, denominator, coefficient = 0, 1, floor
    for _ in range(10000):
        coefficients.append(coefficient)
        x, y = 1, 0
        for a in reversed(coefficients):
            x, y = a * x + y, x
        if x * x - d * y * y == 1:
            return x, y
        shift = denominator * coefficient - shift
        top = d - shift * shift
        require(top > 0 and top % denominator == 0, ('complete quotient', d))
        denominator = top // denominator
        coefficient = (floor + shift) // denominator
    raise RuntimeError(('uncertified continued-fraction cap', d))


def unit_power(d, unit, exponent):
    """Binary exponentiation, rather than a consecutive index census."""
    x, y = 1, 0
    u, v = unit
    while exponent:
        if exponent % 2:
            x, y = x * u + d * y * v, x * v + y * u
        u, v = u * u + d * v * v, 2 * u * v
        exponent //= 2
    return x, y


def rank_mod_prime(unit, p):
    """First zero of y[n+1] = 2*u*y[n] - y[n-1] modulo p."""
    u, v = unit
    previous, current = 0, v % p
    for index in range(1, p + 2):
        if current == 0:
            return index
        previous, current = current, (2 * u * current - previous) % p
    raise RuntimeError(('rank not certified', unit, p))


def smooth(n, primes):
    require(n > 0, ('positive smoothness input', n))
    for p in primes:
        while n % p == 0:
            n //= p
    return n == 1


def label_of(t, primes):
    n, label = 4 * t * (t + 1), 1
    for p in primes:
        exponent = 0
        while n % p == 0:
            n //= p
            exponent += 1
        if exponent:
            label *= p ** (1 if exponent % 2 else 2)
    require(n == 1, ('outside support', t, primes))
    return label


def ternary_census(primes):
    """One least unit per label D=d*f^2; no height or Pell-index bound."""
    results = {}
    label_count = 0
    for tail in itertools.product((0, 1, 2), repeat=len(primes) - 1):
        for two_exponent in (1, 2):
            exponents = (two_exponent, *tail)
            d = prod(p for p, e in zip(primes, exponents) if e == 1)
            if d == 1:
                continue
            label_count += 1
            square_primes = [p for p, e in zip(primes, exponents) if e == 2]
            support = [p for p, e in zip(primes, exponents) if e]
            f = prod(square_primes)
            unit = least_unit(d)
            index = lcm(*(rank_mod_prime(unit, p) for p in square_primes))
            x, coefficient = unit_power(d, unit, index)
            require(coefficient % f == 0, ('sublattice index', d, f, index))
            y, radicand = coefficient // f, d * f * f
            require(x * x - radicand * y * y == 1, ('norm', radicand))
            if x % 2 == 0 or not smooth(y, support):
                continue
            t = (x - 1) // 2
            require(smooth(t, primes) and smooth(t + 1, primes), ('pair', t))
            require(label_of(t, primes) == radicand, ('canonical label', t))
            require(t not in results, ('duplicate parameter', t))
            results[t] = radicand
    require(label_count == 2 * 3 ** (len(primes) - 1) - 2 ** (len(primes) - 1),
            ('label inventory', primes, label_count))
    return results


def direct_smooth_census(primes, height):
    """Generate smooth integers themselves, without any Pell calculation."""
    values = {1}
    for p in primes:
        enlarged = set()
        for n in values:
            while n <= height + 1:
                enlarged.add(n)
                n *= p
        values = enlarged
    return {t for t in values if t <= height and t + 1 in values}


def factors(n):
    result = set()
    p = 2
    while p * p <= n:
        if n % p == 0:
            result.add(p)
            while n % p == 0:
                n //= p
        p += 1
    if n > 1:
        result.add(n)
    return result


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    check = Checker()
    domains = [
        ((2,), 1, 1),
        ((2, 3), 4, 8),
        ((2, 3, 5), 10, 80),
        ((2, 3, 5, 7), 23, 4374),
        ((2, 3, 5, 7, 11, 13, 17), 108, 336140),
        ((2, 3, 5, 11, 13, 83), 36, 8168445),
        ((2, 3, 5, 17, 43), 20, 1376),
    ]
    output = {}
    for primes, count, maximum in domains:
        rows = ternary_census(primes)
        values = set(rows)
        check.check(f'{primes}: complete ternary census',
                    len(values) == count and max(values) == maximum)
        check.check(f'{primes}: direct smooth-integer generation',
                    values == direct_smooth_census(primes, max(values)))
        for p in primes[1:]:
            bound = 2 * 3 ** (len(primes) - 2)
            for offset in (0, 1):
                eligible = [t for t in values if (t + offset) % p == 0
                            and (t + offset) % (p * p) != 0]
                require(len(eligible) <= bound, ('orientation bound', primes, p, offset))
        output[','.join(map(str, primes))] = sorted(values)

    # This small primitive check has no continued fractions or local ranks.
    direct_cases = 0
    power_cases = 0
    for d in range(2, 51):
        if isqrt(d) ** 2 == d:
            continue
        unit = least_unit(d)
        for y in range(1, unit[1] + 1):
            x = isqrt(1 + d * y * y)
            if x * x == 1 + d * y * y:
                require((x, y) == unit, ('direct least solution', d, x, y, unit))
                break
        direct_cases += 1
        for index in range(1, 16):
            x, y = unit_power(d, unit, index)
            require(x * x - d * y * y == 1, ('power norm', d, index))
            require(not smooth(y, factors(d)) or index == 1,
                    ('least-unit implication', d, index, x, y))
            power_cases += 1
    check.check('direct least-unit search including nonsquarefree radicands', direct_cases == 43)
    check.check('independent least-unit power screen', power_cases == 645)

    controls = [(3, 1, [1]), (3, -1, [5, 7]),
                (3, -1, [17, 25, 37, 55, 41, 61, 91]),
                (5, 1, [1, 3]), (5, 1, [13, 33, 83]), (5, 1, [17, 43, 27])]
    for m, c, states in controls:
        pairs = []
        for n, following in zip(states, states[1:] + states[:1]):
            raw = m * n + c
            require(raw > 0 and raw % 2 == 0, ('control parity', m, c, n))
            odd = raw
            while odd % 2 == 0:
                odd //= 2
            require(odd == following, ('native control', m, c, n))
            pairs.append(min(m * n, raw))
        primes = sorted(set().union(*(factors(t * (t + 1)) for t in pairs)))
        require(all((t if c == 1 else t + 1) % (m * m) != 0 for t in pairs),
                ('exact multiplier valuation', m, c))
        require(len(set(pairs)) <= 2 * 3 ** (len(primes) - 2), ('native bound', m, c))
    check.check('native signed and multiplier-five controls', len(controls) == 6)

    rationals = [Fraction(x) for x in (1, 2, 3, 8)] + [Fraction(1, x) for x in (2, 3, 8)]
    for t in rationals:
        require(all(smooth(n, (2, 3)) for n in
                    (t.numerator, t.denominator, (t + 1).numerator, (t + 1).denominator)),
                ('rational support witness', t))
    check.check('integrality is necessary for the cardinality bound', len(set(rationals)) > 4)
    require(not smooth(7, (2, 3)), 'negative control for smoothness')
    require(label_of(8, (2, 3)) == 18, 'nonsquarefree-support label regression')
    output_dir = Path(__file__).resolve().parent / 'output'
    output_dir.mkdir(exist_ok=True)
    (output_dir / 'independent.json').write_text(json.dumps(output, indent=2) + '\n')
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
