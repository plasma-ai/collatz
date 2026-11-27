"""Finite replay of the phase switch; universal parameter proofs are in _proof.md."""

from fractions import Fraction as F

W = "EEOEEOEEO"
V = {
    3: "EOEOOOEOOEEOOOOEEEOEO",
    4: "EOEOOOEOOEEOOOOEEEOEEOEE",
    5: "EOEOOOEOOEEOOOOEEEOEEOEOEEO",
}
LONG_PREFIX = "EOEOOOEOOEEOOOOEEEOEEOEOEEEO"
PARAMS = {
    3: (729, -79, 11, 1, -7, "OEO"),
    4: (243, -25, 5, 0, -10, "EOO"),
    5: (729, -73, 14, 1, -10, "EOO"),
    6: (2187, -217, 14, 1, -10, "EOO"),
}
EXIT = {
    3: (("E", 1, 8), ("OO", 0, 11), ("OEE", 3, 53)),
    4: (("O", -1, F(7, 3)), ("EE", 1, 4), ("EOE", 2, 17)),
    5: (("O", 0, 12), ("EE", 2, 19), ("EOE", 3, 80)),
}
A0 = 3431988929960215
ASTEP = 12353467925678940


def prefix(q):
    return V[q] if q < 6 else LONG_PREFIX + "OEE" * (q - 6) + "OO"


def affine(word):
    a, b, den = 1, 0, 1
    for letter in word:
        if letter == "O":
            a, b = 3 * a, 3 * b + den
        den *= 2
    return F(a, den), F(b, den)


def native(x, word, check):
    x = F(x)
    for letter in word:
        check(x.denominator % 2 == 1, "odd denominator")
        check(x.numerator % 2 == (letter == "O"), "native letter")
        x = (3 * x + 1) / 2 if letter == "O" else x / 2
    return x


def center(q):
    return (F(2 ** (3 * q + 11)) * (-61) / 3 ** (q + 2) - 483) / 135


def residue(x, bits):
    return x.numerator * pow(x.denominator, -1, 1 << bits) % (1 << bits)


def phase_word(q):
    a, b, r, _, _, _ = PARAMS[min(q, 6)]
    x = -6 * a + b
    word = ""
    for _ in range(3 * r):
        letter = "O" if x % 2 else "E"
        word += letter
        x = (3 * x + 1) // 2 if letter == "O" else x // 2
    return word


def source_word(q, r):
    return W + "OEE" * q + "OEO" + "OOE" * r


def companion_word(q, r):
    _, _, r0, _, _, block = PARAMS[min(q, 6)]
    return prefix(q) + phase_word(q) + block * (r - r0)


def lift_power3(y, bits):
    """Unique odd exponent in the class A=3 mod4, modulo 2**(bits-2)."""
    if bits < 4 or y % 16 != 11:
        raise ValueError("outside the original exponent coset")
    a = 3
    for k in range(4, bits):
        if pow(3, a, 1 << (k + 1)) != y % (1 << (k + 1)):
            a += 1 << (k - 2)
    return a


def terminal_guard(r, h):
    bits = 3 * r + h + 34
    mod = 1 << bits
    w = 49 * pow(3, -h, 512) % 512
    m = pow(3, 1 - 2 * r, 1 << (h + 13)) * (1 + (1 << (h + 4)) * w)
    m %= 1 << (h + 13)
    y = ((1 << (3 * r + 21)) * m - 12816101) * pow(3, -8, mod) % mod
    a = lift_power3(y, bits)
    jmod = 1 << (bits - 4)
    if (a - A0) % 4:
        raise ValueError("incompatible original exponent")
    j = ((a - A0) // 4) * pow(ASTEP // 4, -1, jmod) % jmod
    return {"r": r, "h": h, "bits": bits, "M": m, "Y": y,
            "A": a, "A_modulus": 1 << (bits - 2), "j": j, "j_modulus": jmod}


def run(check, fixtures):
    # Check the fixed words and the recurrence that proves the all-q prefix.
    az = F(3**6, 8**6) * F(27, 512)
    bz = F(1, 5) + F(3**6, 8**6) * (F(199, 512) - F(1, 5))
    av, bv = affine(LONG_PREFIX)
    check(9 * av == F(2187, 2) * az and bv - av == F(2187, 2) * bz - F(437, 2),
          "all-q prefix base coefficients")
    for z in (13, 45, 77):
        x = F(2187*z - 437, 2)
        zp = F(3*z + 1, 8)
        check(native(x, "OEE", check) == F(2187*zp - 437, 2),
              "native all-q prefix recurrence")
    for q in range(3, 31):
        yc = center(q)
        a, b, r0, g, c, _ = PARAMS[min(q, 6)]
        aw, bw = affine(prefix(q))
        alpha = F(3 ** (q + 5), 2 ** (3 * q + 12))
        beta = -6 - alpha * yc
        check(9 * aw == a * alpha and bw - aw == a * beta + b,
              "entry affine coefficients")
        check(native(9 * yc - 1, prefix(q), check) == -6 * a + b,
              "entry native center")
        wp = phase_word(q)
        ap, bp = affine(wp)
        check(ap * a == F(3 ** (2 * r0 - g), 2 ** (3 * r0)),
              "phase coefficient")
        check(native(-6 * a + b, wp, check) == c, "phase endpoint")
        check(ap * (-6 * a + b) + bp == c, "phase affine offset")
        for r in (r0, r0 + 1, r0 + 5, r0 + 20):
            for s in (0, 1, 2):
                k = 3 * r + s
                bits = 3 * q + 12 + k + 1
                mod = 1 << bits
                # Lift D=-6+2**k mod2**(k+1) to integer positive Y.
                yy = residue(yc, bits)
                yy = (yy + (1 << (3 * q + 12 + k)) * pow(3, -(q + 5), mod)) % mod
                for lift in (1, 3):
                    y = yy + lift * mod
                    d = alpha * y + beta
                    m = (d + 6) / (1 << k)
                    check(d.denominator == 1 and m.denominator == 1 and int(m) % 2,
                          "literal integer shadow parameter")
                    src = native(y - 7, source_word(q, r), check)
                    comp = native(9 * y - 1, companion_word(q, r), check)
                    check(src == 3 ** (2 * r) * 2 ** s * m - 5, "source shadow endpoint")
                    check(comp == 3 ** (2 * r - g) * 2 ** s * m + c,
                          "changed companion shadow endpoint")
                    check(src > 0 and comp > 0, "positive calibration")
                    mode = min(q, 5)
                    cw, ee, bb = EXIT[mode][s]
                    ss = native(src, ("E", "OE", "OOO")[s], check)
                    pp = native(comp, cw, check)
                    check(ss == F(3) ** ee * pp + bb, "complete exit relation")

    for r in (11, 12, 16, 25, 40):
        for h in (0, 1, 2, 8, 17, 40):
            guard = terminal_guard(r, h)
            bits, y0 = guard["bits"], guard["Y"]
            y = y0 + (1 << bits)
            sw = source_word(3, r) + "EOOO" + "O" * h + "EEEEEEEO"
            cw = companion_word(3, r) + "EOEE" + "O" * h + "EOEOOOEE"
            sx = native(y - 7, sw, check)
            px = native(9 * y - 1, cw, check)
            check(sx == px and sx.denominator == 1 and int(sx) % 2 == 1,
                  "literal positive odd terminal")
            aa, ba = affine(sw)
            ab, bb = affine(cw)
            check(aa == 9 * ab and ba - 7 * aa == bb - ab,
                  "terminal identity of affine words")
            length = 3 * r + h + 33
            check(len(sw) == len(cw) == length, "full equal normalized clocks")
            a = A0 + ASTEP * guard["j"]
            b = 3 * (a - 3) // 2
            check(pow(3, a, 1 << bits) == y0, "actual exponent lift")
            check(a % 256 == 187 and a + 2 < b, "original companion rank guard")
            check(b >= 72 * (length + 1), "early-rank sufficient height on sample")
            # Recover q=3 exactly, without expanding 3**a.
            check((135 * y0 + 483) % (1 << 21) == 1 << 20, "actual maximal q")

    for item in fixtures["original_guards"]:
        check(item == terminal_guard(item["r"], item["h"]), "retained original guard")
    for key, word in fixtures["phase_words"].items():
        check(word == phase_word(int(key)), "retained phase word")

    ar, br = affine("OOEOEOOE")
    ac, bc = affine("OOOOOEEE")
    check(ar == ac == F(243, 256) and 12*ar+br == bc+12,
          "gap-twelve return identity")
    for p in (95, 351, 607, 2655, 95+256*10000):
        pp = native(p, "OOOOOEEE", check)
        ss = native(p+12, "OOEOEOOE", check)
        check(ss == pp+12 and 0 < pp < p, "gap-twelve positive decrease")
        check(13*pp-211 == F(243, 256)*(13*p-211), "gap-twelve valuation transport")

    cycles = ((3, -1, (5, 7, 10)),
              (3, -1, (17, 25, 37, 55, 82, 41, 61, 91, 136, 68, 34)),
              (5, 1, (13, 33, 83, 208, 104, 52, 26)),
              (5, 1, (17, 43, 108, 54, 27, 68, 34)))
    for mult, sign, cyc in cycles:
        for x, nxt in zip(cyc, cyc[1:] + cyc[:1]):
            actual = (mult * x + sign) // 2 if x % 2 else x // 2
            check(actual == nxt, "complete native control cycle")
        for n in (3, 7, 11, 15):
            check(((mult * n + sign) // 2) % 2 == 0, "control fails original OO entry")
