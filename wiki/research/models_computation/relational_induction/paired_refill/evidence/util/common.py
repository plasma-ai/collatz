"""Exact affine words and native congruences for the paired-refill certificates."""

from fractions import Fraction

from tools import Checker

CHECK = Checker(quiet=True)
V = 'OOOOEOOOEEE'
B = 'EO' + V * 5
A = 3**36
D = 2**57
C = 70 * 3**35 - 17 * D
DELTA = A - D
ES = (2, 18, 9, 2, 2, 3, 2)
PS = (5, 1, 43277, 37, 7, 10, 17)


def require(condition, label):
    if not CHECK.check(label, bool(condition)):
        raise ValueError(label)


def valuation(n, p):
    require(n != 0, 'valuation has a nonzero argument')
    v = 0
    while n % p == 0:
        n //= p
        v += 1
    return v


def affine(word):
    """Return (odd count, carry, length) for (3**k*x+c)/2**d."""
    require(set(word) <= {'E', 'O'}, 'word alphabet')
    k = c = 0
    for i, ch in enumerate(word):
        if ch == 'O':
            c = 3 * c + 2**i
            k += 1
    return k, c, len(word)


def image(coefficient, constant, word):
    k, c, d = affine(word)
    return (
        Fraction(coefficient) * Fraction(3**k, 2**d),
        (3**k * Fraction(constant) + c) / 2**d,
    )


def native_residue(word):
    """Reconstruct the unique input residue, independently of final integrality."""
    r = c = k = 0
    for i, ch in enumerate(word):
        if ((3**k * r + c) >> i & 1) != (ch == 'O'):
            r += 2**i
        if ch == 'O':
            c = 3 * c + 2**i
            k += 1
    return r


def native_guard(coefficient, constant, word):
    """The guard on Y for an integral c*Y+b with odd coefficient denominators."""
    c, b = Fraction(coefficient), Fraction(constant)
    require(c.denominator % 2 and b.denominator % 2, 'guard denominators are odd')
    d = len(word)
    mod = 2**d
    cc = c.numerator * pow(c.denominator, -1, mod) % mod
    bb = b.numerator * pow(b.denominator, -1, mod) % mod
    rhs = (native_residue(word) - bb) % mod
    v = d if cc == 0 else min(d, valuation(cc, 2))
    require(rhs % 2**v == 0, 'native affine guard is consistent')
    if v == d:
        return 0, 0
    bits = d - v
    residue = (rhs >> v) * pow(cc >> v, -1, 2**bits) % 2**bits
    return residue, bits


def contains(stronger, weaker):
    r, d = stronger
    s, e = weaker
    return d >= e and r % 2**e == s


def follow(x, word):
    require(x > 0 and isinstance(x, int), 'literal source is a positive integer')
    for ch in word:
        require(bool(x % 2) == (ch == 'O'), 'literal native parity')
        x = (3 * x + 1) // 2 if ch == 'O' else x // 2
    return x


def crt(a, m, b, n):
    return a + m * ((b - a) * pow(m, -1, n) % n)


def source(r, word, ternary_depth=2):
    """Least positive w for the native suffix after OOE V**r."""
    residue, bits = native_guard(3 ** (7 * r + 1), -17, word)
    mod = 2**bits
    three = 3**ternary_depth
    w3 = 47 * pow(2 ** (11 * r + 3), -1, three) % three
    w = crt(residue, mod, w3, three)
    if w == 0:
        w += mod * three
    require(w % 2 and (2 ** (11 * r + 3) * w - 47) % 9 == 0, 'original source guard')
    return w, (2 ** (11 * r + 3) * w - 47) // 3


def refill_affine(q):
    return Fraction(A**q, D**q), Fraction(19 * 3**34 * (A**q - D**q), DELTA * D**q)


def no_descent_at_base(r, suffix):
    """Whole-value inequalities at w=1; the prose supplies their extension in r."""
    nc, nb = Fraction(2 ** (11 * r + 3), 3), -Fraction(47, 3)
    a, b = nc, nb
    for ch in 'OOE' + V * r + suffix:
        a, b = image(a, b, ch)
        require(
            a > nc and a + b > nc + nb,
            'source prefix coefficient and whole-value margin',
        )


def bank_supplier(seed, r, w):
    c = seed['candidate']
    if seed['kind'] == 'cycle17':
        h = 2 ** (11 * r + 3 - c['a']) * 3 ** (c['b'] - 1) * w - 17
        return h, V * (r - c['r0'])
    p = c['p']
    exponent = 7 * r + 1 + c['e']
    if p == 1:
        return 2**exponent * w - 1, 'O' * exponent
    ell, rem = divmod(exponent, 2)
    words = {5: 'OOE', 7: 'OEO', 10: 'EOO'}
    return 2 ** (3 * ell) * 3**rem * w - p, words[p] * ell
