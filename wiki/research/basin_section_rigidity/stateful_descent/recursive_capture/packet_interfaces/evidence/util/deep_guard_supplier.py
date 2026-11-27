"""Unbounded-depth ternary suppliers inside every reverse-minimum cylinder.
The supplied h values are explicit witnesses, not a cover of all h.
"""

from pathlib import Path
import json

OUT = Path(__file__).resolve().parents[1] / 'output'
OUT.mkdir(exist_ok=True)


def nmod(h, F):
    return (pow(8, pow(2, h, 2 * 3 ** (F - 1)), 3**F) - 3) % 3**F


def inverse(n, word):
    for ch in word:
        if ch == 'P':
            n = 4 * n + 2
        elif ch == 'U':
            if n % 3:
                raise ValueError('U')
            n = 4 * n // 3
        else:
            if n % 3 != 2:
                raise ValueError('V')
            n = (2 * n - 1) // 3
    return n


def make(E):
    z = 7
    e = f = c = 0
    word = ''
    while f < E:
        if z % 3 == 1:
            z = 4 * z + 2
            e += 2
            c = 4 * c + 2 * 3**f
            word += 'P'
        if z % 3 == 0:
            z = 4 * z // 3
            e += 2
            c *= 4
            f += 1
            word += 'U'
        else:
            if z % 3 != 2:
                raise ValueError('branch')
            z = (2 * z - 1) // 3
            e += 1
            c = 2 * c - 3**f
            f += 1
            word += 'V'
    if 3**E * z != 2**e * 7 + c:
        raise ValueError('prefix affine')
    s = 1
    while 2 ** (e + s) >= 3 ** (E + s):
        s += 1
    F = E + s
    M = 3**F
    residue = -(c + 3**E) * pow(2**e, -1, M) % M
    if residue % 3**E != 7 % 3**E:
        raise ValueError('prefix cylinder')
    finalword = word + 'V' * s
    en = e + s
    cn = 2**s * (c + 3**E) - 3**F
    ordinary = []
    for t in (0, 1, 5):
        n = residue + M * (t + 1)
        m = inverse(n, finalword)
        if M * m != 2**en * n + cn or not 0 <= m < n:
            raise ValueError('ordinary payment')
        ordinary.append([n, m])
    h = 1
    period = 2
    if residue % 27 != 7:
        raise ValueError('initial h image')
    for level in range(4, F + 1):
        hits = [
            h + j * period
            for j in range(3)
            if nmod(h + j * period, level) == residue % 3**level
        ]
        if len(hits) != 1:
            raise ValueError(('unique h lift', level, hits))
        h = hits[0]
        period *= 3
    ternary = 3 ** (F - 3)
    hcrt = (
        1 + 16384 * ((h - 1) * pow(16384, -1, ternary) % ternary) if ternary > 1 else 1
    )
    hperiod = 16384 * ternary
    while hcrt < 14 or hcrt + 1 <= abs(cn).bit_length() + 1:
        hcrt += hperiod
    if hcrt % 16384 != 1 or nmod(hcrt, F) != residue:
        raise ValueError('joint guard')
    for offset in (0, 1, 7):
        hh = hcrt + offset * hperiod
        if nmod(hh, F) != residue:
            raise ValueError('h family')
    return dict(
        E=E,
        inverse_prefix=word,
        prefix_e=e,
        extra_V=s,
        F=F,
        word=finalword,
        residue=residue,
        modulus=M,
        head_h=hcrt,
        h_period=hperiod,
        e=en,
        c=cn,
        ordinary_replays=ordinary,
    )


rows = [make(E) for E in (3, 5, 9, 13, 20, 23, 27, 32, 48, 64)]
(OUT / 'deep_guard_supplier.json').write_text(json.dumps(rows, indent=2))
print(
    json.dumps(
        [
            dict(E=r['E'], F=r['F'], length=len(r['word']), e=r['e'], h=r['head_h'])
            for r in rows
        ]
    )
)
