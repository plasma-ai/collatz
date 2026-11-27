"""Complete actual-meeting checks in the two specified captured-prefix windows."""

from fractions import Fraction
from .common import bind, require


def v2(n):
    require(n > 0, "n > 0")
    return (n & -n).bit_length() - 1


def T(n):
    return (3 * n + 1) // 2 if n % 2 else n // 2


def pi(n):
    require(n > 0 and n % 2, "n > 0 and n % 2")
    j = v2(n + 1)
    v = n + 1 >> j
    while v % 3 == 0:
        j += 1
        v //= 3
    return (j, v)


def rank(x):
    return 2 ** x[0] * x[1]


def qr(n):
    return rank(pi(n >> v2(n)))


def Q(x):
    n = 3 ** x[0] * x[1] - 1
    return pi(n >> v2(n))


def roots(source):
    R = rank(source)
    seen = set()
    while source != (1, 1) and rank(source) >= R:
        require(source not in seen, "source not in seen")
        seen.add(source)
        yield source
        source = Q(source)


def prefix(x, R):
    n = rank(x) - 1
    out = []
    while qr(n) >= R:
        out.append(n)
        n = T(n)
        require(len(out) < 100000, "len(out) < 100000")
    return out


def realizations(x, q0, c):
    j, v = x
    Y = 3**q0 * v - c
    require(Y > 0, "Y > 0")
    states = [(Y, 0, "")]
    for length in range(j):
        k = j - length
        for y, q, word in states if length >= q0 else []:
            i = q - q0
            if i < 0 or y % 2 == 0:
                continue
            c0 = Fraction(2**length * v, 3**i) - y
            require(
                c0 > 0 and c0.denominator == 3**i, "c0 > 0 and c0.denominator == 3 ** i"
            )
            yield (k, i, y, word, c0)
        nxt = []
        for n, q, word in states:
            nxt.append((2 * n, q, "E" + word))
            if n % 3 == 2:
                nxt.append(((2 * n - 1) // 3, q + 1, "O" + word))
        states = nxt


def qclock(n, steps):
    x = pi(n)
    count = 0
    for _ in range(steps):
        was_even = n % 2 == 0
        n = T(n)
        if was_even and n % 2:
            x = Q(x)
            count += 1
            require(x == pi(n), "x == pi(n)")
    if n % 2 == 0:
        x = Q(x)
        count += 1
        require(x == pi(n >> v2(n)), "x == pi(n >> v2(n))")
    return (count, x)


def run(checker):
    bind(checker)
    PHASES = (1, 5, 7, 10, 17, 25, 37, 55, 82, 41, 61, 91, 136, 68, 34)
    results = []
    for source in ((16, 28223), (24, 1104508127)):
        R = rank(source)
        tests = matches = nonclass = certificates = 0
        paying = []
        nonclass_examples = []
        macro_sites = []
        root_list = list(roots(source))
        for root_clock, x in enumerate(root_list):
            j, v = x
            values = prefix(x, R)
            for q0 in range(j):
                for c in PHASES:
                    Y0 = 3**q0 * v - c
                    if Y0 <= 0:
                        continue
                    tests += 1
                    Y, h, hit, suffix = (Y0, j - q0, None, "")
                    for a in range(j, len(values)):
                        X = values[a]
                        if X == Y:
                            hit = (a, X, h, suffix)
                            break
                        if h == 1 and X == 3 * Y + 2:
                            k_macro = v2(Y + 8)
                            if k_macro >= 7:
                                num = 3**k_macro * (Y + 8) + 295 * 2**k_macro
                                if num % 2 ** (k_macro + 11) == 0:
                                    smaller = [
                                        p
                                        for _, _, p, _, _ in realizations(x, q0, c)
                                        if rank(pi(p)) < R
                                    ]
                                    macro_sites.append(
                                        {
                                            "root_clock": root_clock,
                                            "root": x,
                                            "q0": q0,
                                            "c": c,
                                            "aligned_clock": a,
                                            "k": k_macro,
                                            "whole_macro_before_payment": a
                                            + k_macro
                                            + 11
                                            < len(values),
                                            "smaller_realizations": smaller,
                                        }
                                    )
                        ex, ey = (X % 2, Y % 2)
                        h += ex - ey
                        suffix += "O" if ey else "E"
                        Y = T(Y)
                    if hit is None:
                        continue
                    matches += 1
                    a, meeting, h, suffix = hit
                    if h != 0:
                        nonclass += 1
                        if len(nonclass_examples) < 10:
                            nonclass_examples.append(
                                (root_clock, x, q0, c, a, h, meeting)
                            )
                    for k, i, p, word, c0 in realizations(x, q0, c):
                        certificates += 1
                        z = p
                        for bit in word + suffix:
                            require(
                                (z % 2 == 1) == (bit == "O"),
                                "(z % 2 == 1) == (bit == 'O')",
                            )
                            z = T(z)
                        require(z == meeting, "z == meeting")
                        qa, meet_a = qclock(rank(x) - 1, a)
                        qb, meet_b = qclock(p, len(word + suffix))
                        require(
                            meet_a == meet_b and rank(meet_a) >= R,
                            "meet_a == meet_b and rank(meet_a) >= R",
                        )
                        Rp = rank(pi(p))
                        if Rp < R:
                            paying.append(
                                {
                                    "root_clock": root_clock,
                                    "root": x,
                                    "q0": q0,
                                    "c": c,
                                    "h": h,
                                    "k": k,
                                    "i": i,
                                    "p": p,
                                    "c0": str(c0),
                                    "p_rank": Rp,
                                    "meeting": meeting,
                                    "literal_clocks": [a, len(word + suffix)],
                                    "quotient_clocks": [root_clock + qa, qb],
                                    "incoming_word": word + suffix,
                                    "factor_guard": 9 * Rp <= 8 * R,
                                }
                            )
        results.append(
            {
                "source": source,
                "roots": len(root_list),
                "tests": tests,
                "first_aligned_matches": matches,
                "nonclass_matches": nonclass,
                "certificates": certificates,
                "paying": paying,
                "nonclass_examples": nonclass_examples,
                "closed_macro_sites": macro_sites,
            }
        )
    expected = [(21, 1005, 68, 37), (22, 1380, 97, 48)]
    for row, expected_row in zip(results, expected, strict=True):
        require(
            tuple(
                (
                    row[key]
                    for key in (
                        "roots",
                        "tests",
                        "first_aligned_matches",
                        "certificates",
                    )
                )
            )
            == expected_row,
            "captured-prefix scope census",
        )
        require(
            row["nonclass_matches"] == 0
            and (not row["paying"])
            and (not row["closed_macro_sites"]),
            "stated finite exclusions",
        )
    return results
