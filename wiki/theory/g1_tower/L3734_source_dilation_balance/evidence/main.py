"""Exact finite controls for the source dilation balance.

Run from the repository root with uv run --no-sync python -O followed by
this file's repository-relative path. Default and --quick have identical
coverage: 189 source cases, five mixed-moment cases, two dual-basis endpoint
expansions, two rational heat certificates and six complete depth returns.
Integer and Fraction arithmetic; standard library and tools only. Normally
under one minute and 256 MiB; writes nothing. Analytic identities and the
infinite-orbit scope are proved in the owning pages, not by these tests.
"""

from collections import Counter
from fractions import Fraction
from math import comb, factorial

from tools import Checker, evidence_parser


def orbit(n, length, a=3, c=1):
    xs = []
    for _ in range(length):
        if n <= 0:
            raise ValueError("positive orbit required")
        xs.append(n)
        n = (a * n + c) // 2 if n % 2 else n // 2
    return xs


def clean(poly):
    return {key: value for key, value in poly.items() if value}


def multiply(left, right):
    out = Counter()
    for (t, x), v in left.items():
        for (s, y), w in right.items():
            out[t + s, x + y] += v * w
    return clean(out)


def graph(xs, scale=1):
    return {(t, scale * x): 1 for t, x in enumerate(xs)}


def norm2(poly):
    return sum(value * value for value in poly.values())


def inner(left, right):
    return sum(v * right.get(key, 0) for key, v in left.items())


def fourth(xs):
    f = graph(xs)
    return norm2(multiply(f, f))


def endpoint_coefficients(n, length):
    xs = orbit(n, length)
    g = graph(xs, 2)
    h = {(t + 1, 3 * x + 1): 1 for t, x in enumerate(xs)}
    b = {(0, 2 * n): 1, (length, 3 * xs[-1] + 1): -1}
    residual = Counter(g)
    for key, value in h.items():
        residual[key] -= value
    residual = clean(residual)
    gp, hp, rp = [[{(0, 0): 1}] for _ in range(3)]
    for _ in range(4):
        gp.append(multiply(gp[-1], g))
        hp.append(multiply(hp[-1], h))
        rp.append(multiply(rp[-1], residual))
    bernstein, ordinary, full = [], [], []
    for k in range(4):
        total = Fraction(0)
        alternate = Fraction(0)
        ward = Fraction(0)
        for i in range(k + 1):
            left = multiply(b, multiply(gp[i], hp[k - i]))
            base = multiply(rp[i], hp[k - i])
            lb, lr = multiply(b, base), multiply(residual, base)
            for j in range(k + 2):
                right = multiply(gp[j], hp[k + 1 - j])
                degree = i + j
                weight = Fraction(
                    2 * (-1) ** k * comb(k, i) * comb(k + 1, j)
                    * factorial(degree) * factorial(2 * k + 1 - degree),
                    factorial(2 * k + 2),
                )
                total += weight * inner(left, right)
                right2 = multiply(rp[j], hp[k + 1 - j])
                weight2 = Fraction(2 * (-1) ** k * comb(k, i) * comb(k + 1, j),
                                   i + j + 1)
                alternate += weight2 * inner(lb, right2)
                ward += weight2 * inner(lr, right2)
        bernstein.append(total)
        ordinary.append(alternate)
        full.append(ward)
    return bernstein, ordinary, full


def main():
    evidence_parser(__doc__).parse_args()
    check = Checker()
    cases = 0
    identities = True
    for a, c in ((3, 1), (3, -1), (5, 1)):
        for n in (1, 3, 7, 9, 10, 13, 27, 255, 65535):
            xx = orbit(n, 81, a, c)
            for length in (2, 3, 5, 10, 20, 40, 80):
                xs = xx[:length]
                residual = Counter(graph(xs, 2))
                source = Counter(graph(xs, 2))
                source[0, 2 * n] -= 1
                explicit = Counter({(0, 2 * n): 1,
                                    (length, a * xs[-1] + c): -1})
                for t, x in enumerate(xs):
                    residual[t + 1, a * x + c] -= 1
                    source[t + 1, x if x % 2 == 0 else a * x + c] -= 1
                    if t < length - 1 and x % 2 == 0:
                        explicit[t + 1, x] += 1
                        explicit[t + 1, a * x + c] -= 1
                source[length, 2 * xx[length]] += 1
                evens = sum(x % 2 == 0 for x in xs[:-1])
                identities &= (not clean(source) and clean(residual) == clean(explicit)
                               and norm2(residual) == 2 + 2 * evens)
                cases += 1
    check.check("189 complete source identities and residual norms",
                identities and cases == 189)
    for depth in (3, 8, 16, 32, 60):
        xs = orbit(2 ** depth - 1, depth)
        cross = norm2(multiply(graph(xs, 2), graph(xs, 3)))
        check.check(f"depth {depth} marginal and mixed fourth moments",
                    fourth(xs) == 2 * depth ** 2 - depth
                    and cross == depth ** 2 + (depth - 1) * (depth - 2))
    for n, expected in ((6, [0, 0, Fraction(-6, 5), Fraction(1117, 35)]),
                        (7, [0, 0, 0, 12])):
        bernstein, ordinary, full = endpoint_coefficients(n, 5)
        check.check(f"source {n} independent endpoint expansions and full balance",
                    bernstein == ordinary == expected and full == [0] * 4)
    heat = Fraction(1, 10 ** 6)
    for n, length, before, after in ((6, 5, 49, 45), (7, 10, 190, 198)):
        xs = orbit(n, length + 1)
        error = heat ** 3 * length ** 6 / 3
        lead = heat ** 2 * (after - before) / 2
        sign_ok = lead + error < 0 if after < before else lead - error > 0
        check.check(f"source {n} exact shifted-heat sign with full Taylor remainder",
                    len(set(xs)) == length + 1 and fourth(xs[:-1]) == before
                    and fourth(xs[1:]) == after and sign_ok)
    q = {(0, 0): 1, (1, 0): -1, (1, -1): -1, (2, -1): 1}
    for depth in (8, 16, 32, 60, 128, 256):
        xs = orbit(2 ** depth - 1, 3 * depth + 20)
        end = depth
        while xs[end] % 2 == 0:
            end += 1
        values = []
        for cut in (depth, end, end + 1):
            marks = [((x + 1) & -(x + 1)).bit_length() - 1 for x in xs[:cut]]
            values.append(norm2(q) + norm2(multiply(q, graph(marks))))
        check.check(f"depth {depth} full return and next odd row", values == [8, 10, 14])
    return check.finish()


if __name__ == "__main__":
    raise SystemExit(main())
