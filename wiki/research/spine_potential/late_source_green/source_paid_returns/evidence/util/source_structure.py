"""Finite first tests of collision, canonical-prefix, and resolvent arguments.

The source-band histories are exact integers.  Radical equalities are checked
after taking a common integer power; no floating diagnostic proves a bound.
"""
from collections import defaultdict
from fractions import Fraction as F
from math import comb, log2, log
from pathlib import Path
import json
import sys
from joint_likelihood import window, val3

def step(x, a=3, b=1):
    return (a * x + b) // 2 if x & 1 else x // 2

def likelihood(z, n, t=F(6, 5), h=F(11, 10), a=3, b=1):
    x, o = (z, 0)
    for _ in range(n):
        o += x & 1
        x = step(x, a, b)
    return (x, t ** o / h ** n, o)

def collision_test(H=12, G=4):
    groups = defaultdict(list)
    survived = [0] * G
    for z in range(2 ** H, 2 ** (H + 1)):
        x = z
        K = O = 0
        alive = True
        for g in range(1, G + 1):
            k = max(1, x.bit_length() - 1)
            for _ in range(k):
                O += x & 1
                x = step(x)
                K += 1
                alive = alive and 2 * x > z
            if alive:
                if not 4 * K <= 3 * 2 ** H:
                    raise ValueError('Failed mathematical obligation: 4 * K <= 3 * 2 ** H')
                survived[g - 1] += 1
                groups[g, K, O, x].append(z)
    rows = []
    for (g, K, O, x), zs in groups.items():
        if not len(zs) <= 8 * K // 3 + 1:
            raise ValueError('Failed mathematical obligation: len(zs) <= 8 * K // 3 + 1')
        if not 3 * (max(zs) - min(zs)) <= 8 * K:
            raise ValueError('Failed mathematical obligation: 3 * (max(zs) - min(zs)) <= 8 * K')
        rows.append(dict(g=g, K=K, O=O, endpoint=x, sources=zs))
    return dict(H=H, G=G, survived=survived, groups=len(rows), max_multiplicity=max((len(r['sources']) for r in rows)), collisions=[r for r in rows if len(r['sources']) > 1])

def entropy_test():
    alpha = log2(3)
    p = 1 / alpha
    I = 1 + p * log2(p) + (1 - p) * log2(1 - p)
    t, h = (1.5, 1.25)
    delta = log2(t) / alpha - log2(h)
    rstar = log(1 / (alpha - 1)) / log(t)
    f = lambda r: I / r + log2((1 + t ** r) / 2) / r - log2(h)
    rows = []
    for H in (64, 256, 1024, 4096):
        k0 = int(p * H) + 1
        n = sum((comb(H, k) for k in range(k0, H + 1)))
        qnum = sum((comb(H, k) * 3 ** k * 2 ** (2 * H - k) for k in range(k0, H + 1)))
        rows.append(dict(H=H, k0=k0, count=str(n), count_rate=1 - log2(n) / H, conditional_q_log2_over_H=(log2(qnum) - H * log2(5) - log2(n)) / H))
    return dict(p=p, I=I, delta=delta, rstar=rstar, holder_optimum=f(rstar), extremal_sets=rows)

def prefix_tests():
    beta, a = (F(7, 4), F(7, 5))
    rows = []
    panel = {13, 20, 27, 31, 81809, 63728127}
    panel.update((2 ** (H + 1) - 1 for H in (4, 8, 12, 20, 40, 80, 160, 320)))
    panel.update((2 ** u * 3 ** v - 1 for u in (0, 1, 4, 16, 64) for v in (1, 4, 16, 64)))
    panel.update(range(2 ** 12, 2 ** 13))
    checked = 0
    for z in sorted(panel):
        v = val3(z + 1)
        c = (z + 1) // 3 ** v
        m = 2 ** v * c - 1
        if not (m >= 1 and (m + 1) % 3 != 0):
            raise ValueError('Failed mathematical obligation: m >= 1 and (m + 1) % 3 != 0')
        x = m
        for j in range(v):
            if not x & 1:
                raise ValueError('Failed mathematical obligation: x & 1')
            if not x == 3 ** j * 2 ** (v - j) * c - 1:
                raise ValueError('Failed mathematical obligation: x == 3 ** j * 2 ** (v - j) * c - 1')
            x = step(x)
        if not x == z:
            raise ValueError('Failed mathematical obligation: x == z')
        y = z
        K = O = 0
        for _ in range(28):
            y, k, o = window(y)
            K += k
            O += o
        for t, h in ((F(3, 2), F(5, 4)), (F(2), F(3, 2)), (F(6, 5), F(11, 10))):
            kap20 = F(2 ** 63, 3 ** 35) * (h / t) ** 20
            left20 = F(2 ** (28 * v), (z + 1) ** 35) * (t ** O / h ** K) ** 20
            right20 = F(1, (m + 1) ** 35) * kap20 ** v * (t ** (O + v) / h ** (K + v)) ** 20
            if not left20 == right20:
                raise ValueError('Failed mathematical obligation: left20 == right20')
            checked += 1
        if z in (13, 20, 27, 31, 81809, 63728127) or v >= 16:
            rows.append(dict(z=str(z), m=str(m), v=v, K=K, O=O, endpoint=str(y)))
    finite = []
    for z in range(1, 128):
        v = val3(z + 1)
        c = (z + 1) // 3 ** v
        m = 2 ** v * c - 1
        for n in range(12):
            y, q, o = likelihood(z, n)
            yp, qp, op = likelihood(m, v + n)
            if not (y, op) == (yp, o + v):
                raise ValueError('Failed mathematical obligation: (y, op) == (yp, o + v)')
            if not qp == F(12, 11) ** v * q:
                raise ValueError('Failed mathematical obligation: qp == F(12, 11) ** v * q')
            finite.append((z, n, m, v, v + n))
    cert_effective = 3 ** 35 * 12 ** 20 * 2 ** 4 > 2 ** 60 * 11 ** 20
    kap20 = F(2 ** 63 * 11 ** 20, 3 ** 35 * 12 ** 20)
    if not (kap20 > 1 and kap20 < 2 ** 7):
        raise ValueError('Failed mathematical obligation: kap20 > 1 and kap20 < 2 ** 7')
    if not cert_effective:
        raise ValueError('Failed mathematical obligation: cert_effective')
    if not F(19, 50) ** 5 > F(1, 2 ** 7):
        raise ValueError('Failed mathematical obligation: F(19, 50) ** 5 > F(1, 2 ** 7)')
    if not F(177, 100) ** 5 > F(3 ** 7, 2 ** 7):
        raise ValueError('Failed mathematical obligation: F(177, 100) ** 5 > F(3 ** 7, 2 ** 7)')
    sigma_bound = F(10, 11) * F(19, 50) + F(4, 11) * F(177, 100)
    if not sigma_bound == F(272, 275) < 1:
        raise ValueError('Failed mathematical obligation: sigma_bound == F(272, 275) < 1')
    if not (3 ** 5 < 2 ** 8 and F(6, 5) ** 5 > F(11, 10) ** 8):
        raise ValueError('Failed mathematical obligation: 3 ** 5 < 2 ** 8 and F(6, 5) ** 5 > F(11, 10) ** 8')
    if not 2 ** 23 < 3 ** 15:
        raise ValueError('Failed mathematical obligation: 2 ** 23 < 3 ** 15')
    return dict(atom_checks=checked, finite_rectangle_terms=len(finite), panel=rows, kappa20_t12=str(kap20), sigma_upper=str(sigma_bound))

def iroot(n, k):
    if n < 2:
        return n
    x = 1 << (n.bit_length() + k - 1) // k
    while True:
        y = ((k - 1) * x + n // x ** (k - 1)) // k
        if y >= x:
            break
        x = y
    while (x + 1) ** k <= n:
        x += 1
    while x ** k > n:
        x -= 1
    return x

def fifth_enclosure(q, B=192):
    n = iroot((q.numerator << 5 * B) // q.denominator, 5)
    lo = F(n, 2 ** B)
    hi = F(n + 1, 2 ** B)
    if not lo ** 5 <= q < hi ** 5:
        raise ValueError('Failed mathematical obligation: lo ** 5 <= q < hi ** 5')
    return (lo, hi)

def U_bounds(y, L=180):
    lo = hi = F(0)
    for j in range(L):
        x = 2 ** j * y + 1
        q5 = F(10, 11) ** (5 * j) * F(5, 2) ** (5 * val3(x)) / x ** 7
        l, u = fifth_enclosure(q5)
        lo += l
        hi += u
    if not F(4, 5) ** 5 > F(1, 4):
        raise ValueError('Failed mathematical obligation: F(4, 5) ** 5 > F(1, 4)')
    hi += F(11, 3) * F(8, 11) ** L
    return (lo, hi)

def resolvent_tests():
    rows = []
    for n in (3, 4, 6, 8, 12, 16):
        c = 5 if n % 2 else 7
        y = (3 ** n * c + 1) // 8
        if not (8 * y == 3 ** n * c + 1 and y % 3 == 2):
            raise ValueError('Failed mathematical obligation: 8 * y == 3 ** n * c + 1 and y % 3 == 2')
        m = (2 * y - 1) // 3
        if not 4 * m + 1 == 3 ** (n - 1) * c:
            raise ValueError('Failed mathematical obligation: 4 * m + 1 == 3 ** (n - 1) * c')
        if not val3(4 * m + 1) == n - 1:
            raise ValueError('Failed mathematical obligation: val3(4 * m + 1) == n - 1')
        lo, hi = U_bounds(y, L=12 * n + 160)
        term5 = (F(12, 11) * F(10, 11) ** 2 * F(5, 2) ** (n - 1)) ** 5 / (4 * m + 1) ** 7
        l, u = fifth_enclosure(term5)
        lower_ratio = l / hi
        if n >= 8:
            if not lower_ratio > 1:
                raise ValueError('Failed mathematical obligation: lower_ratio > 1')
        rows.append(dict(n=n, c=c, y=y, m=m, ratio_lower=str(lower_ratio), ratio_lower_float=float(lower_ratio), U_upper=str(hi), term_lower=str(l)))
    controls = []
    for z, a, b in ((13, 3, 1), (20, 3, 1), (27, 3, 1), (31, 3, 1), (81809, 3, 1), (63728127, 3, 1), (10, 3, -1), (208, 5, 1)):
        y, k, o = window(z, a, b)
        controls.append(dict(z=z, a=a, b=b, y=y, k=k, o=o, q=str(F(6, 5) ** o / F(11, 10) ** k)))
    return dict(moving_family=rows, controls=controls)

def main():
    out = {}
    for name, fn in (('collisions', collision_test), ('entropy', entropy_test), ('prefix', prefix_tests), ('resolvent', resolvent_tests)):
        out[name] = fn()
        print(name, 'PASS', flush=True)
    Path(sys.argv[1]).write_text(json.dumps(out, indent=2) + '\n')
if __name__ == '__main__':
    main()
