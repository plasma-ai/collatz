"""Finite exact coefficient and native endpoint certificates for both alphabets."""

from fractions import Fraction as F
from itertools import product

from .checks import require

A = (1, 2)
B = (1, 2, 4)


def affine(word, base=3):
    slope, offset = F(1), F(0)
    for e in word:
        slope, offset = base * slope / 2**e, (base * offset + 1) / 2**e
    return slope, offset


def after(first, second):
    return second[0] * first[0], second[0] * first[1] + second[1]


def productions(word, initial=(F(1), F(0))):
    slope, offset = initial
    result = []
    for e in word:
        slope, offset = 3 * slope, 3 * offset + 1
        result.append((slope, offset))
        slope, offset = slope / 2**e, offset / 2**e
    return result


def bound(word, initial, ceiling, floor, label):
    terms = productions(word, initial)
    require(
        all(
            a <= ceiling[0] and (ceiling[0] - a) * floor + ceiling[1] - b >= 0
            for a, b in terms
        ),
        label,
    )
    return terms


def native(x, word):
    for e in word:
        require(
            x.denominator == 1 and x > 0 and x.numerator % 2 == 1,
            "positive odd native label",
        )
        z = 3 * x + 1
        require(
            (z.numerator & -z.numerator).bit_length() - 1 == e, "exact native exponent"
        )
        x = z / 2**e
    require(
        x.denominator == 1 and x.numerator % 2 == 1, "positive word ends at odd integer"
    )
    return x


def finite_source(word):
    """Realize an incoming A and outgoing word+A; no closed source asserted."""
    # A inverse is (8x-5)/9. Its integrality requires x=4 modulo 9.
    extended = word + A
    n, total = len(extended), sum(extended)
    _, offset = affine(extended)
    numerator = int(offset * 2**total)
    modulus = 2 ** (total + 1)
    residue = ((2**total - numerator) * pow(3**n, -1, modulus)) % modulus
    x = residue + modulus * ((4 - residue) * pow(modulus, -1, 9) % 9)
    # Keep the ordinary finite witness well inside the positive height domain.
    x += 9 * modulus
    predecessor = F(8 * x - 5, 9)
    require(native(predecessor, A) == x, "actual incoming A")
    native(F(x), extended)
    return F(x)


def run():
    for word in ((1, 2, 1, 2, 2), (1, 2, 1, 2, 1, 2, 2)):
        slope, offset = affine(word)
        ceiling = (F(16, 3) * slope, F(16, 3) * offset - F(4, 3))
        terms = bound(word, (F(1), F(0)), ceiling, F(319, 13),
                      'P/Q complete endpoint envelope')
        require(ceiling in terms, 'P/Q complete endpoint maximum attained')
    for r in range(3, 9):
        w = F(8**r)
        x = 48 * w - 5
        end = native(x, A * r)
        target_end = native(34 * w - 3, (3,) + (1,) * (3 * r - 3))
        require(
            (target_end + 1) / (end + 5) == F(17, 8) * 3 ** (r - 3),
            "forced K ladder exact endpoint ratio",
        )
        require(
            3 * target_end + 1 > (9 * end + 5) / 2,
            "forced K placement overshoots at source maximum",
        )
    h = (F(71, 72), F(-5, 72))
    g = (F(71, 27), F(-2, 27))
    rows = ((A, A, h, h), (B, (2, 2), h, g), (B, (2, 3, 2), g, g), (A, (2, 2, 2), g, h))
    for source, target, start, end in rows:
        require(
            after(start, affine(target)) == after(affine(source), end),
            "A/B exact affine state row",
        )
    require(after((F(48), F(-5)), affine(A)) == (F(54), F(-5)), "A cut lattice")
    require(after((F(48), F(-5)), affine(B)) == (F(81, 8), F(-7, 8)), "B cut lattice")
    require(
        next(w for w in range(47, 1200, 128) if w % 9 == 0) == 1071,
        "least actual B-run input lattice point",
    )
    for word in (A, B, (1, 2, 5), (1, 2, 6)):
        terms = bound(
            word, (F(1), F(0)), (F(9, 2), F(5, 2)), 1, "source complete macro envelope"
        )
        require((F(9, 2), F(5, 2)) in terms, "source maximum attained")
    for word in ((2, 2, 2, 3, 2), (2, 2, 2, 2, 2)):
        bound(
            word,
            h,
            (F(71, 24), F(19, 24)),
            43,
            "every A/B excursion production bounded on half-line",
        )
    require(
        productions(A, h) == [(F(71, 24), F(19, 24)), (F(71, 16), F(35, 16))],
        "neutral A/B production formulas",
    )
    require(
        after(affine(B), affine(A)) == (F(243, 1024), F(847, 1024)),
        "maximum cannot follow a single A after B",
    )
    endpoint_inverse = (F(8, 9), F(-5, 9))
    require(
        after(endpoint_inverse, productions(A, h)[1]) == (F(71, 18), F(-5, 18)),
        "A/B exact global maximum attained",
    )
    for q in range(1, 9):
        for r in range(1, 5):
            source = B * q + A * r
            target = (2, 2) + (2, 3, 2) * (q - 1) + (2, 2, 2) + A * (r - 1)
            require(
                (len(target), sum(target)) == (len(source), sum(source)),
                "A/B exact row counts",
            )
            require(
                after(h, affine(target)) == after(affine(source), h),
                "A/B arbitrary-run identity calibration",
            )
            x = finite_source(source)
            y = native(h[0] * x + h[1], target)
            z = native(x, source)
            require(y == h[0] * z + h[1], "A/B ordinary finite endpoint realization")

    h = (F(23, 24), F(-5, 24))
    gs = {e: (F(23 * 2 ** (e - 4), 9), F(1, 9)) for e in (5, 6)}
    cs = {5: (1, 6, 1), 6: (3, 5, 1)}
    ds = {5: (1, 4, 2), 6: (3, 3, 2)}
    require(after(h, affine(A)) == after(affine(A), h), "mixed neutral A identity")
    for e in (5, 6):
        require(
            after(h, affine((3, 1))) == after(affine((1, 2, e)), gs[e]), "mixed B entry"
        )
        require(after(gs[e], affine(ds[e])) == after(affine(A), h), "mixed B exit")
        require(
            after(affine((1, 2, e)), gs[e]) == (F(69, 128), F(73, 128)),
            "mixed loop input independent of exponent",
        )
        for f in (5, 6):
            require(
                after(gs[e], affine(cs[e])) == after(affine((1, 2, f)), gs[f]),
                "previous-letter mixed loop identity",
            )
        for tail in (cs[e], ds[e]):
            bound(
                (3, 1) + tail,
                h,
                (F(23, 8), F(3, 8)),
                43,
                "every mixed excursion production bounded on half-line",
            )
    require(
        productions(A, h) == [(F(23, 8), F(3, 8)), (F(69, 16), F(25, 16))],
        "mixed neutral A production formulas",
    )
    require(
        after(endpoint_inverse, productions(A, h)[1]) == (F(23, 6), F(-5, 6)),
        "mixed exact global maximum attained",
    )
    require(
        after(affine((1, 2, 5)), affine(A)) == (F(243, 2048), F(1487, 2048)),
        "mixed maximum cannot follow single A",
    )
    require(
        after(h, affine((3, 1), 5)) != after(affine((1, 2, 5), 5), gs[5]),
        "mixed coefficient-five transfer fails",
    )
    for q in range(1, 5):
        for indices in product((5, 6), repeat=q):
            for r in (1, 3):
                source = sum(((1, 2, e) for e in indices), ()) + A * r
                target = (
                    (3, 1)
                    + sum((cs[e] for e in indices[:-1]), ())
                    + ds[indices[-1]]
                    + A * (r - 1)
                )
                require(
                    (len(target), sum(target)) == (len(source), sum(source)),
                    "mixed row exact type",
                )
                require(
                    after(h, affine(target)) == after(affine(source), h),
                    "mixed arbitrary-run identity calibration",
                )
                x = finite_source(source)
                y = native(h[0] * x + h[1], target)
                z = native(x, source)
                require(
                    y == h[0] * z + h[1], "mixed ordinary finite endpoint realization"
                )
