"""Odd-only repair of polynomial interpolation and its finite consumer."""

from fractions import Fraction as F
from itertools import combinations
from math import comb
from .folding import orbit, parity, step


def v3(x):
    x = F(x)
    if not x:
        raise AssertionError("Exact check failed: x")
    a, b = (abs(x.numerator), x.denominator)
    r = 0
    while a % 3 == 0:
        r += 1
        a //= 3
    while b % 3 == 0:
        r -= 1
        b //= 3
    return r


def odd_step(x, m=3, c=1):
    if not parity(x):
        raise AssertionError("Exact check failed: parity(x)")
    y = step(x, m, c)
    a = 1
    while not parity(y):
        y /= 2
        a += 1
    return (y, a)


def odd_cycle(x, m=3, c=1):
    pre, cyc = orbit(x, m, c)
    if not not pre:
        raise AssertionError("Exact check failed: not pre")
    odds = [y for y in cyc if parity(y)]
    if not all(
        (odd_step(y, m, c)[0] == odds[(i + 1) % len(odds)] for i, y in enumerate(odds))
    ):
        raise AssertionError(
            "Exact check failed: all((odd_step(y, m, c)[0] == odds[(i + 1) % len(odds)] for i, y in enumerate(odds)))"
        )
    return odds


def nonexpansion_failures(cyc):
    failures = []
    for i, x in enumerate(cyc):
        for j in range(i + 1, len(cyc)):
            a, b = (
                v3(x - cyc[j]),
                v3(cyc[(i + 1) % len(cyc)] - cyc[(j + 1) % len(cyc)]),
            )
            if b < a:
                failures.append(
                    [
                        str(x),
                        str(cyc[j]),
                        str(cyc[(i + 1) % len(cyc)]),
                        str(cyc[(j + 1) % len(cyc)]),
                        a,
                        b,
                    ]
                )
    return failures


def poly_mul(p, q):
    r = [F(0)] * (len(p) + len(q) - 1)
    for i, a in enumerate(p):
        for j, b in enumerate(q):
            r[i + j] += a * b
    return r


def interpolate(cyc):
    result = [F(0)] * len(cyc)
    for i, x in enumerate(cyc):
        p, d = ([F(1)], F(1))
        for j, y in enumerate(cyc):
            if i != j:
                p = poly_mul(p, [-y, 1])
                d *= x - y
        for j, a in enumerate(p):
            result[j] += cyc[(i + 1) % len(cyc)] * a / d
    for i, x in enumerate(cyc):
        if not sum((a * x**j for j, a in enumerate(result))) == cyc[(i + 1) % len(cyc)]:
            raise AssertionError(
                "Exact check failed: sum((a * x ** j for j, a in enumerate(result))) == cyc[(i + 1) % len(cyc)]"
            )
    return result


def all_words(r):
    for total in range(r, 2 * r + 1):
        for cuts in combinations(range(1, total), r - 1):
            endpoints = (0,) + cuts + (total,)
            yield tuple((endpoints[i + 1] - endpoints[i] for i in range(r)))


def decode_odds(word):
    total, b = (0, 0)
    for a in word:
        b = 3 * b + 2**total
        total += a
    return F(b, 2**total - 3 ** len(word))


def collect():
    out = {"controls": [], "finite_consumer": []}
    cases = [
        (3, -1, F(5)),
        (3, -1, F(17)),
        (5, 1, F(13)),
        (5, 1, F(17)),
        (3, 1, F(1)),
        (3, 1, F(19, 5)),
        (3, 1, F(5, 7)),
    ]
    for m, c, x in cases:
        cyc = odd_cycle(x, m, c)
        coeffs = interpolate(cyc)
        failures = nonexpansion_failures(cyc)
        out["controls"].append(
            {
                "m": m,
                "c": c,
                "start": str(x),
                "odd_cycle": list(map(str, cyc)),
                "valuations": [odd_step(y, m, c)[1] for y in cyc],
                "failures": failures,
                "interpolation_coefficients": list(map(str, coeffs)),
                "coefficients_in_Z3": all((a.denominator % 3 for a in coeffs)),
            }
        )
        if failures:
            if not any((a.denominator % 3 == 0 for a in coeffs)):
                raise AssertionError(
                    "Exact check failed: any((a.denominator % 3 == 0 for a in coeffs))"
                )
    path = [F(27)]
    while path[-1] != 1:
        path.append(odd_step(path[-1])[0])
    if not (F(31) in path and F(121) in path):
        raise AssertionError("Exact check failed: F(31) in path and F(121) in path")
    if not (odd_step(31)[0], odd_step(121)[0]) == (47, 91):
        raise AssertionError(
            "Exact check failed: (odd_step(31)[0], odd_step(121)[0]) == (47, 91)"
        )
    if not v3(F(121) - 31) > v3(F(91) - 47):
        raise AssertionError("Exact check failed: v3(F(121) - 31) > v3(F(91) - 47)")
    out["actual_odd_path"] = list(map(str, path))
    out["actual_odd_conflict"] = [31, 121, 47, 91]
    for r in (1, 2, 3, 4, 6, 9):
        count, found = (0, [])
        for w in all_words(r):
            count += 1
            x = decode_odds(w)
            if x > 0 and x.denominator == 1:
                y = x
                for a in w:
                    z, actual_a = odd_step(y)
                    if not a == actual_a:
                        raise AssertionError("Exact check failed: a == actual_a")
                    y = z
                if not y == x:
                    raise AssertionError("Exact check failed: y == x")
                found.append([w, str(x)])
        if not count == comb(2 * r, r):
            raise AssertionError("Exact check failed: count == comb(2 * r, r)")
        if not found == [[(2,) * r, "1"]]:
            raise AssertionError("Exact check failed: found == [[(2,) * r, '1']]")
        out["finite_consumer"].append(
            {"odd_length": r, "words": count, "integral_positive": found}
        )
    return out
