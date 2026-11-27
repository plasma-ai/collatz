"""Literal tests of fixed-row enumeration and two repairs of the smooth slice."""
from fractions import Fraction
from math import gcd
from pathlib import Path
import importlib.util
import json


def require(ok, message):
    if not ok:
        raise ValueError(message)


def S(x):
    if x & 1:
        return (3*x+1)//2
    return 3*x//4 if x % 4 == 0 else (x-2)//4


def v(x, p):
    require(x > 0, "valuation domain")
    k = 0
    while x % p == 0:
        x //= p
        k += 1
    return k


def fac(z):
    L = v(z, 2)
    z >>= L
    K = v(z, 3)
    return z//3**K, L, K


def canonical(x):
    w, L, K = fac(x+3)
    return w*2**(L+3*(K//2))*3**(K % 2)-3


ROWS = {'u': (1, 2, 3, 0), 'p': (0, 2, 7, 0),
        'o': (1, 1, -2, 1), 'op': (1, 3, 12, 2)}


def raw(x):
    L = v(x+3, 2)
    if L >= 3:
        return 'packet', S(S(x))
    if L == 2:
        return 'op', S(S(x))
    return ('o' if x & 1 else 'u' if x % 4 == 0 else 'p'), S(x)


def two_rows():
    found = {}
    for g, (ag, bg, Dg, L0) in ROWS.items():
        for h, (ah, bh, Dh, _) in ROWS.items():
            for t in range(6):
                A, B = ag+ah+2*t, bg+bh+3*t
                D = 3**(ah+2*t)*Dg+Dh*2**(bg+3*t)
                if D == 0:
                    require((g, h, t) == ('o', 'u', 0), 'zero-offset pair')
                    continue
                for K0 in range(9):
                    R = 2**L0*3**(A+K0)
                    Ke = 0
                    while 2**B*3**Ke <= R+abs(D):
                        Le = 0
                        while 2**(B+Le)*3**Ke <= R+abs(D):
                            delta = 2**(B+Le)*3**Ke-R
                            Le += 1
                            if delta == 0 or D % delta:
                                continue
                            w = D//delta
                            if w < 1 or gcd(w, 6) != 1:
                                continue
                            x = w*2**L0*3**K0-3
                            if x < 1:
                                continue
                            gg, y = raw(x)
                            if gg != g:
                                continue
                            w1 = fac(y+3)[0]
                            valid = True
                            for _ in range(t):
                                kind, y = raw(y)
                                if kind != 'packet':
                                    valid = False
                                    break
                            if not valid:
                                continue
                            hh, end = raw(y)
                            if hh != h or fac(end+3)[0] != w:
                                continue
                            W0 = 2*L0+3*K0
                            _, LL, KK = fac(end+3)
                            found[x] = dict(x=x, g=g, t=t, h=h, w=w, w1=w1,
                                            W0=W0, W1=2*LL+3*KK, end=end)
                        Ke += 1
    require(set(found) == {1, 3, 6, 7, 9, 33, 42, 78, 186, 249}, 'two-row list')
    first = [r for r in found.values() if r['w1'] > r['w']]
    require({r['x'] for r in first} == {7, 33, 42, 78, 186}, 'first-return list')
    return sorted(found.values(), key=lambda r: r['x'])


def smooth_repairs(Kmax=256):
    # The proposed original-owner repair accepts a canonical owner on any
    # rough unit. This is a sound local certificate, not a global supplier.
    nondecreasing = []
    skipped_return = []
    portal = {}
    max_times = (0, None)
    for K in range(Kmax+1):
        for L in range(3):
            x0 = 2**L*3**K-3
            if x0 < 1:
                continue
            original = canonical(x0)
            x = x0
            lower = None
            for t in range(1, 200000):
                x = S(x)
                w, LL, KK = fac(x+3)
                if lower is None and canonical(x) < original:
                    lower = (t, x, canonical(x))
                if w == 1:
                    W, W0 = 2*LL+3*KK, 2*L+3*K
                    portal[x] = portal.get(x, 0)+1
                    if W >= W0:
                        nondecreasing.append((x0, x, W0, W, t))
                    if lower and lower[0] < t and len(skipped_return) < 15:
                        skipped_return.append(dict(L=L, K=K, original=original,
                                                   first_smaller=lower,
                                                   first_smooth=(t, x)))
                    if t > max_times[0]:
                        max_times = (t, (L, K))
                    break
            else:
                raise ValueError(('unresolved smooth orbit', L, K))
    require({r[0] for r in nondecreasing} == {3, 15, 51}, 'smooth exceptions')
    return dict(Kmax=Kmax, nondecreasing=nondecreasing,
                early_general_owners=skipped_return, smooth_portals=sorted(portal.items()),
                max_return_time=max_times)


def powers_of_two_exponents():
    # A binary-exponent compression must retain the whole odd cofactor B_h.
    # Just compressing the first long odd run and applying its reflection
    # cannot pay the unchanged canonical original.
    rows = []
    for h in range(1, 13):
        K = 2**h
        x = 2*3**K-3
        original = 2**(3*K//2+1)-3
        B = (3**K-1)//2**(h+2)
        require(B % 2 == 1 and v(x+1, 2) == h+3, 'LTE run')
        peak = x
        for _ in range(h+3):
            require(peak % 2 == 1, 'odd-run guard')
            peak = S(peak)
        require(peak == 3**(h+3)*B-1, 'odd-run endpoint')
        require(peak % 4 == (2 if h % 2 == 0 else 0), 'end guard')
        data = dict(h=h, K=K, initial_odd_run=h+3,
                    B_bits=B.bit_length(), peak_bits=peak.bit_length())
        if h % 2 == 0:
            # The literal reflection word U V^(h+2) at S(peak).
            y = S(peak)
            require(y % 3 == 0, 'reflection U')
            y = 4*y//3
            for _ in range(h+2):
                require(y % 3 == 2, 'reflection V')
                y = (2*y-1)//3
            require(y == (x-1)//2, 'reflection endpoint')
            data['reflection_pays_original'] = y < original
            data['reflection_bits'] = y.bit_length()
            if h >= 4:
                require(y > original, 'reflection obstruction')
        rows.append(data)
    return rows


if __name__ == '__main__':
    print(json.dumps(dict(two_rows=two_rows(), smooth_repairs=smooth_repairs(),
                         exponent_compression=powers_of_two_exponents()), indent=2))
