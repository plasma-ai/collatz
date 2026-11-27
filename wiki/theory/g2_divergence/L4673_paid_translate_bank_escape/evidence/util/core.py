from fractions import Fraction as F

A = F(43, 64)
BETA = {2: F(-29, 16), 3: F(-15, 8), 4: F(-5, 4)}


def T(x):
    return (3 * x + 1) // 2 if x & 1 else x // 2


def v2(z):
    return (z & -z).bit_length() - 1


def d(x):
    return v2(x + 1)


def u(x):
    z = x + 1
    return z >> v2(z)


def Jless(m, n, p=9):
    """exact test J_p(m) < J_p(n), J_p(x)=2^d(x) u(x)^p"""
    return (u(m) ** p) << d(m) < (u(n) ** p) << d(n)


def D(x):
    """Compute the whole envelope with an exact universal future cutoff.

    At clock t, every later contribution is at most 3 log2(y+1)-2t:
    the additional coefficient 3 log2(3/2)-2 is negative. An integer
    power comparison certifies when this is no larger than the maximum
    already found. No conjecture about eventual convergence is used.
    """
    best = 0
    t = 0
    y = x
    while True:
        best = max(best, 3 * d(y) - 2 * t)
        # remaining s'>=t: 3 d <= 3 log2 z_t + 3(s'-t)log2(1.5) ; minus 2 s'
        # max over s'>=t is at s'=t since 3log2(1.5)<2: bound 3log2 z_t - 2t
        if (y + 1) ** 3 <= 2 ** max(0, 2 * t + best):
            return best
        y = T(y)
        t += 1


def E(w):
    """z-deposit: after word w, z -> (3^O z + E)/2^L"""
    v = 0
    for i, b in enumerate(w):
        if b:
            v *= 3
        else:
            v += 2**i
    return v


def seed(w):
    """least x>=0 whose parity word starts with w"""
    O = sum(w)
    L = len(w)
    mod = 2**L
    return ((-E(w) * pow(3**O, -1, mod)) % mod - 1) % mod


def word(x, L):
    out = []
    for _ in range(L):
        out.append(x & 1)
        x = T(x)
    return out


def depthword(blocks):
    """blocks: list of (d,g): 1^d 0^g"""
    w = []
    for dd, g in blocks:
        w += [1] * dd + [0] * g
    return w
