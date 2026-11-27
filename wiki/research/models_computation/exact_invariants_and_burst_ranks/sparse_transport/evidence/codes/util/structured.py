"""Exact, bounded author checks for structured return-code statements.

Run from the repository with uv run --no-sync python. No external packages.
Finite checks corroborate the written arguments; they do not prove coverage.
"""

from fractions import Fraction as F

from .common import require as check


def valuation(n, p=2):
    n = F(n)
    if not n:
        raise ValueError("zero valuation requested")
    a, b = abs(n.numerator), n.denominator
    v = 0
    while a % p == 0:
        a //= p
        v += 1
    while b % p == 0:
        b //= p
        v -= 1
    return v


def tm(n):
    return n.bit_count() % 2


def t(n, a=3, b=1):
    return (a * n + b) // 2 if n % 2 else n // 2


def wy(k):
    return "EEE" + "O" * (k - 3) + "E" + "OEEOEEE" + "OEE"


def literal(n, word, a=3, b=1):
    for i, c in enumerate(word):
        if n % 2 != (c == "O"):
            return None, i
        n = t(n, a, b)
    return n, len(word)


def residue(q, modulus):
    q = F(q)
    return q.numerator * pow(q.denominator, -1, modulus) % modulus


def guard(k):
    mod = 2 ** (k + 11)
    C = 8 * 3**k + 295 * 2**k
    return (-C * pow(3**k, -1, mod)) % mod


def macro_checks():
    for k in range(7, 81):
        C = 8 * 3**k + 295 * 2**k
        d = 3**k - 2 ** (k + 11)
        ys = F(-C, d)
        r = guard(k)
        check(valuation(ys + 8) == k, "center valuation")
        for j in range(8):
            y = r + j * 2 ** (k + 11)
            check(y > 0, "positive guarded source")
            f = F(3**k * y + C, 2 ** (k + 11))
            check(f.denominator == 1, "guard implies integer")
            check(literal(y, wy(k))[0] == f, "guard implies actual word")
            check(valuation(y - ys) >= k + 11, "fuel guard")
            check(valuation(y - ys) == k + 11 + valuation(f - ys), "fuel transfer")
            next_center = valuation(f + 8)
            if next_center != k:
                check(
                    valuation(y - ys) == k + 11 + min(k, next_center),
                    "exact fuel at a change of center",
                )
            # The complete ternary condition includes the source valuation.
            check(
                valuation(2**11 * (f + 8) - 16679, 3) == k + valuation(y + 8, 3),
                "source dependent ternary pin",
            )
        for delta in (-2, -1, 1, 2):
            y = r + 2 ** (k + 11) + delta
            check(
                F(3**k * y + C, 2 ** (k + 11)).denominator != 1,
                "mutated binary guard rejected",
            )
        word = wy(k)
        starts = [i for i, c in enumerate(word) if c == "O" and word[i - 1] == "E"]
        check(starts == [3, k + 1, k + 4, k + 8], "run starts")
        check(word.count("O") == k and word.count("E") == 11, "word counts")


def thue_morse_checks():
    # Universal product and its unusually short Pade pair.
    coeff = [(-1) ** tm(i) for i in range(512)]
    prod = [1]
    for j in range(9):
        sh = 2**j
        pp = prod + [0] * sh
        for i, c in enumerate(prod):
            pp[i + sh] -= c
        prod = pp
    check(prod == coeff, "Thue-Morse product")
    rem = [coeff[i] + (coeff[i - 1] if i else 0) for i in range(len(coeff))]
    rem[0] -= 1
    rem[2] += 2
    check(rem[:6] == [0] * 6 and rem[6] == 2, "order-six Pade pair")
    check(all(c % 2 == 0 for c in rem[6:]), "remainder divisible by two")
    # Pair balance works for arbitrary selectors, not only Thue-Morse.
    for a, b in [(19, 20), (19, 32), (25, 26), (19, 21)]:
        x = F(2, 3)
        u = 2**11 * x**a
        z = 2**22 * x ** (a + b)
        h = x ** (b - a)
        check(0 < z < 1 and z.denominator % 2, "Mahler domain")
        check(2 ** (2 * valuation(z)) > z.denominator, "Pade height margin")
        for count in [2, 8, 32, 64]:
            seq = [a + (b - a) * tm(i) for i in range(2 * count)]
            K = 0
            direct = F(0)
            for n in range(2 * count):
                if n:
                    K += seq[n - 1]
                direct += 2 ** (11 * n) * x**K
            geom = sum((z**n for n in range(count)), F(0))
            T = sum((tm(n) * z**n for n in range(count)), F(0))
            check(
                direct == (1 + u) * geom + u * (h - 1) * T,
                "exact balanced seed collapse",
            )
        # A finite binary computation independently corroborates the infinite identity.
        precision = 1024
        mod = 2**precision
        K = 0
        s = F(0)
        for n in range(1, 80):
            K += a + (b - a) * tm(n - 1)
            s += F(2 ** (K + 11 * n - 11), 3**K)
        seed = -16679 * s
        product = 1
        zr = residue(z, mod)
        for j in range(10):
            product = product * (1 - pow(zr, 2**j, mod)) % mod
        # Avoid division by 2 modulo 2^precision by doing this at one extra bit.
        mod2 = 2 * mod
        product2 = 1
        for j in range(10):
            product2 = product2 * (1 - pow(residue(z, mod2), 2**j, mod2)) % mod2
        Tnum = (residue(1 / (1 - z), mod2) - product2) % mod2
        check(Tnum % 2 == 0, "T product parity")
        Tr = Tnum // 2
        # Z = -(16679/2048)(H-1); test before dividing by 2048.
        Hr = (residue((1 + u) / (1 - z), mod) + residue(u * (h - 1), mod) * Tr) % mod
        check(
            (residue(seed * 2048, mod) + 16679 * (Hr - 1)) % mod == 0,
            "binary seed/product identity",
        )


def gaussian(n, q):
    row = [F(1)]
    for i in range(1, n + 1):
        row = [
            (row[k] if k < i else F(0)) + (q ** (i - k) * row[k - 1] if k else F(0))
            for k in range(i + 1)
        ]
    return row


def pade_checks():
    records = []
    for c, d in [(19, 1), (20, 1), (19, 2), (31, 3)]:
        q, u = F(2, 3) ** d, 2**11 * F(2, 3) ** c
        check(0 < q < 1 and 0 < u < 1, "Pade real domain")
        for r in range(1, 5):
            m, n = 3 * r, 2 * r
            D = n * m + (m - n) * (m - n - 1) // 2
            gb = gaussian(n, q)
            Q = [(-1) ** k * gb[k] * q ** (k * m) for k in range(n + 1)]
            L = m + n + 5
            coeff = [
                sum(
                    (
                        Q[k] * q ** ((t0 - k) * (t0 - k - 1) // 2)
                        for k in range(min(n, t0) + 1)
                    ),
                    F(0),
                )
                for t0 in range(L)
            ]
            check(all(not coeff[j] for j in range(m + 1, m + n + 1)), "Pade zero band")
            expected = (-1) ** n * q ** (m * (m + 2 * n + 1) // 2)
            for j in range(1, n + 1):
                expected *= 1 - q**j
            check(coeff[m + n + 1] == expected, "Pade leading coefficient")
            lam = 3 ** (d * D + c * m)
            for k in range(n + 1):
                check((lam * Q[k] * u**k).denominator == 1, "Q integer clearing")
            for j in range(m + 1):
                check((lam * coeff[j] * u**j).denominator == 1, "P integer clearing")
            V = d * m * (m + 2 * n + 1) // 2 + (c + 11) * (m + n + 1)
            check(
                valuation(coeff[m + n + 1] * u ** (m + n + 1)) == V,
                "exact remainder valuation",
            )
            prev = V
            for j in range(m + n + 2, L):
                cur = valuation(coeff[j] * u**j)
                check(
                    cur - prev == d * (j - 1 - n) + c + 11, "tail valuations increase"
                )
                prev = cur
            margin = F(d * r * r + 23 * d * r, 10) + (F(c, 5) + 55) * r + c + 11
            check(
                F(V) - F(8, 5) * (d * D + c * m) == margin,
                "positive exact height margin",
            )
            check(margin > 0, "positive margin")
            # Least positive original realizing this finite affine prefix.
            L = 5 * r + 1
            A, C, D0 = 1, 0, 1
            for i in range(L):
                ki = c + d * i
                A, C, D0 = (
                    3**ki * A,
                    3**ki * C + 16679 * 2**ki * D0,
                    2 ** (ki + 11) * D0,
                )
            Z0 = (-C * pow(A, -1, D0)) % D0
            if not Z0:
                Z0 = D0
            ML = L * (c + 11) + d * L * (L - 1) // 2
            check(ML + 11 > V, "finite prefix exceeds remainder precision")
            exponent_floor = margin.numerator // margin.denominator - 30
            check(Z0 + 1 > 2**exponent_floor, "finite-source height lower bound")
            Qv = sum((Q[k] * u**k for k in range(n + 1)), F(0))
            Pv = sum((coeff[j] * u**j for j in range(m + 1)), F(0))
            integer_form = lam * ((16679 - 2048 * Z0) * Qv - 16679 * Pv)
            check(
                integer_form.denominator == 1 and integer_form != 0,
                "finite-source nonzero integer form",
            )
            check(valuation(integer_form) == V, "finite-source exact valuation")
            # Structural degree bound, independent of rational cancellation.
            for t0 in range(m + 1):
                for k in range(min(n, t0) + 1):
                    deg = k * (m + n - k) + (t0 - k) * (t0 - k - 1) // 2
                    check(deg <= D, "symbolic denominator degree")
            records.append(
                {
                    "c": c,
                    "d": d,
                    "r": r,
                    "D": D,
                    "V": V,
                    "margin": str(margin),
                    "prefix_macros": L,
                    "least_Z0_bits": Z0.bit_length(),
                    "height_bound_bits": str(margin - 30),
                }
            )
    return records


def principal_windows():
    rows = []
    for j, v in [(16, 28223), (24, 1104508127)]:
        x = 2**j * v - 1
        # Complete actual path to 1, a superset of the pre-descent path.
        hits = []
        clock = 0
        while x != 1:
            z = x + 8
            k = valuation(z)
            if k >= 7 and (3 ** (k - 6) * (z // 2**k) - 1025) % 2048 == 0:
                hits.append({"clock": clock, "Y": x, "k": k})
            x = t(x)
            clock += 1
            if clock > 100000:
                raise ValueError("finite fixture failed to terminate")
        rows.append({"source": [j, v], "T_steps_to_1": clock, "guarded_sites": hits})
    return rows


def controls():
    for a, b, start, period in [
        (3, -1, 5, 3),
        (3, -1, 17, 11),
        (5, 1, 13, 7),
        (5, 1, 17, 7),
    ]:
        n = start
        for _ in range(period):
            n = t(n, a, b)
        check(n == start, "native control cycle")
    r = guard(19)
    check(literal(r, wy(19))[0] is not None, "actual macro control")
    check(literal(r, wy(19), 3, -1)[0] is None, "minus map rejects literal macro")
    check(literal(r, wy(19), 5, 1)[0] is None, "five map rejects literal macro")


def run_suite():
    macro_checks()
    thue_morse_checks()
    records = pade_checks()
    windows = principal_windows()
    controls()
    return {"pade": records, "literal_windows": windows}
