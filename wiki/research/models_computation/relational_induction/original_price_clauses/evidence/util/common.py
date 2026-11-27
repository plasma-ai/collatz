"""Native words, literal certificates, and complete odd/even runs."""

from tools import Checker

CHECK = Checker(quiet=True)


def require(ok, label):
    if not CHECK.check(str(label), bool(ok)):
        raise ValueError(label)


def step(x, a=3, c=1):
    return (a * x + c) // 2 if x & 1 else x // 2


def v2(x):
    if x <= 0:
        raise ValueError('v2 requires a positive integer')
    return (x & -x).bit_length() - 1


def affine(word, a=3, c=1):
    A, C, D = 1, 0, 1
    for bit in word:
        if bit == 'O':
            A, C = a * A, a * C + c * D
        elif bit != 'E':
            raise ValueError(bit)
        D *= 2
    return A, C, D


def follow(x, word, a=3, c=1):
    """Return None on the first nonnative letter, without formal substitution."""
    for bit in word:
        if bool(x & 1) != (bit == 'O'):
            return None
        x = step(x, a, c)
    return x


def native(x, word):
    require(x > 0, 'positive native start')
    for bit in word:
        require(bool(x & 1) == (bit == 'O'), 'literal native letter')
        x = step(x)
    return x


def source(word):
    """Least positive full native guard with the additional n=0 mod 9 guard."""
    A, C, D = affine(word)
    residue = -C * pow(A, -1, D) % D
    n = residue + D * (-residue * pow(D, -1, 9) % 9)
    require(n > 0 and n % 9 == 0, 'original ternary source guard')
    return n


def head_orbit(h, cap=2_000_000):
    """Actual first-arrival certificate, including its terminal 1 or 2."""
    out = [h]
    while out[-1] not in (1, 2) and len(out) <= cap:
        out.append(step(out[-1]))
    require(out[-1] in (1, 2), 'finite head certificate within declared cap')
    return out


V = 'OOOOEOOOEEE'
B = 'EO' + V * 5
PBAD = 'OOEOOEEEOOEOEEEO'
crt_native = source


def v3(x):
    require(x > 0, 'positive ternary valuation argument')
    order = 0
    while x % 3 == 0:
        x //= 3
        order += 1
    return order
