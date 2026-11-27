"""Finite checks of transport, partial-tail fibers, and primitive fractionality."""

from fractions import Fraction as F

from .common import T, check, fwd, finv, rank
from .cuts import cut
from .balance import stats, timed
from .primitive_family import pi


def transport():
    roots = (-1, -5, -7, -10)
    for h in range(1, 7):
        for g in range(-19, 20, 2):
            old = cut(F(g, 2**h), roots)
            even = cut(F(g, 2 ** (h + 1)), roots)
            odd = cut(F(3 * g + 2**h, 2 ** (h + 1)), roots)
            check(
                all(x["status"] == "complete" for x in (old, even, odd)),
                "complete transport calibration",
            )
            for z in roots:
                before = {x["k"] for x in old["hits"] if x["root"] == z}
                after_e = {x["k"] for x in even["hits"] if x["root"] == z}
                after_o = {x["k"] - 1 for x in odd["hits"] if x["root"] == z}
                check(
                    before <= after_e and before <= after_o,
                    "reachable count differences persist under actual-letter transport",
                )
    # Cofactor stabilization is checked on the SAME integer, including its tail.
    n, c, ell = 75, 5, 1
    z = fwd(n, "OOEOE")
    g, h, q = -7, 1, 0
    for _ in range(30):
        residue = -g * pow(3 ** (2 * ell + 1 + q), -1, 2**h) % 2**h
        check(residue == c % 2**h, "unchanged original binary residue")
        if h >= 3:
            check(residue == 5, "fixed cofactor despite all-clock minus-one exclusion")
        if z % 2:
            g = 3 * g + 2**h
            q += 1
        z = T(z)
        h += 1
    # Only ODD partial tails are in the same fiber; the even j=0 cut is separate.
    for c in (5, 17, 1175):
        for s in range(1, 13):
            canonical = 2**s * c - 1
            for j in range(1, s + 1):
                p = 2**j * 3 ** (s - j) * c - 1
                check(
                    pi(p) == pi(canonical) and rank(p) == 2**s * c,
                    "odd partial minus-one tail canonicalizes to the same fiber",
                )
                check(
                    fwd(canonical, "O" * (s - j)) == p,
                    "literal partial-tail canonicalization",
                )
            even_cut = 3**s * c - 1
            check(
                even_cut % 2 == 0,
                "zero-length tail is an even cut, not an odd fiber representative",
            )


def bounded_spectrum_75():
    n, c, B = 75, 5, 4
    hn = stats(n)["H"]
    expected = {1: {2, 3, 5, 7}, 2: {3, 5, 13}, 3: {7}}
    for s in range(1, 4):
        roots = set()
        for x in range(1, 3**s * c):
            st = stats(x)
            if st["H"] != hn - B + 2 * s:
                continue
            root = 3**s * c - x
            roots.add(root)
            h = max(st["tau"], stats(n)["tau"] - B, 1)
            nn, nk = timed(n, B + h)
            xx, xk = timed(x, h)
            check(
                nn[-1] == xx[-1] and nk[-1] - xk[-1] == s,
                "all-negative-root spectrum witness",
            )
            word = "".join("O" if y % 2 else "E" for y in xx[:-1])
            gamma = F(nn[-1]) - F(3 ** nk[-1] * c, 2**h)
            check(
                finv(gamma, word[::-1]) == -root,
                "negative-root spectrum rational replay",
            )
        check(
            roots == expected[s],
            "complete negative-root spectrum at bounded remaining exponent",
        )


def primitive_words(cases):
    n, c, B = cases["primitive_original"], 1175, 10
    original = [n]
    for _ in range(26):
        original.append(T(original[-1]))
    for row in cases["canonical_heads"]:
        p, word = row["p"], row["word"]
        values = [p]
        for ch in word:
            check((ch == "O") == bool(values[-1] % 2), "primitive input word parity")
            values.append(T(values[-1]))
        check(values[-1] == original[4], "primitive common endpoint")
        check(
            set(values).isdisjoint(original[:4]) and len(set(values)) == len(values),
            "primitive word has no padding or earlier original intersection",
        )
        e, b = B + len(word) - 4, word.count("O") - 3
        numerator = 2**e * c - 3**b * p
        check(
            e >= 0 and b > 0 and numerator > 0 and numerator % 3 != 0,
            "genuine negative fractional terminal denominator",
        )
        gamma = F(-7)
        check(
            finv(gamma, word[::-1]) == -F(numerator, 3**b),
            "primitive terminal shadow replay",
        )
        ns, ps = stats(n), stats(p)
        check(
            ns["H"] - ps["H"] == B - e + 2 * b,
            "unequal-odd-count cocycle for the actual primitive pair",
        )
        check(rank(p) < n + 1, "primitive companion lowers original rank")
    # Independent padding can create a negative fraction after known termination.
    check(
        fwd(75, "OOEO" + "E" * 7) == fwd(1, "OE" * 4) == 1, "cycle padding calibration"
    )
    check(
        finv(F(-7, 128), "EO" * 4) == -F(7, 3),
        "padding is fractional but not an early certificate",
    )
    for n in (75, 2571, 1203195):
        x, p = 2 * n + 1, (8 * n + 3) // 3
        z = fwd(n, "OOEO")
        check(
            fwd(x, "OOOEE") == fwd(p, "OEOOOEE") == z,
            "literal first-excess fractional entry",
        )
        check(
            (9 * rank(p) < 8 * (n + 1)) == (n == 2571),
            "first-excess payment retains the original rank threshold",
        )
    for a, c in ((3, -1), (5, 1)):
        check(
            T(1203195, a, c) % 2 == 0,
            "primitive forward word fails its second O on the native control",
        )
