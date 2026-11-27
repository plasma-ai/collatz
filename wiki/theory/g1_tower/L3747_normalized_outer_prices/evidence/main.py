"""Exact source identities and complete periodic controls.

Integer coefficient arithmetic checks both source cuts for actual ternary,
signed and quinary prefixes; periodic products retain all terminal rows.
The asymptotic Haar theorem is proved analytically, not by these finite
checks. Requires tools only; default and --quick agree; under one second.
Writes nothing. Run from the repository root with uv run --no-sync python
wiki/theory/g1_tower/L3747_normalized_outer_prices/evidence/main.py.
"""

from collections import Counter

from tools import Checker, evidence_parser


def orbit(n, length, a=3, c=1):
    xs = []
    for _ in range(length):
        xs.append(n)
        n = n // 2 if n % 2 == 0 else (a * n + c) // 2
    return xs


def norm(poly):
    return sum(v * v for v in poly.values())


def main():
    evidence_parser(__doc__).parse_args()
    checker = Checker(quiet=True)
    for n, a, c in [
        (1, 3, 1),
        (4, 3, 1),
        (5, 3, 1),
        (7, 3, 1),
        (27, 3, 1),
        (9785245695, 3, 1),
        (5, 3, -1),
        (13, 5, 1),
    ]:
        xs = orbit(n, 82, a, c)
        for N in [2, 3, 8, 18, 34, 80]:
            lhs = Counter({(t, 2 * x): 1 for t, x in enumerate(xs[:N])})
            rhs = Counter({(0, 2 * n): 1})
            for t, x in enumerate(xs[: N - 1]):
                rhs[t + 1, x if x % 2 == 0 else a * x + c] += 1
            checker.check(f"complete previous-cut identity {n},{a},{c},{N}", lhs == rhs)
            x = xs[N - 1]
            rhs[N, x if x % 2 == 0 else a * x + c] += 1
            rhs[N, 2 * xs[N]] -= 1
            checker.check(f"charged terminal identity {n},{a},{c},{N}", lhs == rhs)
    for n, a, c, p in [(1, 3, 1, 2), (5, 3, -1, 3), (13, 5, 1, 7)]:
        xs = orbit(n, 100, a, c)
        checker.check(f"periodic source {n},{a},{c}", xs[:p] == xs[p : 2 * p])
        for N in [2 * p, 2 * p + 1, 80]:
            out = Counter()
            for t, x in enumerate(xs[:N]):
                out[t, x] += 1
                out[t + p, x] -= 1
            checker.check(f"full periodic product {n},{N}", 2 + norm(out) == 2 + 2 * p)
    return checker.finish()


if __name__ == "__main__":
    raise SystemExit(main())
