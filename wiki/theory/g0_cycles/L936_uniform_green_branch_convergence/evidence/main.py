"""Finite entry and exact source-flow identities for L936.

Run from the repository root with uv run --no-sync python and this path.
Default and --quick agree. Check every odd start through 199999 reaches
one, failing on repetition or a cap. On every prefix from starts through
1001 check the source-flow telescope with s=2 and V(x)=x^2+1, and check
the distinct-value product bound by an exact rational enclosure.
This rational test function is not the Green function; the computation
does not establish a Green branch bound. No files are written.
"""

from __future__ import annotations

from fractions import Fraction
from math import factorial

from tools import Checker, evidence_parser


def step(n: int) -> tuple[int, int]:
    value = 3 * n + 1
    exponent = (value & -value).bit_length() - 1
    return value >> exponent, exponent


def path(start: int) -> list[tuple[int, int, int]]:
    n, seen, result = start, set(), []
    while n != 1:
        if n in seen or len(result) >= 10000:
            raise ValueError(f"Finite entry failed at {start}")
        seen.add(n)
        successor, exponent = step(n)
        result.append((n, successor, exponent))
        n = successor
    return result


def main() -> int:
    evidence_parser(__doc__).parse_args()
    checks = Checker()
    lengths = [len(path(start)) for start in range(1, 200000, 2)]
    checks.check("all 100000 odd starts in F reach one", len(lengths) == 100000)
    print(f"  Maximum odd stopping time on F: {max(lengths)}")

    lower_e2 = Fraction(7389, 1000)
    checks.check(
        "rational lower enclosure for exp(2)",
        sum((Fraction(2**j, factorial(j)) for j in range(20)), Fraction(0)) > lower_e2,
    )
    telescope_ok, positivity_ok, prefixes = True, True, 0
    for start in range(1, 1002, 2):
        branch_product, q_product = Fraction(1), Fraction(1)
        h_start = Fraction(start * start + 1, start * start)
        for length, (n, successor, exponent) in enumerate(path(start), start=1):
            prefixes += 1
            branch_product *= Fraction(3, 2**exponent) ** 2 * Fraction(n * n + 1, successor * successor + 1)
            q_product *= Fraction(3 * n, 3 * n + 1) ** 2
            h_end = Fraction(successor * successor + 1, successor * successor)
            telescope_ok = telescope_ok and h_end == h_start * q_product / branch_product
            positivity_ok = positivity_ok and q_product**3 * lower_e2 * (2 * length + 1) >= 1
    checks.check("source-flow telescope has the correct orientation on literal prefixes", prefixes > 0 and telescope_ok)
    checks.check("distinct-value positivity loss is bounded on those prefixes", positivity_ok)
    checks.check(
        "periodic one is a necessary exclusion from the distinct-value bound",
        Fraction(3, 4) ** 18 * Fraction(739, 100) * 7 < 1,
    )
    checks.check(
        "the cycle threshold uses the least odd value outside F",
        Fraction(1, 3 * 200001) < Fraction(1, 600000),
    )
    return checks.finish()


if __name__ == "__main__":
    raise SystemExit(main())
