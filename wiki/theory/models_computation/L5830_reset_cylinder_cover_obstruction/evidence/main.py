"""Check exact rational packet limits and every finite head obligation before their invariant tails.

Run from the repository root:
  uv run --no-sync python wiki/theory/models_computation/L5830_reset_cylinder_cover_obstruction/evidence/main.py

All inputs are embedded and arithmetic is exact. Runtime is seconds.
Failed guards raise even under python -O. The written proof states the
bridge from finite checks to any claimed infinite conclusion.
"""

from fractions import Fraction
from functools import cache
from pathlib import Path
import runpy

from tools import Checker, evidence_parser

_core = runpy.run_path(
    str(
        Path(__file__).resolve().parents[2]
        / 'L5824_negative_reserve_minima/evidence/util/core.py'
    )
)
require = _core['require']
step = _core['step']
branch = _core['branch']
forward = _core['forward']
inverse = _core['inverse']
endpoint = _core['endpoint']
shadow_inverse = _core['shadow_inverse']
smaller = _core['smaller']
minimum = _core['minimum']
terminal_charge = _core['terminal_charge']
smaller_union = _core['smaller_union']
native_minimum = _core['native_minimum']


@cache
def has_reset(z):
    if z.denominator == 1:
        return z == -1
    result = False
    residue = z.numerator * pow(z.denominator, -1, 3) % 3
    letters = ['P'] + (['U'] if residue == 0 else []) + (['V'] if residue == 2 else [])
    for letter in letters:
        child = shadow_inverse(z, letter)
        require(child.denominator < z.denominator, 'Denominator rank')
        result = has_reset(child) or result
    return result


def rational_branch(z):
    residue = z.numerator * pow(z.denominator, -1, 4) % 4
    return 'o' if residue % 2 else ('u' if residue == 0 else 'p')


def main():
    evidence_parser(__doc__ or '', quick=False).parse_args()
    check = Checker(quiet=True)
    specs = [
        (60, Fraction(-18919, 6561), 'opouooooo', Fraction(-1727, 512)),
        (12, Fraction(-661, 243), 'opoooo', Fraction(-113, 32)),
    ]
    for q, x, word, expected in specs:
        check.check(
            f'closure residue {q}',
            (x.numerator * pow(x.denominator, -1, 32) - (q - 3)) % 32 == 0,
        )
        shadow = Fraction(-3)
        for i, letter in enumerate(word):
            check.check(f'complete reset exclusion {q},{i}', not has_reset(shadow))
            require(rational_branch(x) == letter, 'Rational actual guard')
            x = forward(x, letter)
            shadow = forward(shadow, letter)
        check.check(f'final stem {q}', x == -3 and shadow == expected < -3)
        for i in range(10):
            for letter in 'ou':
                require(rational_branch(x) == letter, 'Periodic rational guard')
                x = forward(x, letter)
                shadow = forward(shadow, letter)
                check.check(f'invariant shadow {q},{i},{letter}', shadow < -3)
            check.check(f'negative cycle {q},{i}', x == -3)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
