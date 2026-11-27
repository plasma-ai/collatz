"""Finite exact affine decoder and reduced heads, no level-wide enumeration.

Forward w=x+1 maps have form (3**a*w+D)/2**b. A reduced head to a
cycle center reverses a forward word with no initial whole cycle. Before
the first noninteger departure there are fewer than one cycle's binary
letters. Thereafter reduced denominator exponent grows by binary cost;
the first departure can save at most one bit. Thus b<=d+b_cycle suffices.
For center zero the first nonzero departure is u/p and b=d exactly.
"""
from paths import OUT, ASSETS
from fractions import Fraction as F
from core import AB, counts
CYCLES = {0: 'o', -2: 'ou', -8: 'ooouoopu'}
INVERSE = {'o': 'V', 'u': 'U', 'p': 'P'}

def decode(a, b, D):
    out = []
    while b:
        if a < 0 or a > b or D < 0:
            return None
        if D == 0:
            return ''.join(out) + 'o' * b if a == b else None
        if D % 2 == 0:
            if a == 0:
                return None
            out.append('o')
            a -= 1
            b -= 1
            D //= 2
            continue
        if b < 2:
            return None
        power = 3 ** a
        if (D - power) % 4 == 0:
            out.append('p')
            D = (D - power) // 4
            b -= 2
        elif a and (D - power // 3) % 4 == 0:
            out.append('u')
            D = (D - power // 3) // 4
            b -= 2
            a -= 1
        else:
            return None
    return ''.join(out) if a == 0 and D == 0 else None

def heads(z, center):
    z = F(z)
    d = z.denominator.bit_length() - 1
    if not z.denominator == 2 ** d:
        raise RuntimeError('z.denominator == 2 ** d')
    if center == 0 and z < 0:
        return []
    cyc = CYCLES[center]
    _, bc = counts(cyc)
    bs = (d,) if center == 0 else range(d, d + bc + 1)
    out = []
    for b in bs:
        val = z.numerator << b - d
        power = 1
        for a in range(b + 1):
            D = val - power * center
            wd = decode(a, b, D) if D >= 0 else None
            if wd is not None and (not wd.startswith(cyc)):
                out.append((a, b, wd))
            power *= 3
    if z == center:
        out.append((0, 0, ''))
    return sorted(set(out))

def inv_word(word):
    return ''.join((INVERSE[ch] for ch in reversed(word)))

def forward_rational(word, z):
    z = F(z)
    for ch in word:
        z = 3 * z / 2 if ch == 'o' else (3 * z + 1) / 4 if ch == 'u' else (z + 1) / 4
    return z
