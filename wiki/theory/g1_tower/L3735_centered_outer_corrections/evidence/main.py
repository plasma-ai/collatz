"""Check the exact periodic controls for centered outer corrections.

Run from the repository root with uv run --no-sync python -O and this
file's repository-relative path. Default and --quick both test four
positive sources at N=p,2p+1,10p+4. Integer and rational arithmetic;
standard library and tools only. Under ten seconds and 100 MiB; no writes.
These checks do not certify numerical outer factors or an infinite H1 bound.
"""

from collections import Counter
from fractions import Fraction

from tools import Checker, evidence_parser


def orbit(n, length, a, c):
    xs = []
    for _ in range(length):
        xs.append(n)
        n = (a * n + c) // 2 if n % 2 else n // 2
    return xs


def main():
    evidence_parser(__doc__).parse_args()
    checker = Checker()
    for n, a, c, period in ((1, 3, -1, 1), (1, 3, 1, 2),
                             (5, 3, -1, 3), (13, 5, 1, 7)):
        valid = True
        for length in (period, 2 * period + 1, 10 * period + 4):
            xs = orbit(n, length, a, c)
            product = Counter()
            for t, x in enumerate(xs):
                product[t, x] += 1
                product[t + period, x] -= 1
            energy = 2 + sum(value * value for value in product.values())
            corr = sum(xs[t + period] == xs[t] for t in range(length - period))
            minimum = length + 1 - Fraction(corr * corr, length + 1)
            valid &= (energy == 2 + 2 * period and corr == length - period
                      and minimum == 2 * (period + 1)
                      - Fraction((period + 1) ** 2, length + 1))
        checker.check(f"source {n}, map ({a},{c}), period {period}: full product and Gram",
                      valid)
    return checker.finish()


if __name__ == "__main__":
    raise SystemExit(main())
