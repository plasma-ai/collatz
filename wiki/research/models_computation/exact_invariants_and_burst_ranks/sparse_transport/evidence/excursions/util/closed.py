"""Literal closed returns, original-record ranks and fixed or changing centers."""

from .common import bind, require


def v2(n):
    require(n > 0, "n > 0")
    return (n & -n).bit_length() - 1


def v3(n):
    require(n > 0, "n > 0")
    k = 0
    while n % 3 == 0:
        k += 1
        n //= 3
    return k


def T(n, a=3, c=1):
    return (a * n + c) // 2 if n % 2 else n // 2


def canonical_rank(n):
    n >>= v2(n)
    return (n + 1) * 2 ** v3(n + 1) // 3 ** v3(n + 1)


def words(k):
    require(k >= 7, "k >= 7")
    r = k - 6
    wx = "EOEEE" + "E" + "O" * r + "E" + "EEOEOEO" + "EOO"
    wy = "EEEOO" + "O" * (r + 1) + "E" + "OEEOEEE" + "OEE"
    require(len(wx) == len(wy) == k + 11, "len(wx) == len(wy) == k + 11")
    require(wx.count("O") == wy.count("O") == k, "wx.count('O') == wy.count('O') == k")
    return (wx, wy)


def affine(word):
    A, C, denominator = (1, 0, 1)
    for bit in word:
        if bit == "O":
            A, C = (3 * A, 3 * C + denominator)
        denominator *= 2
    return (A, C, denominator)


def Ck(k):
    return 8 * 3**k + 295 * 2**k


def F(k, Y):
    a, b, d = (3**k, Ck(k), 2 ** (k + 11))
    require((a * Y + b) % d == 0, "(a * Y + b) % d == 0")
    return (a * Y + b) // d


def cylinder(ks):
    A, C, D = (1, 0, 1)
    for k in ks:
        A, C, D = (3**k * A, 3**k * C + Ck(k) * D, D * 2 ** (k + 11))
    residue = -C * pow(A, -1, D) % D
    return (residue, D, A, C)


def original(ks, lift=0):
    residue, modulus, _, _ = cylinder(ks)
    three_modulus = 3**15
    Y = residue + modulus * (
        (3**14 - 1 - residue) * pow(modulus, -1, three_modulus) % three_modulus
        + lift * three_modulus
    )
    v = (Y + 1) // 3**14
    require(
        Y + 1 == 3**14 * v and v > 0 and (v % 2 == 1) and (v % 3 == 1),
        "Y + 1 == 3 ** 14 * v and v > 0 and (v % 2 == 1) and (v % 3 == 1)",
    )
    require(v % 64 == 1, "v % 64 == 1")
    return (Y, v)


def run(checker):
    bind(checker)
    for k in range(7, 81):
        wx, wy = words(k)
        require(
            affine(wy) == (3**k, Ck(k), 2 ** (k + 11)),
            "affine(wy) == (3 ** k, Ck(k), 2 ** (k + 11))",
        )
        require(
            affine(wx) == (3**k, 3 * Ck(k) + 2 ** (k + 12) - 2 * 3**k, 2 ** (k + 11)),
            "affine(wx) == (3 ** k, 3 * Ck(k) + 2 ** (k + 12) - 2 * 3 ** k, 2 ** (k + 11))",
        )
    sequences = [[19] * m for m in (1, 2, 4, 8, 16, 32)]
    sequences += [
        [20] * 8,
        [19, 20] * 8,
        [19, 23, 21, 24, 19, 20, 22, 21],
        [32, 19, 40, 20],
    ]
    rows = []
    for ks in sequences:
        guarded = ks + [19]
        Y0, v = original(guarded)
        H, p = (2**15 * v - 1, 2**14 * v - 1)
        R = H + 1
        require(
            canonical_rank(H) == R and canonical_rank(p) == R // 2,
            "canonical_rank(H) == R and canonical_rank(p) == R // 2",
        )
        X, Y = (H, p)
        for _ in range(15):
            require(X % 2, "X % 2")
            X = T(X)
            require(canonical_rank(X) >= R, "canonical_rank(X) >= R")
        for _ in range(14):
            require(Y % 2, "Y % 2")
            Y = T(Y)
        require(Y == Y0 and X == 3 * Y + 2, "Y == Y0 and X == 3 * Y + 2")
        h = 1
        minimum = canonical_rank(X)
        phases = []
        clock_x, clock_y = (15, 14)
        for k in ks:
            oldY = Y
            require(v2(Y + 8) == k, "v2(Y + 8) == k")
            wx, wy = words(k)
            require(Y % 128 == 120, "Y % 128 == 120")
            local_bound = (oldY + 8) // 16
            for bx, by in zip(wx, wy):
                require(
                    X % 2 == (bx == "O") and Y % 2 == (by == "O"),
                    "X % 2 == (bx == 'O') and Y % 2 == (by == 'O')",
                )
                h += (bx == "O") - (by == "O")
                X, Y = (T(X), T(Y))
                clock_x += 1
                clock_y += 1
                require(canonical_rank(X) >= R, "canonical_rank(X) >= R")
                require(
                    canonical_rank(X) >= local_bound, "canonical_rank(X) >= local_bound"
                )
                minimum = min(minimum, canonical_rank(X))
            require(Y == F(k, oldY) and Y > oldY, "Y == F(k, oldY) and Y > oldY")
            require(
                X == 3 * Y + 2 and h == 1 and (v3(Y + 1) == 1),
                "X == 3 * Y + 2 and h == 1 and (v3(Y + 1) == 1)",
            )
            oldZ, newZ = (oldY + 8, Y + 8)
            require(
                2**11 * newZ - 16679 == 3**k * (oldZ // 2**k),
                "2 ** 11 * newZ - 16679 == 3 ** k * (oldZ // 2 ** k)",
            )
            require(v3(oldZ) == 0, "v3(oldZ) == 0")
            require(v3(2**11 * newZ - 16679) == k, "v3(2 ** 11 * newZ - 16679) == k")
            require((oldY + 8) // 16 > R, "(oldY + 8) // 16 > R")
            phases.append(
                {
                    "k": k,
                    "h": h,
                    "B": X - 3 * Y,
                    "ternary_reserve": v3(Y + 1),
                    "next_binary_fuel": v2(Y + 8),
                }
            )
        rows.append(
            {
                "ks": ks,
                "source_unit": v,
                "source_rank": R,
                "companion_rank": R // 2,
                "Y_initial": Y0,
                "Y_final": Y,
                "source_bits": R.bit_length(),
                "literal_clocks": [clock_x, clock_y],
                "minimum_post_initial_rank": minimum,
                "phases": phases,
            }
        )
    k = 19
    Dk, Nk = (3**k - 2 ** (k + 11), Ck(k))
    Y, _ = original([k] * 9)
    fuel = []
    for _ in range(8):
        S = Dk * Y + Nk
        Yn = F(k, Y)
        Sn = Dk * Yn + Nk
        require(Sn * 2 ** (k + 11) == 3**k * S, "Sn * 2 ** (k + 11) == 3 ** k * S")
        require(v2(Sn) == v2(S) - (k + 11), "v2(Sn) == v2(S) - (k + 11)")
        fuel.append(v2(S))
        Y = Yn
    period = [19, 20]
    _, period_den, period_a, period_c = cylinder(period)
    Y, _ = original(period * 7 + [19])
    period_fuel = []
    for _ in range(6):
        S = (period_a - period_den) * Y + period_c
        Yn = Y
        for kk in period:
            Yn = F(kk, Yn)
        Sn = (period_a - period_den) * Yn + period_c
        require(Sn * period_den == period_a * S, "Sn * period_den == period_a * S")
        require(
            v2(Sn) == v2(S) - (period_den.bit_length() - 1),
            "v2(Sn) == v2(S) - (period_den.bit_length() - 1)",
        )
        period_fuel.append(v2(S))
        Y = Yn
    switches = []
    for ka, kb in ((19, 20), (20, 19), (19, 32), (32, 19)):
        Y, _ = original([ka, kb, ka, kb, 19])
        for k0, k1 in zip((ka, kb, ka, kb), (kb, ka, kb, 19)):
            old_center_n = (3**k0 - 2 ** (k0 + 11)) * Y + Ck(k0)
            Yn = F(k0, Y)
            new_center_n = (3**k1 - 2 ** (k1 + 11)) * Yn + Ck(k1)
            switches.append((k0, k1, v2(old_center_n), v2(new_center_n)))
            Y = Yn
    sampleY, _ = original([19, 19])
    sampleX = 3 * sampleY + 2
    control = []
    wx, wy = words(19)
    for a, c in ((3, -1), (5, 1)):
        n = sampleX
        bad = None
        for i, bit in enumerate(wx):
            if n % 2 != (bit == "O"):
                bad = i
                break
            n = T(n, a, c)
        require(bad is not None, "bad is not None")
        control.append((a, c, bad))
    out = {
        "symbolic_word_tests": 74,
        "families": rows,
        "fixed_center_fuel": fuel,
        "compound_period_fuel": period_fuel,
        "changed_center_tests": switches,
        "native_control_first_bad_indices": control,
    }
    require(len(rows) == 10, "closed-return family panel domain")
    require(
        rows[5]["source_bits"] == 1006 and rows[5]["literal_clocks"] == [975, 974],
        "long original-record witness",
    )
    require(
        fuel == [273, 243, 213, 183, 153, 123, 93, 63], "single-center fuel witness"
    )
    require(
        period_fuel == [457, 396, 335, 274, 213, 152], "compound-center fuel witness"
    )
    require(
        (19, 20, 49, 50) in switches
        and (19, 32, 49, 62) in switches
        and ((20, 19, 50, 60) in switches),
        "changing-center counterexamples",
    )
    return out
