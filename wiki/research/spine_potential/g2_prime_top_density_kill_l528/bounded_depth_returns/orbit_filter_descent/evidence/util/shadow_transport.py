"""Exact finite certificates for shadow crossing and coefficient resets.

Rebuilds the 399-rule palette and its common killing cylinder, the fixed
denominator-nine repair, a one-point reset, and three reset-mass controls.
The infinite implications are proved in L4512 and L4513, not inferred from
these finite ordinary input histories. Normally takes less than a second.
"""

from fractions import Fraction as F
from itertools import product

from .adaptive_affine_game import paid
from .exact import T, carry, residue
from .source_repairs import affine, literal, require


def shadow_interval(depths):
    lo, hi = F(0), F(19, 179)
    for d in reversed(depths):
        a = F(2 ** (d + 1), 3 ** d)
        b = F(3 ** (d - 2) - 2 ** (d - 2), 3 ** d)
        lo, hi = a * lo + b, a * hi + b
    return lo, hi


def paid_source(n, p, b):
    value = F(p * (n + 1), 32 * 17) - 1 + F(8, 27) * (F(p, 8 * 17) + F(b, 17) + 1)
    require(value.denominator == 1 and 0 < value < n, 'paid ordinary source')
    return int(value)


def common_fixture(depths):
    odd = length = c = 0
    for d in depths:
        c = 3 ** d * c + (2 ** (d - 2) - 3 ** (d - 2)) * 2 ** length
        odd += d
        length += d + 1
    modulus = 2 ** length
    r = -c * pow(3 ** odd, -1, modulus) % modulus
    v = r + modulus * (-r * pow(modulus, -1, 17) % 17)
    joint = 17 * modulus
    v += joint * ((59 - 256 * v) * pow(256 * joint, -1, 27) % 27)
    v += 64 * 27 * joint
    n = (256 * v - 59) // 27
    require(27 * n == 256 * v - 59 and v % 17 == 0, 'original depth and odd guard')
    x = n
    for d in (5,) + tuple(depths):
        x, word = literal(x, d + 1)
        require(word == '1' * d + '0', 'one ordinary finite depth cylinder')
    return length, v, n, r, modulus


def palette_crossing():
    depths = (5, 2, 5, 5, 2, 5, 2, 2, 5, 2, 2, 5, 5, 2)
    length, v, n, r, modulus = common_fixture(depths)
    require(length == 63 and n == 2608741776687495223439519, 'common source fixture')
    lo, hi = shadow_interval(depths)
    rules = [(p, b) for p in range(1, 544) for b in range(-340, -16)
             if b % 17 == 0 and paid(17, p, b, 5)]
    require(len(rules) == 399, 'complete stated palette')
    for p, b in rules:
        source = paid_source(n, p, b)
        y, first = literal(source, 3)
        require(first == '111' and 17 * y == p * v + b, 'same source pays initial prefix')
        twos = (p & -p).bit_length() - 1
        horizon = length + twos
        _, word = literal(y, horizon)
        # All admissible v lie in the same residue modulo 17*2^length.
        # Multiplication by p forces precisely these horizon output bits.
        y_residue = ((p * r + b) * pow(17, -1, 2 ** horizon)) % (2 ** horizon)
        require(y % (2 ** horizon) == y_residue, 'forced output parity cylinder')
        require(residue(tuple(map(int, word))) == y_residue, 'word residue independent of fixture')
        sl, sh = (p * lo + b) / 17, (p * hi + b) / 17
        crossed = sl > -1
        for bit in map(int, word):
            sl, sh = (3 ** bit * sl + bit) / 2, (3 ** bit * sh + bit) / 2
            crossed |= sl > -1
        require(crossed, 'every real shadow in this cylinder crosses above -1')
    return len(rules)


def fixed_repair():
    n = 1173343695007
    depths = (5, 5, 2, 5, 5, 2)
    xs = [n]
    for d in depths:
        x, word = literal(xs[-1], d + 1)
        require(word == '1' * d + '0', 'fixed ordinary input profile')
        xs.append(x)
    vs = [F(x + 5, 36) for x in xs[1:-1]]
    require(all(v.denominator == 1 for v in vs) and vs[0] % 17 == 0,
            'one integral normalized chain')
    m = F(435 * n - 77, 544)
    require(m == 938243579647 and 0 < m < n, 'retained source contraction')
    for initial, expected in ((n, 183), (int(m), 254)):
        value = initial
        for steps in range(301):
            if value == 1:
                require(steps == expected, 'finite fixture convergence time')
                break
            value = T(value)
        else:
            raise RuntimeError('finite fixture did not reach 1 within its declared bound')
    states = [(F(435), F(-68)), (F(435), F(-73)), (F(580), F(-101)),
              (F(435), F(-109)), (F(1160, 9), F(-568, 9))]
    words = ('111110', '1', '11110110', '011')
    current, word = literal(int(m), 3)
    require(word == '111' and 17 * current == 435 * vs[0] - 68, 'paid output prefix')
    for i, (d, out) in enumerate(zip((5, 2, 5, 5), words)):
        p, b = states[i]
        pp, bb = states[i + 1]
        require(F(pp, p) * F(3 ** d, 2 ** (d + 1)) == F(3 ** out.count('1'), 2 ** len(out)),
                'exact forced leading multiplier')
        deposit = 2 ** (d - 2) - 3 ** (d - 2)
        require(2 ** len(out) * (pp * F(deposit, 2 ** (d + 1)) + bb)
                - 3 ** out.count('1') * b == 17 * carry(tuple(map(int, out))),
                'exact carry identity through the denominator-nine repair')
        current, seen = literal(current, len(out))
        require(seen == out and 17 * current == pp * vs[i + 1] + bb,
                'repair preserves the same literal output')
    require(current == 57775940327384 and vs[4] % 9 == 8, 'actual new denominator guard')
    lo, hi = shadow_interval((5, 2, 5, 5))
    require((lo, hi) == (F(13083875, 129140163), F(40337, 391473)), 'input shadow interval')
    y0 = int((435 * vs[0] - 68) / 17)
    _, word = literal(y0, 21)
    require(word == '111110111110110011000', 'forced output prefix')
    sl, sh = (435 * lo - 68) / 17, (435 * hi - 68) / 17
    for bit in map(int, word[:20]):
        sl, sh = (3 ** bit * sl + bit) / 2, (3 ** bit * sh + bit) / 2
    require((sl, sh) == (F(-142, 153), F(-2212, 3043)) and -1 < sl <= sh < 0,
            'fixed-source shadow crossing')
    # Rebase the certificate at that anchor, without changing the orbit.
    x = xs[5]
    y = literal(int(m), 23)[0]
    a, b = F(145, 2754), F(-1831, 2754)
    require(x == 274336102864867 and y == 14443985081846 and y == a * x + b,
            'one-point reset anchor')
    aa, bb = a + F(1, x), b - 1
    require(aa * x + bb == y and -1 < bb + 1 - aa < 0, 'same output and negative pole strip')
    require(aa * F(-211, 179) + bb < -1, 'reset whole shadow interval below -1')
    nx, iw = literal(x, 3)
    ny, ow = literal(y, 3)
    require((iw, ow) == ('110', '011'), 'literal continuation after reset')
    pi, ci = affine(iw)
    po, co = affine(ow)
    na = aa * po / pi
    nb = po * bb + co - na * ci
    require(na * nx + nb == ny, 'forced affine transport after reset')
    # The finite repair itself fails the signed and quinary branch identities.
    incoming = ''.join('1' * d + '0' for d in depths[:5])
    output = '111' + ''.join(words)
    for multiplier, sign in ((3, 1), (3, -1), (5, 1)):
        pi, ci = affine(incoming, multiplier, sign)
        po, co = affine(output, multiplier, sign)
        lead = po * F(435, 544) - F(290, 1377) * pi
        offset = po * F(-77, 544) + co - F(290, 1377) * ci + F(3662, 1377)
        require((lead == 0 and offset == 0) == (multiplier == 3 and sign == 1),
                'same-source repair controls')
    return True


def reset_mass():
    for length in (20, 40, 60):
        initial = 2 ** (length + 1) - 1
        x, y, px, py = initial, 1, F(1), F(1)
        a = c0 = F(y + 2, x + 1)
        mass = F(0)
        for _ in range(length):
            ix, iy = x % 2, y % 2
            require(ix == 1, 'fixed ordinary all-odd input prefix')
            nx, ny = T(x), T(y)
            forced = a * F(3) ** (iy - ix)
            anew = F(ny + 2, nx + 1)
            mass += abs(anew - forced)
            x, y, a = nx, ny, anew
            px *= F(3 ** ix, 2)
            py *= F(3 ** iy, 2)
            b = a - 2
            require(y == a * x + b and b + 1 - a == -1 and -2 < b < 0,
                    'bounded offset and fixed negative pole gap')
        require(mass <= F(2, initial + 1), 'arbitrarily small absolute reset mass')
        require(a * px / py / c0 == F(4, 3) ** (length // 2), 'exponentially large normalized drift')
    return True


def strip_identities():
    cases = positive_offsets = 0
    for length in range(1, 6):
        for word in product((0, 1), repeat=length):
            p, c = affine(word)
            deposit = c + 1 - p
            require(deposit >= 0, 'ternary shifted input deposit')
            for ell in range(1, 6):
                py, cy = affine((1,) * ell)
                for a in (F(1, 8), F(1), F(3), F(8)):
                    for delta in (F(-1, 7), F(-1), F(-3)):
                        b = a + delta - 1
                        aa = a * py / p
                        bb = py * b + cy - aa * c
                        require(bb + 1 - aa == py * delta - aa * deposit <= py * delta,
                                'pole inequality does not require nonpositive offsets')
                        cases += 1
                        positive_offsets += b > 0
    p, c = affine('110', 3, -1)
    require(p == F(9, 8) and p * 5 + c == 5, 'signed positive cycle multiplier')
    for multiplier, sign in ((3, -1), (5, 1)):
        p, c = affine('1', multiplier, sign)
        require(c + 1 - p == -1, 'shift-one control deposit is negative')
    return cases, positive_offsets
