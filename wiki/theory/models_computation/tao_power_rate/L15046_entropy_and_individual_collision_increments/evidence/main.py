"""Check L15046 with rational arithmetic and python-flint balls.

Run uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15046_entropy_and_individual_collision_increments/evidence/main.py
from the repository root. Both modes check two contraction factors
and the exact shift identity through depth five in a few seconds.
This does not certify the entropy argument or the all-depth induction.
"""

from fractions import Fraction

from flint import arb, ctx

from tools import Checker, evidence_parser


def push(density: list[Fraction]) -> list[Fraction]:
    """Group gaps over a full period of their action on the new level."""
    size = len(density)
    period = 2 * size
    result = [Fraction() for _ in range(3 * size)]
    point = 1
    weight = Fraction(2**period, 2**period - 1)
    for _ in range(period):
        point = point * pow(2, -1, 3 * size) % (3 * size)
        weight /= 2
        for x, value in enumerate(density):
            result[(1 + 3 * x) * point % (3 * size)] += 3 * weight * value
    return result


def mixed(density: list[Fraction]) -> Fraction:
    """Advance all affine translates by one application of x -> 4x+1."""
    size = len(density)
    translate = list(range(size))
    total = Fraction()
    for _ in range(size):
        translate = [(4 * y + 1) % size for y in translate]
        total = 4 * total + sum(v * density[y] for v, y in zip(density, translate, strict=True))
    return 2 * total / (size * (4**size - 1))


def main() -> int:
    """Compare the two independent evaluations of each increment."""
    evidence_parser(__doc__).parse_args()
    checker = Checker()
    ctx.dps = 40
    for numerator, cutoff in ((192, 3), (199, 5)):
        p = arb(numerator) / 100
        denominator = arb(2) ** p - 1
        factor = arb(3) ** (p - 1) / denominator
        theta = factor * (1 + arb(2) ** (p / 2 - p * cutoff) / denominator)
        checker.check(f'contraction at {numerator}/100 with {cutoff} shifts', theta < 1)
    density = [Fraction(1)]
    moment = Fraction(1)
    for depth in range(1, 6):
        increment = mixed(density)
        density = push(density)
        checker.check(f'mass at depth {depth}', sum(density) == len(density))
        current = sum(v * v for v in density) / len(density)
        checker.check(f'increment at depth {depth}', current == moment + increment)
        moment = current
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
