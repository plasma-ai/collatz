"""Exact controls for fixed-source finite moments.

Run from this directory or pass its output JSON path. No uniform moment bound
is asserted. The B12 enclosure uses multiplier energy, unlike L10863's Psi.
"""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from pathlib import Path
import json
import sys
from joint_likelihood import window, val3

def iroot(a, n):
    if not a:
        return 0
    x = 1 << (a.bit_length() + n - 1) // n
    while True:
        y = ((n - 1) * x + a // x ** (n - 1)) // n
        if y >= x:
            if not x ** n <= a < (x + 1) ** n:
                raise ValueError('Failed mathematical obligation: x ** n <= a < (x + 1) ** n')
            return x
        x = y

def price(z, O, K):
    num = 2 ** (112 * val3(z + 1) + 64 * 80) * 3 ** (49 * O)
    den = (z + 1) ** 140 * 2 ** (49 * K)
    lo = iroot(num // den, 80)
    if not lo ** 80 * den <= num < (lo + 1) ** 80 * den:
        raise ValueError('Failed mathematical obligation: lo ** 80 * den <= num < (lo + 1) ** 80 * den')
    return (lo, lo + 1)

def flat_fraction(p):
    Elo = Ehi = Flo = Fhi = 0
    intervals = 0
    for z in range(2 ** 12, 2 ** 13):
        x = z
        O = K = 0
        xs = []
        weights = []
        for g in range(200):
            xs.append(x)
            weights.append(price(z, O, K))
            y, k, o = window(x)
            if 2 * y <= z:
                break
            O += o
            K += k
            x = y
        else:
            raise RuntimeError('unresolved B12 head')
        for g, (lo, hi) in enumerate(weights):
            a = (g + 64) ** p
            Elo += a * lo
            Ehi += a * hi
            intervals += 1
            if g + 2 < len(xs) and xs[g + 2] ** 49 * 5 ** 80 > xs[g] ** 49 * 4 ** 80:
                lo, hi = weights[g + 2]
                Flo += a * lo
                Fhi += a * hi
    lower, upper = (F(Flo, Ehi), F(Fhi, Elo))
    rho = F(66, 64) ** p
    threshold = 1 / rho - F(4, 5)
    if not lower > threshold:
        raise ValueError('Failed mathematical obligation: lower > threshold')
    return dict(p=p, lower=str(lower), upper=str(upper), lower_float=float(lower), upper_float=float(upper), threshold=str(threshold), intervals=intervals)

def q(o, b):
    _, k, s = window(3 ** o + b)
    return F(3 ** s * 2 ** (2 * k - s), 5 ** k)

def tilt(o, b, L, odds=F(2)):
    dist = Counter({(o, b): 1})
    for _ in range(L):
        nxt = Counter()
        for (o, b), v in dist.items():
            for t in (0, 1):
                y = b + t * 3 ** o
                bit = y % 2
                new = (3 * y + 1) // 2 if bit else y // 2
                nxt[o + bit, new] += v * odds ** bit
        dist = nxt
    return sum((v * q(o, b) for (o, b), v in dist.items())) / (1 + odds) ** L

def block_data(bits):
    o = c = 0
    prefix = F(1)
    floor = prefix
    for i, b in enumerate(bits):
        if b == '1':
            c = 3 * c + 2 ** i
            o += 1
            prefix *= F(3, 2)
        else:
            prefix /= 2
        floor = min(floor, prefix)
    return (3 ** o, 2 ** len(bits), c, floor)

def periodic_tests():
    pairs = [('1101110', '1110110'), ('110', '101'), ('11110111000', '11110110100')]
    checked = 0
    largest = 0
    records = []
    for pair in pairs:
        for word in pair:
            P, Q, C, floor = block_data(word)
            if not (P > Q and floor >= F(3, 4)):
                raise ValueError('Failed mathematical obligation: P > Q and floor >= F(3, 4)')
            records.append(dict(word=word, P=P, Q=Q, C=C, min_prefix=str(floor)))
        for m in range(1, 5):
            for choices in product(pair, repeat=m):
                word = ''.join(choices)
                P, Q, C, _ = block_data(word)
                D = P - Q
                for n in range(1, 5):
                    mod = Q ** n
                    a = -C * pow(D, -1, mod) % mod
                    z = mod + a
                    x = z
                    for b in word * n:
                        if not x % 2 == int(b):
                            raise ValueError('Failed mathematical obligation: x % 2 == int(b)')
                        x = (3 * x + 1) // 2 if x % 2 else x // 2
                    if not ((D * z + C) % mod == 0 and mod <= D * z + C):
                        raise ValueError('Failed mathematical obligation: (D * z + C) % mod == 0 and mod <= D * z + C')
                    checked += 1
                    largest = max(largest, len(word) * n)
    return dict(checked=checked, largest_prefix_bits=largest, blocks=records)

def main():
    if not (3 ** 631 > 2 ** 1000 and 5 ** 500 < 2 ** 1161):
        raise ValueError('Failed mathematical obligation: 3 ** 631 > 2 ** 1000 and 5 ** 500 < 2 ** 1161')
    if not F(28 * 47, 1000) - 1 > F(1, 4):
        raise ValueError('Failed mathematical obligation: F(28 * 47, 1000) - 1 > F(1, 4)')
    R = F(20195 * 256, 1953125)
    if not R ** 2 < 8:
        raise ValueError('Failed mathematical obligation: R ** 2 < 8')
    if not 3 ** 375 * 2 ** 893 > 5 ** 640:
        raise ValueError('Failed mathematical obligation: 3 ** 375 * 2 ** 893 > 5 ** 640')
    if not (5 ** 63 * 2 ** 250 > 3 ** 250 and 5 ** 1000 > 2 ** 2321):
        raise ValueError('Failed mathematical obligation: 5 ** 63 * 2 ** 250 > 3 ** 250 and 5 ** 1000 > 2 ** 2321')
    boundaries = []
    moving = []
    for H in (2, 3, 4, 8, 16, 32, 64, 128, 256):
        z = 2 ** (H + 1) - 2
        y, k, o = window(z)
        if not (k == H and y == 2 * 3 ** (H - 1) - 1 and (2 * y > z)):
            raise ValueError('Failed mathematical obligation: k == H and y == 2 * 3 ** (H - 1) - 1 and (2 * y > z)')
        if not z // 2 == 2 ** H - 1:
            raise ValueError('Failed mathematical obligation: z // 2 == 2 ** H - 1')
        boundaries.append(dict(H=H, z=str(z), sample=str(y)))
        z = 3 * 2 ** (H - 1) - 1
        y, k, o = window(z)
        if not (k, o, y) == (H, H - 1, (3 ** H - 1) // 2):
            raise ValueError('Failed mathematical obligation: (k, o, y) == (H, H - 1, (3 ** H - 1) // 2)')
        if not (val3(z + 1), val3(y + 1)) == (1, 0):
            raise ValueError('Failed mathematical obligation: (val3(z + 1), val3(y + 1)) == (1, 0)')
        moving.append(dict(H=H, z=str(z), y=str(y), k=k, o=o))
    pointwise = []
    for H, z, o, b in ((2, 5, 1, 1), (4, 22, 2, 4), (5, 61, 3, 26)):
        y, k, s = window(z)
        if not (k, s, y) == (H, o, 3 ** o + b):
            raise ValueError('Failed mathematical obligation: (k, s, y) == (H, o, 3 ** o + b)')
        ratios = {str(L): str(tilt(o, b, L) / q(o, b)) for L in (1, 2, 4, 8)}
        ratios15 = {str(L): str(tilt(o, b, L, F(3, 2)) / q(o, b)) for L in (1, 2, 4, 8)}
        pointwise.append(dict(H=H, z=z, o=o, b=b, y=y, ratios=ratios, ratios15=ratios15))
    if not tilt(2, 4, 1) / q(2, 4) == F(97, 50):
        raise ValueError('Failed mathematical obligation: tilt(2, 4, 1) / q(2, 4) == F(97, 50)')
    if not tilt(2, 4, 1, F(3, 2)) / q(2, 4) == F(237, 125):
        raise ValueError('Failed mathematical obligation: tilt(2, 4, 1, F(3, 2)) / q(2, 4) == F(237, 125)')
    if not (q(2, 2) / q(2, 4) == F(3, 2) and q(3, 20) / q(2, 4) == F(54, 25)):
        raise ValueError('Failed mathematical obligation: q(2, 2) / q(2, 4) == F(3, 2) and q(3, 20) / q(2, 4) == F(54, 25)')
    if not all((tilt(3, 26, L) > q(3, 26) for L in (1, 2, 4, 8))):
        raise ValueError('Failed mathematical obligation: all((tilt(3, 26, L) > q(3, 26) for L in (1, 2, 4, 8)))')
    head_checks = 0
    for z in (13, 20, 27, 31, 81809, 63728127):
        x = z
        O = K = 0
        for g in range(1, 29):
            y, k, o = window(x)
            O += o
            K += k
            if 2 * y <= z:
                break
            A = F(3 ** O * 2 ** (2 * K - O), 5 ** K)
            if not (2 ** g * A) ** 1000 > z ** (47 * g):
                raise ValueError('Failed mathematical obligation: (2 ** g * A) ** 1000 > z ** (47 * g)')
            head_checks += 1
            x = y
    if not (window(81809) == (8191, 16, 8) and window(8191) == (1062881, 12, 12)):
        raise ValueError('Failed mathematical obligation: window(81809) == (8191, 16, 8) and window(8191) == (1062881, 12, 12)')
    if not window(10, 3, -1) == (10, 3, 2):
        raise ValueError('Failed mathematical obligation: window(10, 3, -1) == (10, 3, 2)')
    if not window(208, 5, 1) == (208, 7, 3):
        raise ValueError('Failed mathematical obligation: window(208, 5, 1) == (208, 7, 3)')
    out = dict(constants='all integer certificates passed', flat=[flat_fraction(p) for p in (2, 4)], boundary_family=boundaries, pointwise=pointwise, moving_profile_family=moving, head_coercivity_checks=head_checks, periodic=periodic_tests(), native_q=dict(minus10='144/125', five208='55296/78125'))
    Path(sys.argv[1]).write_text(json.dumps(out, indent=2) + '\n')
    print(json.dumps({k: v for k, v in out.items() if k in ('constants', 'flat', 'head_coercivity_checks', 'native_q')}, indent=2))
    print('periodic tests', out['periodic']['checked'])
if __name__ == '__main__':
    main()
