"""Check growing repetitions with one original source and all primitive prices.

Full finite domain: three native pairs, both orientations, 128-block sources,
six growing periods, 27 one-mismatch fixtures and four complete cycle controls.
The infinite conclusion is the separate written proof. No external data or
floating-point arithmetic is used; runtime is normally below one second.
"""

from fractions import Fraction
from math import gcd
import sys

from tools import Checker, evidence_parser


F = Fraction
CHECKER = Checker(quiet=True)
PAIRS = (
    ("110", "101"),
    ("1101110", "1110110"),
    ("11110111000", "11110110100"),
)


def check(name, condition):
    if not CHECKER.check(name, condition):
        raise ValueError(name)


def v2(n):
    check("nonzero valuation input", n != 0)
    n = abs(n)
    return (n & -n).bit_length() - 1


def affine(word, multiplier=3, injection=1):
    p, c, q = 1, 0, 1
    for symbol in word:
        if symbol == "1":
            p, c = multiplier * p, multiplier * c + injection * q
        q *= 2
    return p, c, q


def path(m, length, multiplier=3, injection=1):
    result = [m]
    for _ in range(length):
        x = result[-1]
        result.append((multiplier * x + injection) // 2 if x % 2 else x // 2)
    return result


def realize(word):
    p, c, q = affine(word)
    m = (-c * pow(p, -1, q)) % q
    if m == 0:
        m = q
    actual = path(m, len(word))
    check("all native parity guards", "".join(str(x % 2) for x in actual[:-1]) == word)
    check("complete affine endpoint", q * actual[-1] == p * m + c)
    return m, actual


def growing_case(words):
    p, c0, q = affine(words[0])
    p1, c1, q1 = affine(words[1])
    check("equal block multipliers", (p, q) == (p1, q1))
    ell = len(words[0])
    smax = max(F(c0, p - q), F(c1, p - q))
    word = "".join(words[i.bit_count() % 2] for i in range(128))
    m, actual = realize(word)
    for n in range(6):
        s = 1 << n
        opposite = [1 - (i.bit_count() % 2) for i in range(s)]
        vword = "".join(words[i] for i in opposite)
        ps, cv, qs = affine(vword)
        check("actual repeated native words", word[ell * s : 3 * ell * s] == vword * 2)
        check("word multiplier", (ps, qs) == (p**s, q**s))
        g = gcd(cv, ps - qs)
        numerator, denominator = cv // g, (ps - qs) // g
        x, endpoint = actual[ell * s], actual[3 * ell * s]
        value = denominator * x + numerator
        check("primitive pole", gcd(numerator, denominator) == 1)
        check("positive ordinary source form", value > 0)
        check("full terminal identity", qs**2 * (denominator * endpoint + numerator) == ps**2 * value)
        check("complete repetition precision", value % (q ** (2 * s)) == 0)
        check("source and content price", value <= F(ps - qs, g) * F(p, q) ** s * (m + smax))
        check("source-paid repetition inequality", q ** (3 * s) <= p ** (2 * s) * (m + smax))

        # Full cleared Padé source form, including its entire primitive content.
        head = 1
        for i in range(n):
            head *= p ** (1 << i) - q ** (1 << i)
        approximation_numerator = head * (p**s - 2 * q**s)
        approximation_denominator = p ** (s - 1) * (p**s - q**s)
        a = 2 * p * (p - q) * approximation_denominator
        b = p * (c0 + c1) * approximation_denominator - (p - q) * (c1 - c0) * approximation_numerator
        content = gcd(a, b)
        check("exact reanchored form", a * m + b == 2 * (p - q) * q**s * g * value)
        check("whole content dyadic part", v2(content) == 1)
        primitive = (a // content) * m + b // content
        precision = 3 * ell * s + v2(c1 - c0)
        check("full primitive precision", v2(primitive) == precision)
        price = 2 * p * (p - q) * m + p * (c0 + c1) + 3 * (p - q) * abs(c1 - c0)
        check("full primitive coefficient height", abs(primitive) * content <= price * p ** (2 * s - 1))
    check("strict growth ratio for Thue conclusion", q**3 > p**2)


def mismatch_cases(words):
    p, c0, q = affine(words[0])
    _, c1, _ = affine(words[1])
    ell, nu = len(words[0]), v2(c1 - c0)
    check("leading mismatch is separated from later carries", nu < ell)
    for s in (4, 8, 16):
        bits = [i.bit_count() % 2 for i in range(s)]
        first = "".join(words[i] for i in bits)
        ps, cv, qs = affine(first)
        g = gcd(cv, ps - qs)
        numerator, denominator = cv // g, (ps - qs) // g
        for j in (0, s // 2, s - 1):
            modified = bits[:]
            modified[j] ^= 1
            second = "".join(words[i] for i in modified)
            _, cv2, _ = affine(second)
            m, actual = realize(first + second)
            difference = cv2 - cv
            value = denominator * m + numerator
            check("first mismatch carry valuation", v2(difference) == nu + ell * j)
            check("full near-repeat endpoint", qs**2 * (denominator * actual[-1] + numerator) == ps**2 * value + qs * denominator * difference)
            check("near-repeat precision", v2(value) == ell * (s + j) + nu)


def controls():
    for m, word in ((5, "110"), (17, "11110111000")):
        p, c, q = affine(word, injection=-1)
        actual = path(m, len(word), injection=-1)
        check("complete minus cycle", actual[-1] == m)
        check("native minus guards", "".join(str(x % 2) for x in actual[:-1]) == word)
        pole = F(c, p - q)
        check("minus zero form defeats positivity", pole == -m and pole.denominator * m + pole.numerator == 0)
    for m in (13, 17):
        actual = path(m, 7, multiplier=5)
        word = "".join(str(x % 2) for x in actual[:-1])
        p, c, q = affine(word, multiplier=5)
        check("complete quinary cycle", actual[-1] == m and (p, q) == (125, 128))
        check("quinary expansion premise fails", p < q and q * m == p * m + c)


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    for words in PAIRS:
        growing_case(words)
        growing_case(words[::-1])
        mismatch_cases(words)
    controls()
    return CHECKER.finish()


if __name__ == "__main__":
    sys.exit(main())
