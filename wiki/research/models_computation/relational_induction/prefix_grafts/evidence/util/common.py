"""Exact words, full source guards, and ordinary integer witnesses."""

from fractions import Fraction as F

from tools import Checker

CHECK = Checker(quiet=True)
V = 'OOOOEOOOEEE'
B = 'EO' + V * 5
A, D = 3**36, 2**57
CQ = 19 * 3**34 * (A**5 - D**5) // (A - D)


def require(condition, label):
    if not CHECK.check(label, bool(condition)):
        raise ValueError(label)


def valuation(n, p=3):
    require(n != 0, 'finite valuation has a nonzero argument')
    v = 0
    while n % p == 0:
        n //= p
        v += 1
    return v


def step(n):
    return (3 * n + 1) // 2 if n % 2 else n // 2


def follow(n, word):
    require(isinstance(n, int) and n > 0, 'positive ordinary native input')
    for ch in word:
        require(ch in 'EO' and bool(n % 2) == (ch == 'O'), 'native parity')
        n = step(n)
    return n


def affine(word):
    """Return (odd multiplier, carry, denominator)."""
    k = c = 0
    for i, ch in enumerate(word):
        require(ch in 'EO', 'word alphabet')
        if ch == 'O':
            k += 1
            c = 3 * c + 2**i
    return 3**k, c, 2 ** len(word)


def crt(a, m, b, n):
    return a + m * ((b - a) * pow(m, -1, n) % n)


def parameters(r):
    g = 7 * r + 182
    w3 = 47 * pow(2 ** (11 * r + 3), -1, 9) % 9
    ys = (A**5 * 3 ** (7 * r) * w3 + CQ) * pow(D**5, -1, 3**g) % 3**g
    kappa = F(2 ** (11 * r + 3) * D**5, 3 * A**5 * 3 ** (7 * r))
    beta = -F(2 ** (11 * r + 3) * CQ, 3 * A**5 * 3 ** (7 * r)) - F(47, 3)
    return g, ys, kappa, beta


def reachable(r, s, residue, bits):
    g, ys, kappa, beta = parameters(r)
    u3 = (ys - 5) * pow(4**s, -1, 3**g) % 3**g
    u = crt(residue, 2**bits, u3, 3**g)
    if u <= 0:
        u += 2**bits * 3**g
    y = 5 + 4**s * u
    n = kappa * y + beta
    require(n.denominator == 1 and n > 0, 'original source is an integer')
    n = int(n)
    w = (3 * n + 47) // 2 ** (11 * r + 3)
    require(2 ** (11 * r + 3) * w == 3 * n + 47, 'source reconstruction')
    require(w > 0 and w % 2 and (2 ** (11 * r + 3) * w - 47) % 9 == 0,
            'original binary and ternary guards')
    require(follow(n, 'OOE' + V * r + B * 5) == 3 * y - 17,
            'full native source prefix')
    require(follow(3 * y - 17, 'E' + 'O' * (2 * s - 1)) == 9**s * u - 1,
            'native long departure')
    return u, y, n


def early_bound(e):
    if e <= 0:
        return 0
    j = 0
    while 2 ** (j + 1) * 3 ** (e - 1) >= 3 ** (j + 1):
        j += 1
    return j


def price_parameters():
    g, ys, kappa, beta = parameters(15)
    eta, w0 = 5 * kappa + beta, 2**168
    a0 = F(2, 3)**g
    require(kappa == F(2**453, 3**286), 'exact original slope')
    require(2**167 <= kappa * F(3, 2)**g < 2**168 and early_bound(167) == 449,
            'unbounded-price normal form bounds')
    require(eta < -1 and a0 * w0 > 1, 'positive whole-price denominator')
    require(kappa + a0 * eta > 0, 'whole-price ratio decreases')
    ratio = (kappa * w0 + eta) / (a0 * w0 - 1)
    require(2**171 < ratio < 2**172, 'whole-price even-letter bound')
    require(early_bound(171) == 460, 'early meeting bound')
    require(460 + g + 171 == 918, 'prefix length bound')
    return g, ys, kappa, eta, w0, 171
