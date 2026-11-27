"""Exact literal words, full carries, primitive rank and cyclic windows."""
from collections import defaultdict
from fractions import Fraction as F
import itertools

def compositions(A, K):
    for cuts in itertools.combinations(range(1, A), K - 1):
        prev = 0
        out = []
        for c in cuts + (A,):
            out.append(c - prev)
            prev = c
        yield tuple(out)


def canon(w):
    return min((w[i:] + w[:i] for i in range(len(w))))


def prefix(w):
    s = [0]
    for e in w[:-1]:
        s.append(s[-1] + e)
    return s


def S_m(w, m):
    K = len(w)
    s = prefix(w)
    return sum((m ** (K - 1 - j) * 2 ** s[j] for j in range(K)))


def check(ok, reason):
    if not ok:
        raise RuntimeError(reason)


def primitive(w):
    for t in range(1, len(w) + 1):
        if len(w) % t == 0 and w == w[:t] * (len(w) // t):
            return w[:t]
    raise RuntimeError('period')


def phases(w, m=3, b=1):
    d = 2 ** sum(w) - m ** len(w)
    x = F(b * S_m(w, m), d)
    out = []
    for a in w:
        out.append(x)
        x = (m * x + b) / 2 ** a
        check(x.numerator % 2 and x.denominator % 2, 'literal parity')
    check(x == out[0], 'closing edge')
    return out


def rank(w, m=3, b=1):
    v = primitive(w)
    return (len(v), max(phases(v, m, b)))


def parity(w):
    return tuple((c for a in w for c in (1,) + (0,) * (a - 1)))


def exponent_word(bits):
    cuts = [i for i, c in enumerate(bits) if c]
    check(bool(cuts), 'nonzero parity word')
    return tuple((y - x for x, y in zip(cuts, cuts[1:] + [cuts[0] + len(bits)])))


def carry(bits, m=3):
    n = 0
    for i, c in enumerate(bits):
        n = (m if c else 1) * n + c * 2 ** i
    return n


def shortcut_phases(bits, m=3, b=1):
    d = 2 ** len(bits) - m ** sum(bits)
    x = F(b * carry(bits, m), d)
    out = []
    for c in bits:
        check(x.denominator % 2 and x.numerator % 2 == c, 'actual shortcut parity')
        out.append(x)
        x = (m * x + b if c else x) / 2
    check(x == out[0], 'shortcut closure')
    return out


def halves(length, m):
    for mask in range(1 << length):
        bits = tuple((mask >> j & 1 for j in range(length)))
        yield (bits, sum(bits), carry(bits, m))


def matching_words(a, k, m, modulus):
    """Meet in the middle; no target word or target numerator is supplied."""
    t = a // 2
    right = defaultdict(list)
    for bits, weight, n in halves(a - t, m):
        right[weight, n % modulus].append(bits)
    inverse_two = pow(2 ** t, -1, modulus) if modulus > 1 else 0
    for left, weight, n in halves(t, m):
        wanted = k - weight
        if not 0 <= wanted <= a - t:
            continue
        residue = -pow(m, wanted, modulus) * n * inverse_two % modulus
        for tail in right.get((wanted, residue), ()):
            bits = left + tail
            check(carry(bits, m) % modulus == 0, 'full admission modulus')
            yield bits


def code_for(source, target):
    """Smallest lookahead realizing a target, minimizing over its rotations."""
    check(len(source) == len(target), 'same presentation length')
    a = len(source)
    for width in range(1, a + 1):
        for shift in range(a):
            table = {}
            for i in range(a):
                key = tuple((source[(i + j) % a] for j in range(width)))
                bit = target[(i + shift) % a]
                if key in table and table[key] != bit:
                    break
                table[key] = bit
            else:
                actual = tuple((table[tuple((source[(i + j) % a] for j in range(width)))] for i in range(a)))
                check(actual == target[shift:] + target[:shift], 'code image')
                return (width, shift, table)
    return None


def height(w):
    k, a = (len(w), sum(w))
    s = 0
    out = []
    for j, e in enumerate(w):
        out.append(a * j - k * s)
        s += e
    return out


def fibre_key(w, order):
    """Height residue multiset up to the translations induced by rotation."""
    h = height(w)
    return min((tuple(sorted(((x - base) % order for x in h))) for base in h))
