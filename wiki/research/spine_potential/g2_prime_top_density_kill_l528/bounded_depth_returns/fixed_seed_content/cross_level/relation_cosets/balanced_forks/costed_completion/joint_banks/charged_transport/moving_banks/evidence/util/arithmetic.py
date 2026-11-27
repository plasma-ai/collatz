"""Ordinary-source prefixes, exit normal forms and full primitive ratios."""

from fractions import Fraction
from math import gcd


def v2(n):
    n = abs(n)
    if not n:
        raise AssertionError('exact arithmetic obligation')
    return (n & -n).bit_length() - 1


def odd(n):
    n = abs(n)
    return n >> v2(n)


def egcd(a, b):
    old_r, r, old_s, s, old_t, t = (abs(a), abs(b), 1, 0, 0, 1)
    while r:
        q = old_r // r
        old_r, r = (r, old_r - q * r)
        old_s, s = (s, old_s - q * s)
        old_t, t = (t, old_t - q * t)
    return (old_r, old_s * (1 if a >= 0 else -1), old_t * (1 if b >= 0 else -1))


def history(z, length):
    out = [(z, 1, 0, 0)]
    for t in range(length):
        y, a, e, o = out[-1]
        if y % 2 == 0:
            nxt = (3 * y // 2, 3 * a, 3 * e, o + 1)
        else:
            nxt = ((y + 1) // 2, a, e + 2**t, o)
        if not 2 ** (t + 1) * nxt[0] == nxt[1] * z + nxt[2]:
            raise AssertionError('exact arithmetic obligation')
        out.append(nxt)
        if nxt[0] in (2, 3) and t > 4:
            break
    return out


def exits(z, H):
    out = []
    for T in range(1, len(H)):
        y, a, e, o = H[T]
        if y % 2 == 1 and H[T - 1][0] % 2 == 0:
            b = e - 2**T
            n = a * z + b
            if not (n == 2**T * (y - 1) and n > 0):
                raise AssertionError('exact arithmetic obligation')
            u = v2(n)
            out.append(dict(T=T, a=a, b=b, u=u, q=n >> u, O=o, y=y))
    return out


def raw_square_coeff(ex, z, H):
    """Two-prefix realization of S_T=(a^2 z+2ab, b^2) in rows R_T,R_(T+1)."""
    T, y, a, b = (ex['T'], ex['y'], ex['a'], ex['b'])
    n = a * z + b
    j = a * z + 2 * b
    c1 = n * n // 2**T - j * y
    if not n * n % 2**T == 0:
        raise AssertionError('exact arithmetic obligation')
    c0 = j - c1
    RT = (H[T][1], H[T][2])
    RT1 = (H[T + 1][1], H[T + 1][2])
    row = (c0 * RT[0] + c1 * RT1[0], c0 * RT[1] + c1 * RT1[1])
    if not row == (a * a * z + 2 * a * b, b * b):
        raise AssertionError((row, (a * a * z + 2 * a * b, b * b)))
    return abs(c0) + abs(c1)


def Qfrac(row, z):
    x, y = row
    val = x * z + y
    if not val:
        raise AssertionError('exact arithmetic obligation')
    c = gcd(x, y)
    return Fraction(2 ** v2(val // c), (abs(x) + abs(y)) // c)


def bank_tuple(z, bank):
    d = v2(z)
    zp = z >> d
    a, b, u = (bank[0]['a'], bank[0]['b'], bank[0]['u'])
    v, M, s = (2**u, 2 ** (u - d), b >> d)
    if not (b == s * 2**d and s % 2):
        raise AssertionError('exact arithmetic obligation')
    if u - d < 2:
        return None
    A = [ex['a'] for ex in bank]
    Bb = [ex['b'] for ex in bank]
    Cs = [x // a for x in A]
    Ds = [(bb - c * b) // v for bb, c in zip(Bb, Cs)]
    if not all(((bb - c * b) % v == 0 for bb, c in zip(Bb, Cs))):
        raise AssertionError('exact arithmetic obligation')
    Js = [2 * s * c * D + M * D * D for c, D in zip(Cs, Ds)]
    g2, w1, w2 = egcd(Js[1], Js[2])
    g0 = g2 // 2
    if not (g2 % 2 == 0 and g0 % 2 == 1 and g0 % 3):
        raise AssertionError('exact arithmetic obligation')
    wstar = [-(Cs[1] ** 2) * w1 - Cs[2] ** 2 * w2, w1, w2]
    vstar = [
        (-(Cs[1] ** 2) * Js[2] + Cs[2] ** 2 * Js[1]) // g2,
        Js[2] // g2,
        -Js[1] // g2,
    ]
    Bst = sum((w * c * D for w, c, D in zip(wstar, Cs, Ds)))
    Delta = Ds[1] * Ds[2] * (Cs[1] * Ds[2] - Cs[2] * Ds[1])
    if not Delta % g0 == 0:
        raise AssertionError('exact arithmetic obligation')
    tau = Delta // g0
    G = bank[1]['u'] - u
    if not v2(Delta) == G:
        raise AssertionError('exact arithmetic obligation')
    W = lambda i, j: A[i] * Bb[j] - A[j] * Bb[i]
    num = W(0, 1) * W(0, 2) * W(1, 2)
    if not num == Delta * (a * v) ** 3:
        raise AssertionError('exact arithmetic obligation')
    eta = a * (z >> d) * tau
    if not eta * 2**d * g0 * a * a * v**3 == z * num:
        raise AssertionError('exact arithmetic obligation')
    eps_num = sum((w * (ex['a'] * z + ex['b']) ** 2 for w, ex in zip(wstar, bank)))
    if not eps_num % (v * v) == 0:
        raise AssertionError('exact arithmetic obligation')
    eps = eps_num // (v * v)
    if not (eps % 2 and eps % 3):
        raise AssertionError('exact arithmetic obligation')
    if not (
        eps == 2 * (a * Bst * z + 2**d * g0) // v
        and 2 * (a * Bst * z + 2**d * g0) % v == 0
    ):
        raise AssertionError('exact arithmetic obligation')
    rw = (2 * a * v * Bst, 2 * v * 2**d * g0)
    rv = (a * v * M * tau, 0)
    det = abs(rw[0] * rv[1] - rw[1] * rv[0])
    if not det * a * a == 2 * abs(num):
        raise AssertionError('exact arithmetic obligation')
    tau_o = tau >> G
    eta_o = eta >> G
    if not (tau_o % 2 and eta_o % 2):
        raise AssertionError('exact arithmetic obligation')
    return dict(
        d=d,
        zp=zp,
        a=a,
        b=b,
        u=u,
        v=v,
        M=M,
        s=s,
        G=G,
        Cs=Cs,
        Ds=Ds,
        Js=Js,
        g0=g0,
        wstar=wstar,
        vstar=vstar,
        Bst=Bst,
        Delta=Delta,
        tau=tau,
        tau_o=tau_o,
        eta=eta,
        eta_o=eta_o,
        eps=eps,
        times=[ex['T'] for ex in bank],
        O=bank[0]['O'],
        q=[ex['q'] for ex in bank],
        us=[ex['u'] for ex in bank],
    )


def ell2G_row(tp, theta):
    a, d, g0, M = (tp['a'], tp['d'], tp['g0'], tp['M'])
    Bt = tp['Bst'] + M // 2 * tp['tau_o'] * theta
    return ((a * Bt, 2**d * g0), Bt)


def identity_check(tp, z, theta):
    row, Bt = ell2G_row(tp, theta)
    N = tp['eps'] + tp['eta_o'] * theta
    val = row[0] * z + row[1]
    if not val == 2 ** (tp['u'] - 1) * N:
        raise AssertionError('exact arithmetic obligation')
    g = gcd(Bt, tp['g0'])
    if not g == gcd(*row):
        raise AssertionError('exact arithmetic obligation')
    Q = Qfrac(row, z)
    rho = Fraction(
        2 ** (tp['u'] - 1) * abs(N),
        abs(2 ** (tp['u'] - 1) * N - 2 ** tp['d'] * tp['g0'])
        + 2 ** tp['d'] * tp['g0'] * z,
    )
    if not Q / z == Fraction(g, odd(N)) * rho:
        raise AssertionError('height identity')
    if not rho < 1:
        raise AssertionError('exact arithmetic obligation')
    a, g0 = (tp['a'], tp['g0'])
    if a > g0:
        L = v2(N)
        if not Q / z < Fraction(2 ** (L + tp['u'] - 1 - tp['d']), a - g0):
            raise AssertionError('3-adic bound')
        if not odd(N) // g * 2 ** (L + tp['u'] - 1 - tp['d']) >= a - g0:
            raise AssertionError('exact arithmetic obligation')
        if 2 * g0 <= a:
            CT = Fraction(tp['b'] + 2 ** tp['times'][0], a)
            if not Q < Fraction(2**L, 2 ** tp['d']) * z * (z + CT) / tp['q'][0]:
                raise AssertionError('archimedean form')
    return (Q, g, odd(N), rho)


def residue_law(tp, z, thetas):
    m = tp['a'] * tp['zp']
    target = 2 ** tp['d'] * tp['g0'] * pow(2, -(tp['u'] - 1), m) % m if m > 1 else 0
    for th in thetas:
        N = tp['eps'] + tp['eta_o'] * th
        if not (N - target) % m == 0:
            raise AssertionError('residue law')
    return True
