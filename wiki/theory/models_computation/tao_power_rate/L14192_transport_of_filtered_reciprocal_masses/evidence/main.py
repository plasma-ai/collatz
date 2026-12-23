"""Check the two finite balances for filtered reciprocal masses.

From the repository root run
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L14192_transport_of_filtered_reciprocal_masses/evidence/main.py
Allow a few seconds. Check every label at 2^b and its neighbors for
3 <= b <= 8, or b in {4, 8} with --quick. Use the repository shortcut,
rational arithmetic and prime valuations. No data files are required.
These tests cover the two exit layers in (7), not the limits.
"""

from __future__ import annotations

from collections import defaultdict
from fractions import Fraction as F
from math import isqrt

from tools import Checker, evidence_parser, t_step


def classify(x: int, bound: int) -> tuple[int | str, int | None]:
    """Return the stopping label and first exit date, or None for no exit."""
    path = []
    while 2 < x <= bound:
        if x in path:
            return min(path[path.index(x) :]), None
        path.append(x)
        x = t_step(x)
    if x > bound:
        return x, len(path)
    return '*', None


def valuation(n: int, p: int) -> int:
    """Return the coefficient of ln(p) in ln(n)."""
    exponent = 0
    while n % p == 0:
        exponent += 1
        n //= p
    return exponent


def balances(
    bound: int, rows: list[tuple[int, int | None]]
) -> tuple[F, dict[int, F]]:
    """Form the rational residual and the coefficients of ln(n) for one label."""
    m = (bound.bit_length() - 1) // 4
    A = H = D = X_minus = X_next = F(0)
    logs: dict[int, F] = defaultdict(F)
    for x, date in rows:
        mass = F(1, x)
        # The halving correction uses the lower half at exit date m.
        if date == m and 2 * x <= bound:
            X_minus += mass
        # A lost successor contributes its own logarithm at date m + 1.
        if date == m + 1:
            X_next += mass
            logs[t_step(x)] -= 2 * mass
        if date is not None and date <= m:
            continue

        d = F(3 * (x % 3 == 2), 2 * x - 1) - F(1, 2 * x)
        A += mass
        D += d
        logs[x] -= 2 * d
        if 2 * x > bound:
            H += mass
            logs[x] += mass
            logs[bound] -= mass
        if x % 2:
            logs[3 * x + 1] += 2 * mass
            logs[3 * x] -= 2 * mass

    # Subtract rho A from the right side of the logarithmic balance.
    logs[3 * bound] += H
    logs[3] -= X_minus
    logs[4] -= A
    logs[3] += A
    return D - H / 2 + X_next, logs


def main() -> int:
    """Check (7) for every cutoff and label, including the ordinary label."""
    args = evidence_parser('Check the two exit layers.').parse_args()
    checker = Checker()
    checker.check(
        'Lower-half exit at date two and a lost successor at date three',
        classify(127, 256) == (287, 2) and classify(79, 256) == (269, 3),
    )
    starts = pairs = coefficients = 0
    exponents = (4, 8) if args.quick else range(3, 9)
    for b in exponents:
        for bound in (2**b - 1, 2**b, 2**b + 1):
            groups: dict[int | str, list[tuple[int, int | None]]] = defaultdict(list)
            for x in range(1, bound + 1):
                label, date = classify(x, bound)
                groups[label].append((x, date))
            primes = [
                p
                for p in range(2, 3 * bound + 2)
                if all(p % d for d in range(2, isqrt(p) + 1))
            ]
            errors = []
            for label, rows in groups.items():
                residual, logs = balances(bound, rows)
                if residual:
                    errors.append((label, 'mass', residual))
                for p in primes:
                    total = sum(
                        c * valuation(n, p) for n, c in logs.items() if n % p == 0
                    )
                    if total:
                        errors.append((label, p, total))
                    coefficients += 1
                starts += len(rows)
                pairs += 1
            checker.check(
                f'Both balances at Y={bound}, {len(groups)} labels, {len(primes)} primes',
                not errors,
                str(errors[:1]),
            )

    expected = (816, 144, 18084) if args.quick else (1512, 276, 25351)
    checker.check(
        f'{starts} starts, {pairs} label pairs, {coefficients} prime coefficients',
        (starts, pairs, coefficients) == expected,
    )
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
