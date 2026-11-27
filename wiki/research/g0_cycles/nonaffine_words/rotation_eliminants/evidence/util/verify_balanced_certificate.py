"""First tests of the unfolded balanced proof, with exact full-H arithmetic."""
from math import gcd
from pathlib import Path
import json

from rotation_tests import carry, need
from twisted_source import pword, qword
from unfolded_eliminants import Unfolded, plus, minus, times


def valuation(value, prime):
    need(value != 0, "nonzero valuation input")
    result = 0
    while value % prime == 0:
        value //= prime
        result += 1
    return result


def check(s, p):
    n = s + p
    t, r = 6 + 12 * s + 16 * p, 11 + 21 * s + 25 * p
    conductor = 2**r - 3**t
    need(conductor > 1 and gcd(s, p) == 1, "source domain")
    ring = Unfolded(t, r)
    mono, add, mul = ring.monomial, ring.add, ring.mul
    z, v0, v1, rho = (6, 11), (12, 21), (16, 25), (-4, -4)
    ell = pow(p, -1, n)
    bx = (1 + s * ell) // n
    by = bx - ell
    x = ring.center((12 * bx - 16 * by, 21 * bx - 25 * by))
    y = z
    nn, ee, length, sign, u, v = n, ell, s, 1, 1, 0
    initial_flip = 2 * ee > nn
    if initial_flip:
        ee, x, y, sign, u, v = nn - ee, ring.center(plus(x, y)), times(-1, y), -sign, u + v, -v
    chain = []
    while True:
        need(0 < ee <= nn // 2 and gcd(nn, ee) == 1, "balanced remainder")
        need(0 < u < n and abs(v) < u and n == u * nn + v * ee, "Euclidean coefficient invariant")
        need((ee * length + sign) % nn == 0, "prefix congruence")
        h = (ee * length + sign) // nn
        need(s == u * length + v * h, "prefix coefficient invariant")
        proposed = tuple((sign * ee * a + u * b) // n for a, b in zip(minus((t, r), z), rho))
        need(all((sign * ee * a + u * b) % n == 0 for a, b in zip(minus((t, r), z), rho)), "integral clock formula")
        need(x == proposed, "centered clock formula")
        need((x[0] > 0) == (sign > 0), "clock sign")
        need(abs(x[1] * t - r * x[0]) < 4 * t, "transverse clock bound")
        endpoint = times(-1, v1) if ee == 1 and sign < 0 else minus(times(-1, v1), y)
        direct_endpoint = plus(times(length, x), times(ee * (length - 1) // nn, y))
        need(ring.evaluate(mono(*endpoint), conductor) == ring.evaluate(mono(*direct_endpoint), conductor), "prefix endpoint")
        full_endpoint = plus(times(nn, x), times(ee - 1, y))
        need(ring.evaluate(mono(*full_endpoint), conductor) == ring.evaluate(mono(*minus(rho, y)), conductor), "full endpoint")
        row = dict(n=nn, e=ee, x=x, y=y, sign=sign, endpoint=endpoint)
        chain.append(row)
        if ee == 1:
            need(x == (v0 if sign > 0 else times(-1, v1)), "terminal clock")
            break
        need(abs(x[0]) >= 20, "interior clock size")
        div, rem = divmod(nn, ee)
        xx, yy = ring.center(plus(times(div, x), y)), x
        uu, vv = div * u + v, u
        ss = -sign
        nn, ee, length = ee, rem, h
        flip = 2 * ee > nn
        row["delta"] = int(not flip)
        if flip:
            ee, xx, yy, ss, uu, vv = nn - ee, ring.center(plus(xx, yy)), times(-1, yy), -ss, uu + vv, -vv
        x, y, sign, u, v = xx, yy, ss, uu, vv

    depth = len(chain)
    need(2**depth <= n, "depth bound")
    need(4 * sum(row["e"] for row in chain) <= 3 * n, "balanced remainder sum")
    clock_span = sum(abs(row["x"][0]) for row in chain)
    need(4 * clock_span <= 3 * t + 16 * depth, "clock span")
    c0, c1 = 90135659, 6960201179
    need(c0 == carry(pword(4)) + 4 * carry(qword(4)), "type zero carry")
    need(c1 == carry(pword(8)) + 4 * carry(qword(8)), "type one carry")
    d0, d1 = mono(12, 0, c0), mono(16, 0, c1)
    d2 = add(d0, ring.scale(d1, -1))
    d = mono(0, -5, 325)
    astar = add(d, mono(12, -4, c1))
    j = mono(0, -11, 14867)
    q, ng = ring.one, {}
    for index in range(depth - 1, -1, -1):
        row = chain[index]
        x, y = row["x"], row["y"]
        xm = mono(*x)
        denominator = add(xm, ring.scale(ring.one, -1))
        boundary = add(mul(astar, mono(*times(-1, y))), ring.scale(mul(d0, xm), -1))
        if row["e"] == 1 and row["sign"] < 0:
            boundary = add(boundary, mul(d, add(ring.one, ring.scale(mono(*times(-1, y)), -1))))
        if index == depth - 1:
            ng = boundary
        else:
            coef = mul(add(ring.one, ring.scale(mono(*y), -1)), mono(*minus(times(row["delta"], x), y)))
            ng = add(mul(boundary, q), mul(coef, ng))
        q = mul(denominator, q)
    if initial_flip:
        ng = mul(mono(*times(-1, z)), ng)
    numerator = add(ng, mul(add(d0, j), q))
    ks, aa = [key[0] for key in numerator], [key[1] for key in numerator]
    transverse = [a * t - r * k for k, a in numerator]
    need(max(ks) - min(ks) <= clock_span + 18, "numerator support width")
    need(max(transverse) - min(transverse) < (4 * depth + 21) * t, "numerator transverse width")
    need(sum(abs(c) for c in numerator.values()) < (depth + 1) * 2 ** (depth + 33), "coefficient norm")
    raw = sum(c * 2 ** (a - min(aa)) * 3 ** (max(ks) - k) for (k, a), c in numerator.items())
    need(raw != 0, "nonzero unfolded numerator")
    vf = valuation(raw, 3) - max(ks) + sum(max(0, row["x"][0]) for row in chain)
    need(vf == -3 if initial_flip else 0 <= vf <= 3, "three-adic nonvanishing certificate")
    sig = [int(i * p % n >= s) for i in range(n)]
    up = tuple(a for b in sig for a in pword((4, 8)[b])) + (2, 1, 3, 1, 1, 3)
    vp = tuple(a for b in sig for a in qword((4, 8)[b])) + (1, 1, 2, 5, 1, 1)
    source = (carry(up) + 4 * carry(vp)) * pow(3, -t, conductor) % conductor
    need(ring.evaluate(numerator, conductor) == ring.evaluate(q, conductor) * source % conductor, "literal full-conductor transfer")
    value = raw // (2 ** valuation(raw, 2) * 3 ** valuation(raw, 3))
    need(0 < abs(value) < conductor, "finite first-test size")
    return dict(s=s, p=p, counts=[t, r], depth=depth, v3_rational=vf, raw_bits=abs(raw).bit_length(), reduced_bits=abs(value).bit_length(), conductor_bits=conductor.bit_length())


def main():
    count = 0
    distribution = {}
    for n in range(2, 81):
        for s in range(1, n):
            p = n - s
            if gcd(s, p) != 1 or 2 ** (11 + 21 * s + 25 * p) <= 3 ** (6 + 12 * s + 16 * p):
                continue
            row = check(s, p)
            count += 1
            distribution[row["v3_rational"]] = distribution.get(row["v3_rational"], 0) + 1
    extra = [check(s, p) for s, p in ((35, 197), (55, 89), (89, 144))]
    need(3 ** (5 * 818) * 12**65 > 2 ** (6 * 818 + 500) * 818**135, "uniform size base")
    need(3**5 * 818**135 > 2**6 * 819**135, "uniform size induction")
    need((3 * 330750 + 1) ** 5 < 2**8 * 330750**5, "ordinary slope below 8/5")
    need(valuation(16 * 90135659 - 6960201179, 3) == 9, "minus-orientation leading coefficient")
    result = dict(tested=count, domain="coprime s,p>0; s+p<=80; H>0", v3_distribution=distribution, additional=extra, exact_uniform_base=True, exact_uniform_induction=True, source_floor_slope=True)
    return result
