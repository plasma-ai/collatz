#!/usr/bin/env python3
"""Grader's check of the words whose reduced denominator is shorter than m.

For every primitive gap word of period 2..14 this computes the reduced
denominator D of F = A / (1 - 2^m1 Y^m), A = sum_{j<m} 2^z_j Y^j, by its own
Euclidean algorithm over exact Fractions (not flint, not sympy, not a Hankel
rank). For each word with deg D < m it records m, m1, M = m / gcd(m, m1),
deg D, and whether some level r has deg D <= 2r < m. Only at such a level
does a nonzero q in Lam_r with every gamma_n(q) = 0 and 2r < m exist (q is a
multiple of D, so 2r >= deg D), which is what makes the rigidity step fail
with m in place of M. For each such word and level it builds q from D and
checks q in Lam_r and gamma_n(q) = 0 for one full period. Exit status 0
means every check held and the totals equal the frozen evidence's.
"""

import sys
from fractions import Fraction
from math import gcd


def trim(p: list[Fraction]) -> list[Fraction]:
    while p and p[-1] == 0:
        p = p[:-1]
    return p


def poly_mod(a: list[Fraction], b: list[Fraction]) -> list[Fraction]:
    a = trim(a[:])
    while len(a) >= len(b):
        f = a[-1] / b[-1]
        shift = len(a) - len(b)
        for i, c in enumerate(b):
            a[shift + i] -= f * c
        a = trim(a)
    return a


def poly_gcd(a: list[Fraction], b: list[Fraction]) -> list[Fraction]:
    a, b = trim(a), trim(b)
    while b:
        a, b = b, poly_mod(a, b)
    return [c / a[-1] for c in a]


def poly_div(a: list[Fraction], b: list[Fraction]) -> list[Fraction]:
    a = trim(a[:])
    q = [Fraction(0)] * (len(a) - len(b) + 1)
    while len(a) >= len(b):
        f = a[-1] / b[-1]
        shift = len(a) - len(b)
        q[shift] = f
        for i, c in enumerate(b):
            a[shift + i] -= f * c
        a = trim(a)
    assert not a
    return q


def is_primitive(word: list[int]) -> bool:
    m = len(word)
    return not any(m % d == 0 and word == word[d:] + word[:d] for d in range(1, m))


def main() -> int:
    words = short_words = 0
    necklaces = {}
    fails = 0
    for m in range(2, 15):
        for code in range(1, (1 << m) - 1):
            word = [(code >> i) & 1 for i in range(m)]
            if not is_primitive(word):
                continue
            words += 1
            m1 = sum(word)
            pre = [0]
            for b in word:
                pre.append(pre[-1] + b)
            a_poly = [Fraction(1 << pre[j]) for j in range(m)]
            b_poly = [Fraction(1)] + [Fraction(0)] * (m - 1) + [Fraction(-(1 << m1))]
            g = poly_gcd(a_poly, b_poly)
            d_poly = poly_div(b_poly, g)
            deg_d = len(d_poly) - 1
            big_m = m // gcd(m, m1)
            if deg_d < 1 or deg_d % big_m:
                fails += 1
            if deg_d >= m:
                continue
            short_words += 1
            key = min(tuple(word[s:] + word[:s]) for s in range(m))
            levels = [r for r in range(1, m) if deg_d <= 2 * r < m]
            necklaces[key] = (m, m1, big_m, deg_d, levels)

            def z(j: int) -> int:
                return (j // m) * m1 + pre[j % m]

            den = 1
            for c in d_poly:
                den = den * c.denominator // gcd(den, c.denominator)
            base = [int(c * den) for c in d_poly]
            for r in levels:
                n = 2 * r + 1
                q = base + [0] * (n - len(base))
                in_lam = all(
                    sum(q[i] << z(nn - i) for i in range(n)) == 0
                    for nn in range(2 * r + 1, 3 * r + 1)
                )
                all_zero = all(
                    sum(q[i] << z(3 * r + 1 + nn - i) for i in range(n)) == 0
                    for nn in range(m)
                )
                fails += not (in_lam and all_zero)
    print(f"{words} primitive words of period 2..14; {short_words} with deg D < m, "
          f"in {len(necklaces)} necklaces")
    for key, (m, m1, big_m, deg_d, levels) in sorted(necklaces.items(),
                                                     key=lambda t: (len(t[0]), t[0])):
        word = "".join(map(str, key))
        print(f"  {word}: m={m} m1={m1} M={big_m} deg D={deg_d} "
              f"levels r with deg D <= 2r < m: {levels if levels else 'none'}")
    no_level = sum(1 for v in necklaces.values() if not v[4])
    print(f"necklaces with no level r such that deg D <= 2r < m: {no_level}")
    print(f"rigidity degree and kernel-vector failures: {fails}")
    ok = fails == 0 and words == 32474 and short_words == 136
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
