"""Exact seam identities, all-type phase quotients, and original controls."""

import random
from fractions import Fraction as F
from math import gcd

from flint import ctx, fmpq, fmpq_poly

from .checks import require
from .ring import necklaces, orbit
from .seam_words import (
    edited_word,
    orbit_odd,
    rational_cycle,
    seam_numerator,
    word_from_gaps,
)

ctx.threads = 1


def phases(word, m=3, s=1):
    D, nums = orbit(word, m)
    return [F(s * n, D) for n in nums]


def beta(gaps, b):
    k = len(gaps)
    L = [0]
    for a in gaps:
        L.append(L[-1] + a)
    return sum(
        (
            (
                sum((2 ** L[i] * 3 ** (k - 1 - i) for i in range(j)))
                - 2 ** L[j] * 3 ** (k - j)
            )
            * 4**t
            * 3 ** (len(b) - 1 - t)
            for t, j in enumerate(b)
        )
    )


def seams():
    rng = random.Random(90211)
    checked = 0
    for _ in range(2000):
        k = rng.randrange(1, 10)
        gaps = [rng.randrange(1, 6) for _ in range(k)]
        p = sum(gaps)
        if 2**p < 3**k:
            continue
        s = rng.choice([-7, -1, 1, 5, 13, 235])
        w = word_from_gaps(gaps)
        n = orbit_odd(w, rational_cycle(w, 3, s), 3, s)
        b = sorted((rng.randrange(k) for _ in range(rng.randrange(1, 7))))
        r = len(b)
        D = 2**p - 3**k
        Dr = 4**r * 2**p - 3 ** (k + r)
        S = sum((2 ** sum(gaps[:i]) * 3 ** (k - 1 - i) for i in range(k)))
        T = seam_numerator(gaps, n, b, s)
        bt = beta(gaps, b)
        y = rational_cycle(edited_word(gaps, b), 3, s)
        require(
            y == n[0] - T / Dr == F(s * (4**r * S - bt), Dr),
            "y == n[0] - T / Dr == F(s * (4 ** r * S - bt), Dr)",
        )
        require(
            T == 3**k * (4**r - 3**r) * n[0] + s * bt,
            "T == 3 ** k * (4 ** r - 3 ** r) * n[0] + s * bt",
        )
        require(
            gcd(3**k * (4**r - 3**r), Dr) == gcd(4**r - 3**r, D),
            "gcd(3 ** k * (4 ** r - 3 ** r), Dr) == gcd(4 ** r - 3 ** r, D)",
        )
        require(
            Dr // gcd(4**r - 3**r, D) > 2**p, "Dr // gcd(4 ** r - 3 ** r, D) > 2 ** p"
        )
        checked += 1
    require(checked == 1905, "deterministic signed seam domain")
    return {"signed_seam_instances": checked}


def all_type_ring():
    count = pairs = 0
    for k in range(1, 7):
        for p in range(k + 1, 2 * k + 1):
            data = []
            for w in necklaces(p, k):
                D, ns = orbit(w)
                loc = [j for j, c in enumerate(w) if c == "1"]
                cs = [0] * k
                us = [fmpq(0)] * k
                for i, j in enumerate(loc):
                    cs[k - 1 - i] = 2**j
                    us[k - 1 - i] = fmpq(2**j * ns[j], D)
                f = fmpq_poly([-(2**p)] + [0] * (k - 1) + [1])
                U = fmpq_poly(us)
                require(
                    fmpq_poly([-3, 1]) * U % f == fmpq_poly(cs),
                    "fmpq_poly([-3, 1]) * U % f == fmpq_poly(cs)",
                )
                data.append((w, U))
                count += 1
            for i, (_, u) in enumerate(data):
                for _, v in data[i + 1 :]:
                    require(
                        sum((c != 0 for c in (u - v).coeffs())) == k,
                        "sum((c != 0 for c in (u - v).coeffs())) == k",
                    )
                    pairs += 1
    require((count, pairs) == (240, 4809), "complete all-type support domain")
    return {"quotient_words": count, "distinct_pairs": pairs}


def controls():
    expected = {"10": F(1), "11100": F(19, 5), "1100": F(5, 7)}
    for w, x in expected.items():
        require(phases(w)[0] == x, "phases(w)[0] == x")
    for w, x in [("11100", F(19, 5)), ("1100", F(5, 7))]:
        Q, A = (2 ** len(w), 3 ** w.count("1"))
        D = Q - A
        num = D * (x - 1)
        D1 = 4 * Q - 3 * A
        require(0 < abs(num) < D1, "0 < abs(num) < D1")
        pass
    for m, s, src, block, aa, bb in [
        (3, -1, [5, 7, 10], "1", 3, 2),
        (3, -1, [17, 25, 37, 55, 82, 41, 61, 91, 136, 68, 34], "1", 3, 2),
        (5, 1, [13, 33, 83, 208, 104, 52, 26], "11000", 25, 32),
        (5, 1, [17, 43, 108, 54, 27, 68, 34], "11000", 25, 32),
    ]:
        w = "".join((str(x % 2) for x in src))
        require(phases(w, m, s) == src, "phases(w, m, s) == src")
        Q, A = (2 ** len(w), m ** w.count("1"))
        D = Q - A
        N = abs(D * (src[0] - 1))
        D1 = abs(bb * Q - aa * A)
        require(0 < N < D1 and gcd(D1, aa) == 1, "0 < N < D1 and gcd(D1, aa) == 1")
        for r in range(1, 9):
            dr = bb**r * Q - aa**r * A
            y = 1 + F(aa**r * D * (src[0] - 1), dr)
            require(
                phases(w + block * r, m, s)[0] == y,
                "phases(w + block * r, m, s)[0] == y",
            )
            require(
                y.denominator > 1 and abs(dr) > N, "y.denominator > 1 and abs(dr) > N"
            )
        pass
    for r in range(1, 12):
        require(
            phases("10" * (r + 1)) == [F(1), F(2)] * (r + 1),
            "phases('10' * (r + 1)) == [F(1), F(2)] * (r + 1)",
        )
    w = "11100"
    src = phases(w, 3, 235)
    dst = phases(w + "10", 3, 235)
    require(
        src == [893, 1457, 2303, 3572, 1786], "src == [893, 1457, 2303, 3572, 1786]"
    )
    require(
        dst == [445, 785, 1295, 2060, 1030, 515, 890],
        "dst == [445, 785, 1295, 2060, 1030, 515, 890]",
    )
    require(
        max(src) == 3572 and max(dst) == 2060, "max(src) == 3572 and max(dst) == 2060"
    )
    admissible = []
    successful = []
    r = 1
    while (Dr := (4**r * 32 - 3**r * 27)) <= 3290:
        admissible.append(r)
        if 3290 % Dr == 0:
            successful.append(r)
        r += 1
    require(
        admissible == [1, 2, 3] and successful == [1],
        "admissible == [1, 2, 3] and successful == [1]",
    )
    maxima = []
    for b in range(3):
        ys = phases(edited_word([1, 1, 3], [b]), 3, 235)
        require(
            all((y.denominator == 1 for y in ys)),
            "all((y.denominator == 1 for y in ys))",
        )
        maxima.append(int(max(ys)))
    require(maxima == [2060, 1700, 1790], "maxima == [2060, 1700, 1790]")
    pass
