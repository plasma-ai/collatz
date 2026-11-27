"""First exact test of a complementary five-letter return.

This checks formulas and one complete original; it asserts neither coverage
of all guard complements nor an occupation bound for mixed returns.
"""

import renewal_forest as forest
import short_chains as chains

a = chains.a
need = chains.need


def forward(z):
    parsed = forest.section(z)
    if parsed is None:
        return None
    r, u = parsed
    top = 3 ** (2 * r + 4) * u + 43
    if top % 256:
        return None
    return top // 256


def inverse(y):
    top = 256 * y - 43
    d = a.v3(top)
    if d < 8 or d % 2:
        return None
    r = (d - 4) // 2
    u = top // 3**d
    z = 8**r * u
    need(forest.section(z) == (r, u), "complement inverse has exact domain")
    need(forward(z) == y, "complement inverse replays")
    return z


def original(r, s):
    pars = a.r2_parameters(1, 1, 4)
    _, _, _, M, v0 = pars
    mod3 = 9 * M
    mod2 = 256 * 8 ** (s + 1)
    residue3 = (9 * v0 + 1) * pow(2, -(3 * r + 1), mod3) % mod3
    residue2 = (256 * 8**s * 5 - 43) * pow(27 * 9**r, -1, mod2) % mod2
    t = residue3 + mod3 * ((residue2 - residue3) * pow(mod3, -1, mod2) % mod2)
    need(t > 0 and t % 8 == 7 and t % 3 != 0, "full complementary source guard")
    v, rem = divmod(2 ** (3 * r + 1) * t - 1, 9)
    need(rem == 0 and (v - v0) % (2 * M) == 0, "full original ternary guard")
    n, R, _, Y, _ = a.r2_rebuild(1, 1, 4, v, pars)
    m = (3 * n + 11) // 4
    need(a.word(m, 78)[3] == Y, "complementary source keeps original companion")
    H = 9**r * t + 1
    need(a.v2(H) == 4 and (H // 16) % 16 == 13, "specific unpaid complement")
    y, rem = divmod(27 * 9**r * t + 43, 256)
    need(rem == 0 and forest.section(y)[0] == s, "complement returns to section")
    need(inverse(y) is None and forest.inverse(y) is None, "original mixed entry marker")
    x = n
    for _ in range(86 + 3 * r + 3):
        x = chains.native(x)
        need(a.rank(x) >= R, "original prefix through complement stays unpaid")
    need(x == 54 * (H // 16) - 5, "literal complementary exit")
    word = ""
    for _ in range(5):
        word += "O" if x % 2 else "E"
        x = chains.native(x)
        need(a.rank(x) >= R, "five-letter return stays above original rank")
    need(word == "OEOOE" and x == 27 * y - 5, "literal five-letter complementary return")
    return {"r": r, "s": s, "source": str(n), "R": str(R), "companion": str(m),
            "t": str(t), "entry": str(y), "source_bits": n.bit_length(),
            "literal_clock": 86 + 3 * r + 8, "unpaid": True}


def run():
    count = 0
    for r in range(2, 16):
        for u in range(5, 4000, 8):
            if u % 3 == 0:
                continue
            z = 8**r * u
            y = forward(z)
            if y is None:
                continue
            need(inverse(y) == z and y % 3 == 1, "unique complementary return image")
            old = forest.forward(z)
            need(a.v2(old) == 1 and forest.section(old) is None,
                 "complement branch is disjoint from direct renewal")
            x = 27 * z - 5
            for _ in range(3 * r + 3):
                x = chains.native(x)
            need(x == 27 * old - 5, "old connector endpoint before complementary word")
            word = ""
            for _ in range(5):
                word += "O" if x % 2 else "E"
                x = chains.native(x)
            need(word == "OEOOE" and x == 27 * y - 5, "complement word panel")
            count += 1
    image_count = 0
    for y in range(1, 250000):
        z = inverse(y)
        if z is not None:
            need(forward(z) == y and forest.inverse(y) is None, "disjoint image classes")
            image_count += 1
    return {"domain_checks": count, "image_checks": image_count,
            "original": original(32, 33)}
