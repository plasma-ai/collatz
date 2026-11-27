"""Algebraic checks for the proposed Haar coalescence proof; no sampling warrant."""
from .common import ASSETS, ROOT, need

from fractions import Fraction as F
import json

from .core import step



def val2(x, cap=1000):
    if not x:
        return cap
    return (abs(x) & -abs(x)).bit_length() - 1


def vexp(e):
    need(e != 0, "nonzero exponent")
    return 1 if e % 2 else 2 + val2(e)


def normalized_linear_check():
    for e in range(-16, 17):
        for c in range(-128, 129):
            r = F(c, 3**abs(e))
            for b in (0, 1):
                ep, cp = step(e, c, b)
                rp = F(cp, 3**abs(ep))
                if e == 0 and c % 2:
                    m = F(1, 2)
                elif c % 2:
                    m = F(1, 2) if abs(ep) > abs(e) else F(3, 2)
                else:
                    m = F(3**b, 2)
                eta = rp - m*r
                need(abs(eta) <= F(1, 2), "normalized affine noise")
                need(ep-e == (1-2*b if c%2 else 0), "embedded fair walk increment")
                if e == 0 and c % 2:
                    need(abs(eta) == F(1, 6), "departure noise")


def holding_checks():
    bits = 9
    mod = 1 << bits
    for e in list(range(-10, 0)) + list(range(1, 11)):
        v = vexp(e)
        need(v == val2(3**abs(e)-1), "exact exponent valuation")
        for c in (0, 1, -1, 2, -2, 4, -4, 8, 16, 31, 64, 128):
            w = val2(c)
            durations = []
            for x in range(mod):
                z = (pow(3, e, mod)*x + c*pow(3, -max(-e, 0), mod)) % mod
                h = val2(z-x, bits) + 1
                durations.append(min(h, bits+1))
                if w < v:
                    need(h == w+1, "deterministic shorter holding time")
                xx, zz = x, z
                for t in range(min(h, bits)):
                    need((xx%2 == zz%2) == (t < h-1), "parity agreement is an isometry")
                    xx = (3*xx+1)//2 if xx%2 else xx//2
                    zz = (3*zz+1)//2 if zz%2 else zz//2
            mean = F(sum(durations), mod)
            need(mean <= v+2, "uniform expected holding bound")
            if w >= v:
                need(mean == v+2-F(1, 2**(bits-v)), "truncated geometric holding law")


def constants():
    a = F(19, 20)
    need(F(7, 4)**2 > 3 and F(7, 5)**2 < 2, "radical enclosing bounds")
    need(a + F(7, 4)/a == F(1061, 380) < F(14, 5), "weighted mismatch contraction")
    need(F(1 + F(7, 4), 2 * F(7, 5)) == F(55, 56) < 1,
         "same-parity contraction")
    green_bound = 2*(a/(1-a)**2 + 4*a/(1-a))
    need(green_bound == 912 and green_bound/a == 960, "excursion occupation charge")
    need(a/F(7, 5) == F(19, 28) < F(7, 10), "return-chain contraction")
    need(F(7, 10)*4000 + 961 <= 4000-1, "finite-set Foster drift")
    return dict(weight=str(a), green_bound=str(green_bound), excursion_charge=960,
                return_contraction="7/10", return_additive=961, compact_c_bound=16000000)


def zero_controller(c):
    out = []
    e = 0
    while (e, c) != (0, 0):
        need(e == 0, "zero-exponent controller checkpoint")
        if c == 1:
            word = (0, 0, 1)
        elif c == -1:
            word = (1, 0, 0)
        elif c % 2 == 0:
            word = (0,)
        elif c % 4 == 1:
            word = (1, 0)
        else:
            word = (0, 1)
        before = abs(c)
        for b in word:
            e, c = step(e, c, b)
            out.append(b)
        need(e == 0 and abs(c) < before, "strict integer controller reduction")
    return out


def run():
    normalized_linear_check()
    holding_checks()
    data = constants()
    for c in range(-5000, 5001):
        word = zero_controller(c)
        need(len(word) <= 8*max(1, abs(c).bit_length())+3, "controller length bound")
    return data
