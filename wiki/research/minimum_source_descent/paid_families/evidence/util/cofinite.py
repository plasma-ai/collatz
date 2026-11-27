"""Exact cofinite-B supplier and short-initial-run entrance checks.

The all-m carry identities are derived from fixed prefix/suffix arithmetic.
Integer tapes check literal parities, initial admission and full prices.
Checks remain active under -O; no nonstandard dependencies or scratch inputs are used.
"""

from .checks import need
from fractions import Fraction as F
import json
import random


def info(word, mult=3, constant=1):
    c = o = 0
    for j, b in enumerate(word):
        if b == "1":
            c = mult * c + constant * 2**j
            o += 1
    return len(word), o, c


def expand(blocks):
    return "".join("110" if c == "A" else "101" for c in blocks)


def follow(n, word):
    for bit in word:
        need((n % 2 == int(bit)), 'exact obligation: n % 2 == int(bit)')
        n = (3 * n + 1) // 2 if n % 2 else n // 2
    return n


def source(word):
    length, odds, carry = info(word)
    r = -carry * pow(3, -odds, 2**length) % 2**length
    return r or 2**length


def decode(c, n, o):
    word = ""
    for _ in range(n):
        if c % 2:
            if not o:
                return None
            c = (c - 3**(o - 1)) // 2
            o -= 1
            word += "1"
        else:
            c //= 2
            word += "0"
        if c < 0:
            return None
    return word if c == o == 0 else None


def edge(w, h, old, new, mult=3, constant=1):
    n, o, c = info(w, mult, constant)
    s, j, ch = info(h, mult, constant)
    need((F(mult**j, 2**s) * old[0] == new[0] * F(mult**o, 2**n)), 'exact obligation: F(mult ** j, 2 ** s) * old[0] == new[0] * F(mult ** o, 2 ** n)')
    need((F(mult**j, 2**s) * old[1] + F(ch, 2**s) == new[0] * F(c, 2**n) + new[1]), 'exact obligation: F(mult ** j, 2 ** s) * old[1] + F(ch, 2 ** s) == new[0] * F(c, 2 ** n) + new[1]')


P = F(13041, 16384)
SUPPLIER = (P, 5 * P - 5)
SUFFIX = "111110101110010"


def head(m, entrance=False):
    need((m >= 3), 'exact obligation: m >= 3')
    return ("011010111" if entrance else "111000111") + "110" * (m - 3) + SUFFIX


def entry(d, center=6):
    a = F(161, 256) * F(9, 8)**(d - 3)
    return a, 5 * a - center


def carry_coefficients(prefix):
    """C(prefix (110)^(m-3) suffix) = aa*9^m + bb*8^m."""
    np, op, cp = info(prefix)
    ns, os, cs = info(SUFFIX)
    need(((np + ns, op + os) == (24, 16)), 'exact obligation: (np + ns, op + os) == (24, 16)')
    aa = F(3**os * (cp + 5 * 2**np), 9**3)
    bb = F(2**np * (cs - 5 * 3**os), 8**3)
    return aa, bb


def literal(blocks, h, old, realizer):
    w = expand(blocks) + "110" * 5 + "1"
    n = source(w) + 2**len(w) * realizer
    b = old[0] * n + old[1]
    need((b.denominator == 1 and 0 < b < n), 'exact obligation: b.denominator == 1 and 0 < b < n')
    x = follow(n, expand(blocks))
    y = follow(int(b), h)
    need((y == P * x + SUPPLIER[1]), 'exact obligation: y == P * x + SUPPLIER[1]')
    ni, oi, _ = info(expand(blocks))
    nh, oh, _ = info(h)
    need((P * F(3**oi, 2**ni) / F(3**oh, 2**nh) == old[0]), 'exact obligation: P * F(3 ** oi, 2 ** ni) / F(3 ** oh, 2 ** nh) == old[0]')


def main():
    need(info('111000111') == (9, 6, 1729), 'upper donor first-nine carry')
    need(info('011010111') == (9, 6, 2458), 'lower donor first-nine carry')
    need(2458 - 1729 == 3 ** 6, 'adjacent donors merge after nine steps')
    need((carry_coefficients("111000111") == (F(347409), F(-216004))), "exact obligation: carry_coefficients('111000111') == (F(347409), F(-216004))")
    need((carry_coefficients("011010111") == (F(406458), F(-216004))), "exact obligation: carry_coefficients('011010111') == (F(406458), F(-216004))")
    for m in (1, 2):
        c = 52164 * (9**m - 8**m) + 5 * (9**(m + 5) - 8**(m + 5))
        need((decode(c, 3 * (m + 5), 2 * (m + 5)) is None), 'exact obligation: decode(c, 3 * (m + 5), 2 * (m + 5)) is None')
    for sign in (1, -1):
        supplier = (P, sign * SUPPLIER[1])
        edge("110", "110", supplier, supplier, constant=sign)
        for m in (3, 4, 5, 17, 40, 150):
            hm = head(m)
            need((info(hm) == (3 * (m + 5), 2 * (m + 5),
                                347409 * 9**m - 216004 * 8**m)), 'exact obligation: info(hm) == (3 * (m + 5), 2 * (m + 5), 347409 * 9 ** m - 216004 * 8 ** m)')
            edge(expand("AAAAA" + "B" * m), hm, supplier, supplier, constant=sign)
            km = head(m, True)
            need((info(km)[2] == 406458 * 9**m - 216004 * 8**m), 'exact obligation: info(km)[2] == 406458 * 9 ** m - 216004 * 8 ** m')
            for d in (3, 4, 5, 6):
                for center in (5, 6):
                    old = entry(d, center)
                    edge(expand("A" * d + "B" * m), km if center == 6 else hm,
                         (old[0], sign * old[1]), supplier, constant=sign)
                    need((0 < old[0] < 1), 'exact obligation: 0 < old[0] < 1')
    need((entry(7)[0] > 1), 'exact obligation: entry(7)[0] > 1')
    for d in (3, 4):
        n = source(expand("A" * d + "B" + "A" * 5) + "1")
        need(((P * n + SUPPLIER[1]).denominator != 1), 'exact obligation: (P * n + SUPPLIER[1]).denominator != 1')
        need(((entry(d)[0] * n + entry(d)[1]).denominator == 1), 'exact obligation: (entry(d)[0] * n + entry(d)[1]).denominator == 1')

    rng = random.Random(3110161)
    cases = 0
    for trial in range(40):
        tail = output = ""
        for _ in range(5):
            d, m = rng.randrange(5, 13), rng.randrange(3, 41)
            tail += "A" * d + "B" * m
            output += "110" * (d - 5) + head(m)
        literal(tail, output, SUPPLIER, trial % 3)
        cases += 1
        for d in (3, 4):
            m = rng.randrange(3, 61)
            blocks = "A" * d + "B" * m + tail
            for center in (5, 6):
                out = head(m, center == 6) + output
                edge(expand(blocks), out, entry(d, center), SUPPLIER)
                literal(blocks, out, entry(d, center), trial % 3)
                cases += 1

    rows = []
    for m in (3, 4):
        n, o, c = info(expand("AAAAA" + "B" * m), 5)
        _, _, ch = info(head(m), 5)
        rows.append((c, 5**o - 2**n, ch))
    c, d, h = rows[0]
    cc, dd, hh = rows[1]
    p5 = F(h * dd - hh * d, c * dd - cc * d)
    q5 = (p5 * c - h) / d
    need((p5 == F(1672979661875, 9380184064) > 1), 'exact obligation: p5 == F(1672979661875, 9380184064) > 1')
    need((p5 * F(8, 25)**2 > 1), 'exact obligation: p5 * F(8, 25) ** 2 > 1')
    for m in (3, 4, 5, 40):
        edge(expand("AAAAA" + "B" * m), head(m), (p5, q5), (p5, q5), mult=5)
    print(json.dumps(dict(literal_histories=cases, base_price=str(P),
                          entry_prices={d: str(entry(d)[0]) for d in (3, 4, 5, 6)},
                          all_m_carry_coefficients=[[347409, -216004], [406458, -216004]],
                          native_five_slope=str(p5)), indent=2))


if __name__ == "__main__":
    main()
