"""Exact finite examples; the universal argument is in the owning proof."""


def run(check):
    from fractions import Fraction
    from pathlib import Path

    OUT = Path(__file__).with_suffix(".json")

    def bits(n):
        return bin(n)[3:]

    def c(n):
        return (3 * n + 1) // 2 if n & 1 else n // 2

    def v2(n):
        return (n & -n).bit_length() - 1

    def tail(n):
        return v2(n + 1)

    def oddpart(n):
        return n >> v2(n)

    infimum_rows = []
    for N in (1, 10, 100, 1000, 10000):
        j = __import__("math").isqrt(N)
        val = min((Fraction(h) + Fraction(N, h) for h in (max(1, j), j + 1)))
        check(val * val >= 4 * N, "AM-GM properness bound")
        infimum_rows.append({"N": N, "value": str(val)})
