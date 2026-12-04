"""Exact first tests of the fixed-window Terras-lattice repair.

Integer and rational arithmetic only. These are finite diagnostics;
the accompanying mathematical pages give the universal arguments.
"""

from fractions import Fraction
from itertools import product
from math import isqrt

from .checks import check


def step(x, mult=3, add=1, mahler=False):
    if mahler:
        return (3 * x + (x & 1)) // 2
    return (mult * x + add) // 2 if x & 1 else x // 2


def orbit(m, n, **kwargs):
    xs = [m]
    for _ in range(n):
        xs.append(step(xs[-1], **kwargs))
    return xs


def residue(word, mult=3, add=1, mahler=False):
    a, c = (1, 0)
    for j, e in enumerate(word):
        k = mult if e or mahler else 1
        a *= k
        c = k * c + add * e * (1 << j)
    mod = 1 << len(word)
    return -c * pow(a, -1, mod) % mod


def dot(a, b):
    return sum((x * y for x, y in zip(a, b)))


def price(g, y):
    return sum((abs(a) * b for a, b in zip(g, y)))


def small_pair(qi, qj, mod):
    """Pigeonhole witness: (K+1)^2 > mod pairs in mod buckets."""
    k = isqrt(mod)
    seen = {}
    for a in range(k + 1):
        for c in range(k + 1):
            z = (a * qi + c * qj) % mod
            if z in seen:
                aa, cc = seen[z]
                return (a - aa, c - cc)
            seen[z] = (a, c)
    raise AssertionError("Pigeonhole violated")


def wrong_r_counterexample():
    rows = []
    y = (4, 2, 1)
    for b in (8, 10, 12, 20, 40, 100):
        mod = 1 << b
        tape = [0, 0] + [1] * (b + 4)
        r = tuple((residue(tape[j : j + b]) for j in range(3)))
        check(r == tuple((mod - v for v in y)), "r == tuple((mod - v for v in y))")
        check(9 * mod * max(y) ** 2 < mod**2, "9 * mod * max(y) ** 2 < mod ** 2")
        check(r[0] * y[1] != r[1] * y[0], "r[0] * y[1] != r[1] * y[0]")
        for g in product(range(-4, 5), repeat=3):
            check(
                dot(g, r) == mod * sum(g) - dot(g, y),
                "dot(g, r) == mod * sum(g) - dot(g, y)",
            )
            if dot(g, r) % mod == 0 and price(g, y) < mod:
                check(dot(g, y) == 0, "dot(g, y) == 0")
        short = (1, -3, 2)
        check(
            dot(short, r) == dot(short, y) == sum(short) == 0,
            "dot(short, r) == dot(short, y) == sum(short) == 0",
        )
        rows.append(
            {
                "b": b,
                "r": r,
                "y": y,
                "cheap_rank": 1,
                "second_weighted_minimum_lower": mod,
            }
        )
    check(residue([1] * 12) == (1 << 12) - 1, "residue([1] * 12) == (1 << 12) - 1")
    check(1 + ((1 << 12) - 1) == 1 << 12, "1 + ((1 << 12) - 1) == 1 << 12")
    check(1 + y[2] == 2, "1 + y[2] == 2")
    yp = (4, 2, 1, 2)
    rp = tuple((residue(([0, 0] + [1] * 16)[j : j + 12]) for j in range(4)))
    g = (0, 0, 1, -1)
    check(dot(g, rp) % (1 << 12) == 0, "dot(g, rp) % (1 << 12) == 0")
    check(
        dot(g, yp) == -1 and price(g, yp) == 3, "dot(g, yp) == -1 and price(g, yp) == 3"
    )
    return rows


def rational_projective_fixtures():
    rows = []
    for alpha, c in (
        (Fraction(-1), Fraction(1)),
        (Fraction(3, 5), Fraction(2)),
        (Fraction(4, 3), Fraction(4)),
        (Fraction(4, 3), Fraction(1)),
    ):
        v = (4, 2, 1)
        b, mod = (12, 1 << 12)
        aa = alpha.numerator * pow(alpha.denominator, -1, mod) % mod
        r = tuple((aa * z % mod for z in v))
        y = tuple((c * z for z in v))
        s = 0
        an = abs(alpha.numerator)
        while an % 2 == 0:
            s += 1
            an //= 2
        g = (0, 0, 1 << b - s)
        check(dot(g, r) % mod == 0, "dot(g, r) % mod == 0")
        check(price(g, y) == c * (1 << b - s), "price(g, y) == c * (1 << b - s)")
        rows.append(
            {
                "alpha": str(alpha),
                "c": str(c),
                "v2_alpha": s,
                "nonzero_price": str(price(g, y)),
                "cheap": price(g, y) < mod,
            }
        )
    return rows


def fixed_source_tests():
    rows = []
    for mult, add, mahler, starts in (
        (3, 1, False, (27, 31)),
        (3, -1, False, (5,)),
        (5, 1, False, (7,)),
        (3, 1, True, (1, 27)),
    ):
        for m in starts:
            xs = orbit(m, 220, mult=mult, add=add, mahler=mahler)
            tape = [x & 1 for x in xs]
            for h in (22, 55, 100, 200):
                b = h - 2
                mod = 1 << b
                rr = [residue(tape[j : j + b], mult, add, mahler) for j in range(3)]
                check(
                    rr == [x % mod for x in xs[:3]], "rr == [x % mod for x in xs[:3]]"
                )
                for g in product(range(-3, 4), repeat=3):
                    if dot(g, rr) % mod == 0 and price(g, xs[:3]) < mod:
                        check(dot(g, xs[:3]) == 0, "dot(g, xs[:3]) == 0")
                for j in range(3):
                    rt = rr[j] if rr[j] <= mod // 2 else rr[j] - mod
                    if xs[j] + abs(rt) < mod:
                        check(xs[j] - rt == 0, "xs[j] - rt == 0")
                rows.append(
                    {
                        "map": "Mahler" if mahler else f"{mult}x{add:+d}",
                        "m": m,
                        "H": h,
                        "residues": rr,
                        "endpoint_bits": xs[h].bit_length(),
                    }
                )
    return rows


def synthetic_pole_tests():
    rows = []
    for word, pole, m, times in (([1, 1, 0], -5, 27, (0, 1)), ([1], -1, 31, (0, 1))):
        tape = word * 100
        yy = [Fraction(m)]
        for e in tape:
            yy.append((3**e * yy[-1] + e) / 2)
        for b in (12, 16):
            mod = 1 << b
            r = [residue(tape[j : j + b]) for j in times]
            g = small_pair(*r, mod)
            value = dot(g, [yy[j] for j in times])
            cost = price(g, [yy[j] for j in times])
            check(dot(g, r) % mod == 0, "dot(g, r) % mod == 0")
            check(cost < mod and value != 0, "cost < mod and value != 0")
            rows.append(
                {
                    "word": word,
                    "source_2adic": pole,
                    "m_real": m,
                    "b": b,
                    "row": g,
                    "value": str(value),
                    "price": str(cost),
                }
            )
    return rows


def translated_all_odd():
    rows = []
    for h in (22, 55, 100):
        m = (1 << h) - 1
        xs = orbit(m, h + 2)
        check(all((x & 1 for x in xs[:h])), "all((x & 1 for x in xs[:h]))")
        mod = 1 << h
        check((residue([1] * h) + 1) % mod == 0, "(residue([1] * h) + 1) % mod == 0")
        check(m + 1 == mod, "m + 1 == mod")
        rows.append({"H": h, "m_plus_1": m + 1, "threshold": mod})
    return rows


def v2(z):
    z = abs(z)
    check(z, "z")
    return (z & -z).bit_length() - 1


def ordered_vandermonde_tests():
    rows = []
    for m in (27, 31, 77671):
        xs = orbit(m, 230)
        tape = [x & 1 for x in xs]
        for h in (22, 55, 100, 200):
            yy = xs[: h + 1]
            if len(set(yy)) < len(yy):
                rows.append({"m": m, "H": h, "zero": True})
                continue
            val = 0
            odd_product = 1
            max_lcp = 0
            for j in range(1, len(yy)):
                for i in range(j):
                    dd = abs(yy[j] - yy[i])
                    k = v2(dd)
                    check(
                        tape[i : i + k] == tape[j : j + k],
                        "tape[i:i + k] == tape[j:j + k]",
                    )
                    check(tape[i + k] != tape[j + k], "tape[i + k] != tape[j + k]")
                    val += k
                    max_lcp = max(max_lcp, k)
                    odd_product *= dd >> k
            rows.append(
                {
                    "m": m,
                    "H": h,
                    "zero": False,
                    "valuation_2": val,
                    "odd_part_bits": odd_product.bit_length(),
                    "max_lcp": max_lcp,
                    "max_value": max(yy),
                }
            )
    return rows


def normalized_vandermonde_test():
    out = []
    for m, tape in (
        (27, [x & 1 for x in orbit(27, 100)]),
        (31, [x & 1 for x in orbit(31, 100)]),
        (27, [1, 1, 0] * 40),
    ):
        odd_times = [i for i, e in enumerate(tape) if e][:25]
        theta = [Fraction(m)]
        theta_other = [Fraction(m + 1000)]
        for j, a in enumerate(odd_times):
            increment = Fraction(1 << a, 3 ** (j + 1))
            theta.append(theta[-1] + increment)
            theta_other.append(theta_other[-1] + increment)
        value = Fraction(1)
        value_other = Fraction(1)
        val2, den3 = (0, 0)
        for j in range(1, len(theta)):
            for i in range(j):
                delta = theta[j] - theta[i]
                check(delta > 0, "delta > 0")
                check(delta.denominator == 3**j, "delta.denominator == 3 ** j")
                check(
                    v2(delta.numerator) == odd_times[i],
                    "v2(delta.numerator) == odd_times[i]",
                )
                value *= delta
                value_other *= theta_other[j] - theta_other[i]
                val2 += odd_times[i]
                den3 += j
        check(value == value_other, "value == value_other")
        check(v2(value.numerator) == val2, "v2(value.numerator) == val2")
        check(value.denominator == 3**den3, "value.denominator == 3 ** den3")
        out.append(
            {
                "source": m,
                "prefix": tape[:12],
                "odd_count": len(odd_times),
                "valuation_2": val2,
                "denominator_exponent_3": den3,
                "odd_numerator_bits": (value.numerator >> val2).bit_length(),
                "source_translation_invariant": True,
            }
        )
    return out


def dyadic_sign_suffix_test():
    checks = 0
    words = {1: "110", -1: "1110110"}
    for eps in product((-1, 1), repeat=7):
        signs = []
        for n in range(1 << 7):
            value = -1
            for j, e in enumerate(eps):
                if n >> j & 1:
                    value *= e
            signs.append(value)
        for k, e in enumerate(eps):
            if e != 1 or k < 3:
                continue
            q = 1 << k
            check(signs[:q] == signs[q : 2 * q], "signs[:q] == signs[q:2 * q]")
            for a in (0, 1, 5):
                c = sum((len(words[t]) for t in signs[:a]))
                h = sum((len(words[t]) for t in signs[:q]))
                text = "".join((words[t] for t in signs[a : 2 * q]))
                check(
                    text[: h - c] == text[h : h + h - c],
                    "text[:h - c] == text[h:h + h - c]",
                )
                checks += 1
    for low in product((-1, 1), repeat=3):
        eps = low + (-1,) * 5
        signs = []
        for n in range(256):
            value = 1
            for j, e in enumerate(eps):
                if n >> j & 1:
                    value *= e
            signs.append(value)
        for n in range(32):
            thue = (-1) ** n.bit_count()
            check(
                signs[8 * n : 8 * n + 8] == [x * thue for x in signs[:8]],
                "signs[8 * n:8 * n + 8] == [x * thue for x in signs[:8]]",
            )
            checks += 1
    return {"checks": checks, "unequal_code_words": words}
