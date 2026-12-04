"""Exact literal cycle, canonical presentation and actual-normalizer arithmetic."""
from fractions import Fraction as F
from math import gcd
from functools import reduce


def require(ok, message):
    if not ok:
        raise ArithmeticError(message)


PERMS = [(3, 1, 1, 1), (1, 3, 1, 1), (1, 1, 3, 1), (1, 1, 1, 3)]

def word(types, perm, ell, k):
    w = []
    for t, p in zip(types, perm):
        w += list(PERMS[p]) if t == 0 else [1, 1, 1, 1]
    w += [1] * (ell - 1) + [k]
    return w


def states(w):
    K = len(w)
    E = sum(w)
    D = 2 ** E - 3 ** K
    require(D > 0, 'literal_sources: D > 0')
    num = 0
    Ep = 0
    for j, e in enumerate(w):
        num += 3 ** (K - 1 - j) * 2 ** Ep
        Ep += e
    x = [F(num, D)]
    for e in w[:-1]:
        x.append((3 * x[-1] + 1) / 2 ** e)
    require((3 * x[-1] + 1) / 2 ** w[-1] == x[0], 'literal_sources: (3 * x[-1] + 1) / 2 ** w[-1] == x[0]')
    return (x, K, E, D)


def lg(x):
    x = abs(x)
    if not x:
        return None
    n = x.numerator.bit_length() - x.denominator.bit_length()
    return n if x >= F(2) ** n else n - 1


def canonical(xs, inds):
    hs = {i: lg(xs[i]) for i in inds}
    H = max(hs.values())
    ws = {i: 2 ** (H - hs[i]) for i in inds}
    ii = sorted(inds, key=lambda i: ws[i] * xs[i])
    a, b, c = (ws[i] for i in ii)
    cs = [b - c, c - a, a - b]
    if not any(cs):
        cs = [1, -2, 1]
    div = reduce(gcd, cs)
    return {i: c // div for i, c in zip(ii, cs) if c}


def normalized(xs, coeff, D):
    T = sum((c * xs[i] for i, c in coeff.items()))
    if not T:
        return None
    n = T * D
    require(n.denominator == 1, 'local_aliases: n.denominator == 1')
    n = abs(n.numerator)
    s = t = 0
    while n % 2 == 0:
        n //= 2
        s += 1
    while n % 3 == 0:
        n //= 3
        t += 1
    unit = F(1 if T > 0 else -1, 2 ** s * 3 ** t)
    require(unit * T == F(n, D), 'local_aliases: unit * T == F(n, D)')
    return (unit * T, unit, s, t)


def basis(w):
    mu = [F(1)]
    off = [F(0)]
    for e in w[:-1]:
        mu.append(3 * mu[-1] / 2 ** e)
        off.append((3 * off[-1] + 1) / 2 ** e)
    return (mu, off)


def primitive(form):
    pairs = [(int(i), F(c)) for i, c in form]
    den = 1
    for _, c in pairs:
        den = den * c.denominator // gcd(den, c.denominator)
    gg = reduce(gcd, [int(c * den) for _, c in pairs])
    return ([(i, int(c * den) // gg) for i, c in pairs], F(gg, den))


def check_one(e, w, xs):
    f1, u1 = primitive(e['forms'][0])
    f2, u2 = primitive(e['forms'][1])
    K = len(w)
    if sum((i < K // 2 for i, _ in f1)) != 1 or sum((i < K // 2 for i, _ in f2)) != 1:
        return {'status': 'other_cluster_type'}
    if f2[1][0] < f1[1][0]:
        f1, f2, u1, u2 = (f2, f1, u2, u1)
    if [c for _, c in f1] != [c for _, c in f2]:
        return {'status': 'different_primitive_coefficients'}
    a, b, c = [i for i, _ in f1]
    aa, bb, cc = [i for i, _ in f2]
    r = bb - b
    if r < 0 or cc - c != r or w[b:bb] != w[c:cc]:
        return {'status': 'different_upper_words'}
    upper = w[b:bb]
    E = sum(upper)
    P = F(3 ** r, 2 ** E)
    if u2 / u1 != 1 / P:
        return {'status': 'different_unit_ratio'}
    ga = f1[0][1]
    if ga % 2 == 0:
        return {'status': 'even_lower_coefficient'}
    require(w[a:a + r] == upper, 'synchronization: w[a:a + r] == upper')
    eta = u1 * ga / P
    z = sum((u1 * cf * xs[i] for i, cf in f1)) - sum((u2 * cf * xs[i] for i, cf in f2))
    require(z == eta * (xs[a + r] - xs[aa]), 'synchronization: z == eta * (xs[a + r] - xs[aa])')
    require(norm(eta) >= 1, 'synchronization: norm(eta) >= 1')
    return {'status': 'synchronized', 'labels1': [a, b, c], 'labels2': [aa, bb, cc], 'word': upper, 'projected_pair': [a + r, aa], 'scalar': str(eta), 'scalar_norm': str(norm(eta))}


def norm(value):
    if not value:
        return F(0)
    numerator, denominator = abs(value.numerator), value.denominator
    for prime in (2, 3):
        while numerator % prime == 0:
            numerator //= prime
        while denominator % prime == 0:
            denominator //= prime
    return F(numerator, denominator)
