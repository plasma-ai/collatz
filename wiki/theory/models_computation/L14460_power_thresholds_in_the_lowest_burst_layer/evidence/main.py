"""Check both power bounds for the lowest burst layer in L14460.

From the repository root run
uv run --no-sync python wiki/theory/models_computation/L14460_power_thresholds_in_the_lowest_burst_layer/evidence/main.py

Both modes check every lift with integer arithmetic. The proof relates
the finite inequalities to the infinite series.
"""

from __future__ import annotations

from pathlib import Path

from tools import Checker, evidence_parser

ASSETS = Path(__file__).resolve().parent / 'assets'
SCALE = 10**12
MODULUS = 3**10
TERMS = 18


def scaled_power(num: int, den: int, a: int, b: int) -> int:
    """Compute the floor of SCALE times (num/den)^(a/b) for num < den."""
    target = SCALE**b * num**a // den**a
    lo, hi = 0, SCALE
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if mid**b <= target:
            lo = mid
        else:
            hi = mid
    return lo


def check_vector(checker: Checker, a: int, b: int, upper: bool) -> None:
    """Bound all 18 terms directly and enclose the remaining geometric tail."""
    name = 'upper' if upper else 'lower'
    data = (ASSETS / f'{name}.txt').read_text().splitlines()
    vector = list(map(int, data))
    valid = len(vector) == MODULUS and min(vector) > 0
    checker.check(f'{name} vector size and positivity', valid)
    if not valid:
        return
    peak = max(vector)
    if upper:
        checker.check('upper vector range', peak <= 12 * min(vector))

    passed = 0
    for digit in range(3):
        powers = [1 << (2 * digit + 1 + 6 * k) for k in range(TERMS)]
        weights = [scaled_power(3, 2 * t, a, b) + int(upper) for t in powers]
        tail = 0
        if upper:
            next_weight = scaled_power(3, 128 * powers[-1], a, b) + 1
            tail = (3 * next_weight * peak + 1) // 2
        for x in range(digit, 3 * MODULUS, 3):
            value = tail
            for t, weight in zip(powers, weights, strict=True):
                y = (t * (1 + 6 * x) - 2) // 9
                value += weight * vector[y % MODULUS]
            target = SCALE * vector[x % MODULUS]
            if upper:
                passed += 5000 * value <= 4999 * target
            else:
                passed += value >= target
    checker.check(
        f'{name} inequalities on every lift', passed == 177147, f'{passed} passed'
    )


def main() -> int:
    """Check the critical root and the two finite vector inequalities."""
    evidence_parser('Check both power bounds on every lift.').parse_args()
    checker = Checker()
    lo = scaled_power(1, 3, 157, 214)
    checker.check('root exceeds 57/214', (SCALE + lo) ** 214 > 4**57 * SCALE**214)
    checker.check('tail ratio below one third', 64**109 > 3**400)
    check_vector(checker, 33, 125, upper=False)
    check_vector(checker, 109, 400, upper=True)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
