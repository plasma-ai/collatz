"""Exact cyclic bases and finite pencil checks for stable partial packets."""

from fractions import Fraction
from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path

from flint import fmpq, fmpq_poly

from tools import Checker, evidence_parser


CORE_PATH = Path(__file__).resolve().parents[2] / 'L3000_aligned_hankel_lattice/evidence/util/core.py'
SPEC = spec_from_file_location('partial_packet_core', CORE_PATH)
if SPEC is None or SPEC.loader is None:
    raise RuntimeError('cannot load the retained pencil constructor')
CORE = module_from_spec(SPEC)
SPEC.loader.exec_module(CORE)

EXPECTED = {
    (3, 1, 1): (3, -1, -1), (3, 1, 2): (0, 0, -1),
    (3, 2, 1): (0, -1, -2), (3, 2, 2): (0, -1, 4),
    (5, 1, 1): (8, -1, -1), (5, 1, 2): (0, 0, -1),
    (5, 2, 1): (0, -1, -2), (5, 2, 2): (0, -1, 1),
}
OFFSETS = {
    (3, 1, 1): ('11/3', '1/3', '0'), (3, 1, 2): ('2/3', '0', '1/3'),
    (3, 2, 1): ('2/3', '0', '1/3'), (3, 2, 2): ('0', '17/3', '1/3'),
    (5, 1, 1): ('26/3', '1/3', '0'), (5, 1, 2): ('2/3', '0', '1/3'),
    (5, 2, 1): ('2/3', '0', '1/3'), (5, 2, 2): ('0', '8/3', '1/3'),
}


def valuation(value):
    if not value:
        return None
    return CORE.v2(value.numerator)-CORE.v2(value.denominator)


def ring_multiply(left, right, reduction):
    result = [Fraction(0) for _ in range(3)]
    for i in range(3):
        for j in range(3):
            exponent = i+j
            result[exponent % 3] += left[i]*right[j]*(reduction if exponent >= 3 else 1)
    return result


def coordinates(multiplier, phase, count, length):
    q = Fraction(multiplier, 2)
    product = [Fraction(1), Fraction(0), Fraction(0)]
    for h in range(length):
        factor = [Fraction(1), -q**(-h), Fraction(0)] if count == 1 else [
            Fraction(1), q**(-h), q**(-2*h)]
        for _ in range(2):
            product = ring_multiply(product, factor, q**(-phase))
    if count == 1:
        weight = [Fraction(1), q, q if phase == 1 else q*q]
    else:
        weight = [Fraction(1), Fraction(0), -q] if phase == 1 else [Fraction(1), -q, Fraction(0)]
    return ring_multiply(weight, product, q**(-phase))


def polynomial(multiplier, phase, count, length):
    q = fmpq(multiplier, 2)
    t = fmpq_poly([0, 1])
    reduction = t**3-q**(-phase)
    product = fmpq_poly(1)
    for h in range(length):
        u = t*q**(-h)
        product = product*((1-u)**2 if count == 1 else (1+u+u*u)**2) % reduction
    if count == 1:
        weight = 1+q*t+(q if phase == 1 else q*q)*t*t
    else:
        weight = 1-q*(t*t if phase == 1 else t)
    result = weight*product % reduction
    return [Fraction(int(result[j].numerator), int(result[j].denominator)) for j in range(3)]


def packet_bound(r, a):
    levels = []
    level = 1
    while len(levels) < r:
        levels.extend([level]*(1 if level % 3 == 0 else 3))
        level += 1
    return Fraction(2*r*(r+a))+sum(
        2*(level-1)+CORE.phi(level)-(Fraction(2, 3) if level % 3 else 0)
        +Fraction((2*(r-1-i)+a)*level, 3)
        for i, level in enumerate(levels[:r]))


def excess(coefficients, phase, count, a):
    j = (-a if count == 1 else a+1) % 3
    value = valuation(coefficients[j])
    if value is None:
        return None
    return value+Fraction(phase*j+(2 if count == 1 else 1), 3)


def direct_check(multiplier, phase, count, length, a, checker):
    coefficients = coordinates(multiplier, phase, count, length)
    offset = excess(coefficients, phase, count, a)
    separation = length+Fraction(3 if phase == 1 else 11, 1 if phase == 1 else 3)+Fraction(a, 3)
    if offset is None or offset >= separation:
        return 0
    r = 7*length+(count if phase == 1 else 3+count)
    cs, denominator, content = CORE.coefficients(r, a, multiplier)
    lower = packet_bound(r, a)
    precision = CORE.v2(denominator)+2*int(lower)+r*r+256
    modulus = 1 << precision
    rho = CORE.seed(precision, multiplier)
    value = CORE.evaluate(cs, rho, modulus)
    label = f'A={multiplier},p={phase},c={count},b={length},a={a}'
    checker.check(f'nonzero direct packet value {label}', value != 0)
    if value:
        measured = CORE.v2(value)+CORE.v2(content)-CORE.v2(denominator)
        checker.check(f'exact direct packet valuation {label}', measured == lower+offset)
    return 1


def main():
    args = evidence_parser(__doc__).parse_args()
    checker = Checker(quiet=True)
    for key, expected in EXPECTED.items():
        first = coordinates(*key, 16)
        second = polynomial(*key, 16)
        checker.check(f'independent cyclic multiplication {key}', first == second)
        checker.check(f'exact finite base {key}', tuple(valuation(c) for c in first) == expected)
        offsets = tuple(str(excess(first, key[1], key[2], a)) for a in range(3))
        checker.check(f'offset table {key}', offsets == OFFSETS[key])
        for h in (16, 17, 20):
            old, new = coordinates(*key, h), coordinates(*key, h+1)
            checker.check(f'coefficient stability bound {key},h={h}',
                          all(not (y-x) or valuation(y-x) >= h-1 for x, y in zip(old, new)))
    direct_cases = 0
    for multiplier, phase, count in EXPECTED:
        for length in ((1,) if args.quick else (1, 2, 3)):
            for a in range(3):
                direct_cases += direct_check(multiplier, phase, count, length, a, checker)
    if not args.quick:
        direct_cases += direct_check(3, 1, 1, 5, 0, checker)
        direct_cases += direct_check(3, 2, 2, 5, 1, checker)
    checker.check('direct comparison domain nonempty', direct_cases >= 12)
    print(f'Direct finite pencil comparisons: {direct_cases}')
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
