"""Exact dilation-frequency counts and periodic controls.

Grouped a-free frequency overlaps are compared with direct Fourier
expansion for fixed ordinary sources. Retained large-K rational witnesses
are recomputed. This validates finite counts; the limiting price and
fixed-width resonance are proved on the owning page. Standard library and
tools only; under one second. Default and --quick agree; writes nothing.
Run: uv run --no-sync python wiki/theory/g1_tower/L3749_dilation_weight_limits/evidence/main.py
"""

from collections import Counter, defaultdict
from fractions import Fraction

from tools import Checker, evidence_parser


def orbit(n, m, a, c):
    xs = []
    for _ in range(m):
        xs.append(n)
        n = n // 2 if n % 2 == 0 else (a * n + c) // 2
    return xs


def variance(xs, a, K):
    groups = defaultdict(Counter)
    for t, x in enumerate(xs):
        for r, y in enumerate(xs):
            d = x - y
            if d:
                v = 0
                while d % a == 0:
                    d //= a
                    v += 1
                groups[t - r, d][v] += 1
    total = 0
    for counts in groups.values():
        for v, cv in counts.items():
            for w, cw in counts.items():
                total += cv * cw * max(0, K - abs(v - w))
    return Fraction(total, K * K), len(groups)


def direct(xs, a, K):
    coeff = Counter()
    for j in range(K):
        for t, x in enumerate(xs):
            for r, y in enumerate(xs):
                if x != y:
                    coeff[t - r, a**j * (x - y)] += 1
    return Fraction(sum(v * v for v in coeff.values()), K * K)


def main():
    evidence_parser(__doc__).parse_args()
    checker = Checker(quiet=True)
    for n, m, a, c in [
        (5, 4, 3, 1),
        (27, 33, 3, 1),
        (9785245695, 33, 3, 1),
        (1, 32, 3, 1),
        (5, 33, 3, -1),
        (13, 35, 5, 1),
    ]:
        xs = orbit(n, m, a, c)
        for K in [1, 4, 16]:
            checker.check(
                f"grouped versus direct {n},{m},{a},{c},{K}",
                variance(xs, a, K)[0] == direct(xs, a, K),
            )
        if n == 9785245695:
            for K in [1, 4, 16, 64, 256]:
                checker.check(
                    f"paired-run variance {K}",
                    variance(xs, a, K)[0] == Fraction(1056, K),
                )
        if n == 27:
            checker.check("source 27 single dilation", variance(xs, a, 1)[0] == 1068)
            checker.check(
                "source 27 width 256", variance(xs, a, 256)[0] == Fraction(36977, 8192)
            )
    for n, a, c, p, L in [(1, 3, 1, 2, 16), (5, 3, -1, 3, 11), (13, 5, 1, 7, 5)]:
        xs = orbit(n, p * L, a, c)
        actual = Counter(
            t - r for t, x in enumerate(xs) for r, y in enumerate(xs) if x == y
        )
        expected = Counter({p * j: p * (L - abs(j)) for j in range(-L + 1, L)})
        checker.check(f"periodic repeated-state weight {n},{a},{c}", actual == expected)
    return checker.finish()


if __name__ == "__main__":
    raise SystemExit(main())
