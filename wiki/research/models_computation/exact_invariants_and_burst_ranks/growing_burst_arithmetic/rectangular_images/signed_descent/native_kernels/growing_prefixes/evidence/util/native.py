"""Literal shortcut states, complete affine banks and integer lifts."""
from fractions import Fraction as F
from math import gcd

from .checks import need

P, Q, R = 243, 128, 115


def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def valuation_two(n):
    need(n != 0, 'valuation argument nonzero')
    return (n & -n).bit_length() - 1


def native(seed, count, multiplier=3, carry=1):
    ns, gs, ys, ds, bits, offsets, odds = [seed], [1], [seed], [], [], [0], [0]
    for j in range(count):
        bit = ns[-1] % 2
        bits.append(bit)
        ds.append(carry * bit * gs[-1])
        ns.append((multiplier * ns[-1] + carry) // 2 if bit else ns[-1] // 2)
        gs.append(gs[-1] if bit else multiplier * gs[-1])
        ys.append(gs[-1] * ns[-1])
        offsets.append(multiplier * offsets[-1] + carry * 2**j if bit else offsets[-1])
        odds.append(odds[-1] + bit)
        need(ns[-1] > 0, 'positive literal state')
        need(2 * ys[-1] == multiplier * ys[-2] + ds[-1], 'native state recurrence')
        need((multiplier - 1) * ds[-1] == carry * (multiplier * gs[-2] - gs[-1]),
             'native multiplier and actual affine carry')
        need(2**(j + 1) * ns[-1] == multiplier**odds[-1] * seed + offsets[-1],
             'original affine bank')
    return ns, gs, ys, ds, bits, offsets, odds


def parity_realizer(bits):
    count, offset = 0, 0
    for j, bit in enumerate(bits):
        if bit:
            count += 1
            offset = 3 * offset + 2**j
    modulus = 2**len(bits)
    seed = (-offset * pow(3**count, -1, modulus)) % modulus or modulus
    data = native(seed, len(bits))
    need(data[4] == bits, 'every parity of the positive ordinary realizer')
    return seed, data


def lift(seed, a, data, multiplier=3):
    ns, gs, ys, ds, bits, offsets, odds = data
    b = len(a)
    v = [a[b-j] * gs[j] * 2**(b-j) for j in range(1, b+1)]
    aa = sum(v[j-1] * multiplier**odds[j] for j in range(1, b+1))
    bb = sum(v[j-1] * offsets[j] for j in range(1, b+1))
    source = dot(a, reversed(ys[1:b+1]))
    bill = dot(map(abs, a), reversed(ys[1:b+1]))
    gamma = dot(a, reversed(gs[1:b+1]))
    need(aa * seed + bb == 2**b * source, 'complete integer lift evaluation')
    need(aa == sum(ai * multiplier**(b-i) * 2**i for i, ai in enumerate(a)),
         'geometric original coefficient')
    need(sum(abs(v[j-1]) * (multiplier**odds[j] * seed + offsets[j])
             for j in range(1, b+1)) == 2**b * bill, 'full positive original bill')
    common = gcd(aa, bb)
    if source == 0:
        need(common == abs(aa), 'full source-zero gcd, including the zero image')
    return dict(source=source, bill=bill, gamma=gamma, A=aa, B=bb,
                lift=sum(map(abs, v)), content=common)


def kernel_row(a, data, n, ell, multiplier=3):
    ys, ds, gs = data[2], data[3], data[1]
    b, m = n+1, n+ell+1
    need(len(a) == b and any(a), 'nonzero integer row of exact dimension')
    need(all(sum(a[i] * ds[k-i] for i in range(b)) == 0 for k in range(b, m)),
         'every digit kernel equation')
    source = dot(a, reversed(ys[1:b+1]))
    gamma = dot(a, reversed(gs[1:b+1]))
    need(source % 2**ell == 0, 'finite source divisibility')
    need(dot(a, reversed(gs[ell+1:m+1])) == multiplier**ell * gamma,
         'auxiliary endpoint functional')
    if gamma:
        ratio = max(F(ys[j+ell], ys[j]) * F(2, multiplier)**ell for j in range(1, b+1))
        future = min(data[0][ell+1:m+1])
        bill = dot(map(abs, a), reversed(ys[1:b+1]))
        need(bill * ratio >= future * 2**ell * abs(gamma), 'exact normalized-price lower bound')
        return F(bill, 2**ell * abs(gamma)), F(future) / ratio
    return None, None


def paired_realizer(bits):
    carry, modulus = 0, 1
    for bit in bits:
        carry = P * carry + bit * modulus
        modulus *= Q
    y0 = (-R * carry * pow(pow(P, len(bits), modulus), -1, modulus)) % modulus
    y0 += modulus * ((106-y0) * pow(modulus, -1, R) % R)
    need(y0 > 0 and y0 % R == 106, 'native paired coset')
    x0 = (36*y0-251)//115
    need(x0 > 0 and x0 % 2 == 1 and 115*x0+251 == 36*y0, 'positive paired original')
    ys, offsets = [y0], [0]
    x, pp, qq = x0, 1, 1
    for bit in bits:
        numerator = P*ys[-1] + R*bit
        need(numerator % Q == 0, 'paired divisibility')
        ys.append(numerator // Q)
        for k in ((2, 3) if bit else (3, 2)):
            need(valuation_two(x+1) == k, 'exact native run length')
            z = 3**k * ((x+1) >> k) - 1
            need(valuation_two(z) == 1, 'exact native conductor')
            x = z//2
        need(115*x+251 == 36*ys[-1], 'native paired affine chart at every endpoint')
        offsets.append(P*offsets[-1] + (251+36*bit)*qq)
        pp *= P
        qq *= Q
        need(qq*x == pp*x0+offsets[-1], 'complete original paired bank')
    return x0, ys, offsets


def paired_lift(a, x0, ys, offsets):
    b = len(a)
    aa = bb = weight = 0
    for i, ai in enumerate(a):
        if not ai:
            continue
        j, v = b-i, ai * Q**i
        aa += 115*v*P**j
        bb += v*(115*offsets[j]+251*Q**j)
        weight += abs(v)
    source = dot(a, reversed(ys[1:b+1]))
    bill = dot(map(abs, a), reversed(ys[1:b+1]))
    need(aa*x0+bb == 36*Q**b*source, 'full original paired lift')
    positive_bill = sum(abs(ai*Q**i) * (115*P**(b-i)*x0
                        + 115*offsets[b-i]+251*Q**(b-i))
                        for i, ai in enumerate(a) if ai)
    need(positive_bill == 36*Q**b*bill, 'full paired positive bill')
    return source, bill, aa, bb, weight, gcd(aa, bb)
