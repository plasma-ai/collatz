"""Exact finite checks for the three-phase all-order jet inequalities."""

from fractions import Fraction
from importlib.util import module_from_spec, spec_from_file_location
from math import comb
from pathlib import Path

from tools import Checker, evidence_parser


CORE_PATH = Path(__file__).resolve().parents[2] / 'L3000_aligned_hankel_lattice/evidence/util/core.py'
SPEC = spec_from_file_location('three_phase_pencil_core', CORE_PATH)
if SPEC is None or SPEC.loader is None:
    raise RuntimeError('cannot load the retained pencil constructor')
CORE = module_from_spec(SPEC)
SPEC.loader.exec_module(CORE)


def packet_bound(r, a):
    levels = []
    level = 1
    while len(levels) < r:
        levels.extend([level] * (1 if level % 3 == 0 else 3))
        level += 1
    return Fraction(2*r*(r+a)) + sum(
        2*(level-1)+CORE.phi(level)
        -(Fraction(2, 3) if level % 3 else 0)
        +Fraction((2*(r-1-i)+a)*level, 3)
        for i, level in enumerate(levels[:r]))


def gamma(n, a, k):
    return packet_bound(n, a)-packet_bound(n-k, a)+sum(
        CORE.phi(2*i+a) for i in range(n-k, n))


def pencil_check(n, a, multiplier, sign, checker):
    cs, denominator, content = CORE.coefficients(n, a, multiplier, sign)
    normalization = CORE.v2(denominator)-CORE.v2(content)
    raw = CORE.raw_value(n, a)
    precision = raw+normalization+4*n*n+256
    modulus = 1 << precision
    rho = CORE.seed(precision, multiplier, sign)
    losses = []
    delta = CORE.derivative_loss(n, a)
    previous = None
    for k in range(n+1):
        derivative = [comb(j, k)*cs[j] for j in range(k, n+1)]
        value = CORE.evaluate(derivative, rho, modulus)
        measured = precision if not value else CORE.v2(value)
        raw_bound = packet_bound(n-k, a)-sum(CORE.phi(2*i+a) for i in range(n-k, n))
        label = f'n={n},a={a},A={multiplier},eta={sign},k={k}'
        checker.check(f'partial-packet jet bound {label}', measured-normalization >= raw_bound)
        checker.check(f'uniform jet bound {label}', raw_bound >= raw-k*delta)
        checker.check(f'largest-shift bound {label}', gamma(n, a, k) <= gamma(n, n, k))
        if k <= 1:
            checker.check(f'exact value or first jet {label}',
                          value != 0 and measured-normalization == raw-k*delta)
        if k:
            increment = gamma(n, a, k)-gamma(n, a, k-1)
            if previous is not None:
                checker.check(f'concave bounding profile {label}', increment <= previous)
            previous = increment
        losses.append(raw+normalization-measured)
    return losses


def main():
    args = evidence_parser(__doc__).parse_args()
    checker = Checker(quiet=True)
    profiles = []
    for n in (7, 14):
        for a in range(n+1):
            result = pencil_check(n, a, 3, 1, checker)
            if n == 14:
                profiles.append(result)
    if not args.quick:
        for n in (21, 28):
            for a in (0, 1, 2, n-1, n):
                pencil_check(n, a, 3, 1, checker)
    for multiplier, sign in ((3, -1), (5, 1), (5, -1)):
        for a in ((0, 3, 7) if args.quick else range(8)):
            pencil_check(7, a, multiplier, sign, checker)
    maxima = [max(row[k] for row in profiles) for k in range(15)]
    checker.check('exact loss profile need not be concave',
                  maxima[3]-maxima[2] == 349 and maxima[4]-maxima[3] == 350)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
