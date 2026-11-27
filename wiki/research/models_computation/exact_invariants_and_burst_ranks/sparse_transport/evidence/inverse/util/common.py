"""Exact integer helpers and an optimization-immune obligation sink."""

_checker = None


def bind(checker):
    global _checker
    _checker = checker


def require(ok, message):
    if _checker is not None:
        _checker.check(message, bool(ok))
    if not ok:
        raise RuntimeError(message)


def valuation(n, p):
    require(n != 0, "valuation of zero")
    e = 0
    while n % p == 0:
        n //= p
        e += 1
    return e

def shortcut(n):
    return (3 * n + 1) // 2 if n % 2 else n // 2

def pi(n):
    require(n > 0 and n % 2 == 1, "pi domain")
    w = n + 1
    j = 0
    for p in (2, 3):
        while w % p == 0:
            w //= p
            j += 1
    return j, w

def Q(x):
    j, v = x
    n = 3**j * v - 1
    return pi(n >> valuation(n, 2))

def height(x):
    j, v = x
    return 2**j * v - 1

def triple(j, m, d, lift=0):
    """Exact binary depth m and at least ternary depth d."""
    b = 2 ** (m + 1)
    c = 3**d
    vb = ((2**m - 1) * pow(3, -j, b)) % b
    vc = pow(2, 1 - j, c)
    v = vb + b * ((vc - vb) * pow(b, -1, c) % c)
    v += lift * b * c
    require(v > 0 and v % 2 and v % 3, "unit")
    require(valuation(3**j * v + 1, 2) == m, "binary depth")
    require((2**j * v - 2) % c == 0, "ternary depth")
    return v

def all_smaller_incoming(target, bound):
    """Complete incoming Q states of height strictly less than bound.

    If H(p)<bound, then 2^r w<=bound and r<=floor(log2 bound).
    Hence 3^r w <= bound*(3/2)^floor(log2 bound). This bounds EVERY
    incoming halving exponent, not a selected tail cutoff.
    """
    h, u = target
    rmax = bound.bit_length() - 1
    amax = bound * 3**rmax // 2**rmax
    states = {}
    count = 0
    for i in range(1, h + 1):
        n = 2**i * 3 ** (h - i) * u - 1
        ell = 1
        while 2**ell * n + 1 <= amax:
            count += 1
            z = 2**ell * n + 1
            r = valuation(z, 3)
            if r:
                p = (r, z // 3**r)
                if height(p) < bound:
                    require(Q(p) == target, "incoming replay")
                    states[p] = {"state": p, "i": i, "ell": ell,
                                 "height": height(p)}
            ell += 1
    return list(states.values()), count
