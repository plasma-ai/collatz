"""Distance-to-one desubstitution: exact identities and literal returns.

Each source phase is an odd native numerator n at forcing d. Center c
means the unit-normalized odd integer c, so the seed is oddpart(n-c*d).
The source denominator is preserved; no target closure is presumed.
"""
from pathlib import Path
HERE = Path(__file__).resolve().parents[1] / 'assets'
import json
from fractions import Fraction as Q
from pathlib import Path
from math import gcd

def oddpart(n):
    if n == 0:
        return (0, None)
    h = (abs(n) & -abs(n)).bit_length() - 1
    return (n // (1 << h), h)

def orbit(seed, m, d, cap=5000):
    seen = {}
    xs = []
    w = []
    x = seed
    for t in range(cap):
        if x in seen:
            return (xs, w, seen[x])
        seen[x] = t
        xs.append(x)
        y, e = oddpart(m * x + d)
        if y == 0:
            return (xs + [0], w, None)
        if e < 1:
            raise ValueError('not an odd forcing edge')
        w.append(e)
        x = y
    return (xs, w, None)

def source(w):
    c, b = (0, 1)
    for e in w:
        c = 3 * c + b
        b <<= e
    D = b - 3 ** len(w)
    q = abs(D) // gcd(D, c)
    seed = q * c // D
    xs, v, trans = orbit(seed, 3, q, len(w) + 1)
    if not (trans == 0 and tuple(v) == tuple(w)):
        raise ValueError('trans == 0 and tuple(v) == tuple(w)')
    return (xs, q)

def controls():
    records = []
    for m, d, seed in ((3, 1, 1), (3, 1, -1), (3, 1, -5), (3, 1, -17), (3, -1, 5), (3, -1, 17), (5, 1, 13), (5, 1, 17), (3, 5, 23)):
        xs, w, t = orbit(seed, m, d, 100)
        if not t == 0:
            raise ValueError('t == 0')
        images = [oddpart(x - d)[0] for x in xs]
        records.append(dict(m=m, d=d, source=xs, word=w, images=images, image_set_closed=all((oddpart(m * y + d)[0] in images for y in images if y))))
    return records

def checks():
    rows = {}
    for x in range(3, 20001, 2):
        z, h = oddpart(x - 1)
        y, e = oddpart(3 * x + 1)
        zp, hp = oddpart(y - 1)
        if h == 1:
            if not oddpart(3 * z + 1)[0] == zp:
                raise ValueError('oddpart(3 * z + 1)[0] == zp')
        elif h >= 3:
            if not (e == 2 and zp == 3 * z and (hp == h - 2)):
                raise ValueError('e == 2 and zp == 3 * z and (hp == h - 2)')
        elif not (h == 2 and y == oddpart(3 * z + 1)[0]):
            raise ValueError('h == 2 and y == oddpart(3 * z + 1)[0]')
        rows.setdefault(str(h if h < 3 else 3), dict(x=x, z=z, h=h, y=y, z_next=zp))
    if not oddpart(13 - 1)[0] == 3:
        raise ValueError('oddpart(13 - 1)[0] == 3')
    if not oddpart(3 * 3 + 1)[0] == 5:
        raise ValueError('oddpart(3 * 3 + 1)[0] == 5')
    if not oddpart(oddpart(3 * 13 + 1)[0] - 1)[0] == 1:
        raise ValueError('oddpart(oddpart(3 * 13 + 1)[0] - 1)[0] == 1')
    if not oddpart(3 * 1 + 1)[0] == 1 != 3:
        raise ValueError('oddpart(3 * 1 + 1)[0] == 1 != 3')
    return rows

def moves(w, centres=(-1, 1, 3, 5, 21), cap=5000):
    xs, q = source(w)
    K = len(w)
    M = max(xs)
    out = []
    for c in centres:
        for i, x in enumerate(xs):
            y, h = oddpart(x - c * q)
            if y <= 0 or y >= M:
                continue
            if not gcd(y, q) == 1:
                raise ValueError('gcd(y, q) == 1')
            seq, v, t = orbit(y, 3, q, cap)
            if t is None:
                out.append(dict(c=c, phase=i, h=h, status='cap', steps=len(v)))
                continue
            cyc = seq[t:]
            f = tuple(v[t:])
            rank = (len(cyc), max(cyc))
            down = len(cyc) > 1 and rank < (K, M)
            out.append(dict(c=c, phase=i, h=h, transient=t, target_period=len(cyc), target_word=list(f), target_min=str(Q(min(cyc), q)), target_max=str(Q(max(cyc), q)), rank_down=down, same_cycle=len(cyc) == K and set(cyc) == set(xs)))
    return out

def main():
    prime = (1,) * 12 + (2, 3, 7)
    f0 = (1, 1, 1, 1, 1, 3, 2, 1, 2, 1, 2, 1, 2, 1, 4)
    out = dict(branch_checks=checks(), controls=controls(), moves={})
    for name, w in (('prime', prime), ('terminal', f0), ('native5', (1, 2, 2))):
        r = moves(w)
        out['moves'][name] = r
        pass
        for a in r:
            if a.get('rank_down'):
                pass
    pass
    return out
