"""Exact positive rational source construction and finite identity checks."""
from fractions import Fraction as Q
from math import gcd

def rho(word):
    out, exponent = (0, 0)
    for letter in word:
        out = 3 * out + (1 << exponent)
        exponent += letter
    return out

def source(alpha, reversals, H):
    """Return the original forcing-one word and the common numerator phases."""
    t = len(alpha)
    if not len(reversals) % 2 == 1:
        raise RuntimeError('Failed obligation: len(reversals) % 2 == 1')
    e, f, signs = ([], [], [])
    sign = 1
    for i, letter in enumerate(alpha):
        signs.append(sign)
        if i in reversals:
            if not letter > H:
                raise RuntimeError('Failed obligation: letter > H')
            e.append(letter + sign * H)
            f.append(letter - sign * H)
            sign = -sign
        else:
            e.append(letter)
            f.append(letter)
    w = e + f
    a = sum(alpha)
    D, M = ((1 << a) - 3 ** t, (1 << a) + 3 ** t)
    Delta = D * M
    if not D > 0:
        raise RuntimeError('Failed obligation: D > 0')
    n0, nt = (rho(w), rho(f + e))
    xs, ys = ([], [])
    for ei, fi in zip(e, f):
        xs.append(n0)
        ys.append(nt)
        n0, rem0 = divmod(3 * n0 + Delta, 1 << ei)
        nt, remt = divmod(3 * nt + Delta, 1 << fi)
        if not rem0 == remt == 0:
            raise RuntimeError('Failed obligation: rem0 == remt == 0')
    if not (n0 == ys[0] and nt == xs[0]):
        raise RuntimeError('Failed obligation: n0 == ys[0] and nt == xs[0]')
    return (w, signs, xs, ys, D, M)

def v2(n):
    n = abs(n)
    return (n & -n).bit_length() - 1

def primitive(w):
    pi = [0] * len(w)
    for i in range(1, len(w)):
        j = pi[i - 1]
        while j and w[i] != w[j]:
            j = pi[j - 1]
        if w[i] == w[j]:
            j += 1
        pi[i] = j
    p = len(w) - pi[-1]
    return len(w) % p != 0 or p == len(w)

def balanced_runs(H, r):
    """r reversal letters H+1; other letters 1; 1 < Lambda < 3/2.

    Pick t = floor(r H / log2(3/2)) by exact power comparisons.
    Distribute t letters in r runs with a mechanical balanced schedule.
    """
    t = 2 * r * H
    while 3 ** t >= 1 << t + r * H:
        t -= 1
    while 3 ** (t + 1) < 1 << t + 1 + r * H:
        t += 1
    lengths = [(k + 1) * t // r - k * t // r for k in range(r)]
    alpha, rev = ([], set())
    for n in lengths:
        alpha.extend([1] * (n - 1))
        rev.add(len(alpha))
        alpha.append(H + 1)
    return (alpha, rev)
if __name__ == '__main__':
    import random
    random.seed(8401)
    count = 0
    for _ in range(500):
        H = random.randrange(1, 9)
        t = random.randrange(4, 20)
        r = random.choice([k for k in range(1, min(t, 9) + 1, 2)])
        rev = set(random.sample(range(t), r))
        alpha = [random.randrange(1, 5) + (H if i in rev else 0) for i in range(t)]
        w, signs, xs, ys, D, M = source(alpha, rev, H)
        Delta = D * M
        B, C = (1 << H, (1 << 2 * H) - 1)
        F = C // gcd(C, Delta)
        for i in range(t):
            l, s = (xs[i], ys[i]) if signs[i] > 0 else (ys[i], xs[i])
            if not (l > s and l < B * B * s):
                raise RuntimeError('Failed obligation: l > s and l < B * B * s')
            u = Q(B * (l - s), C * Delta)
            mu = Q(B * B * s - l, C * Delta)
            if not Delta % u.denominator == Delta % mu.denominator == 0:
                raise RuntimeError('Failed obligation: Delta % u.denominator == Delta % mu.denominator == 0')
            if not (u.denominator % 3 and mu.denominator % 3):
                raise RuntimeError('Failed obligation: u.denominator % 3 and mu.denominator % 3')
            if (i - 1) % t in rev:
                if not u.numerator % 3:
                    raise RuntimeError('Failed obligation: u.numerator % 3')
                j = i
                total, n = (0, 0)
                while j % t not in rev:
                    total += alpha[j % t]
                    n += 1
                    j += 1
                Esh = total + alpha[j % t] - H
                delta = Q(l - s, Delta)
                if not v2(delta.numerator) == Esh:
                    raise RuntimeError('Failed obligation: v2(delta.numerator) == Esh')
                o = delta / (1 << Esh)
                if not o.numerator % F == 0:
                    raise RuntimeError('Failed obligation: o.numerator % F == 0')
                if not (o / F).denominator == o.denominator:
                    raise RuntimeError('Failed obligation: (o / F).denominator == o.denominator')
        count += 1
    print('exact swap, positivity, dyadic and normalization checks:', count)
