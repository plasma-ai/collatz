"""Denominator arithmetic for L108: d(j, a) = 2^j - 3^a residues,
the (s, t, u) decomposition of a modulus, the P2/P3 orders, the
admissible-set formula with lifted representatives, validity and
compatibility, and the shortcut map T. Exact integers only."""

from math import gcd


def t_shortcut(n):
    """The shortcut map T: n/2 for even n, (3n + 1)/2 for odd n."""
    return n // 2 if n % 2 == 0 else (3 * n + 1) // 2


def split_modulus(M):
    """M = 2^s 3^t u with gcd(u, 6) = 1; returns (s, t, u)."""
    s = 0
    while M % 2 == 0:
        M //= 2
        s += 1
    t = 0
    while M % 3 == 0:
        M //= 3
        t += 1
    return s, t, M


def ord_mod(x, m):
    """Order of x in (Z/m)*; convention ord(x mod 1) = 1."""
    if m == 1:
        return 1
    assert gcd(x, m) == 1, (x, m)
    e, y = 1, x % m
    while y != 1:
        y = (y * x) % m
        e += 1
    return e


def periods(M):
    """(P2, P3) for M = 2^s 3^t u: P2 = ord(2 mod 3^t u),
    P3 = ord(3 mod 2^s u)."""
    s, t, u = split_modulus(M)
    return ord_mod(2, 3**t * u), ord_mod(3, 2**s * u)


def d_mod(j, a, M):
    """(2^j - 3^a) mod M without forming the full powers."""
    return (pow(2, j, M) - pow(3, a, M)) % M


def d_of(j, a):
    """The exact denominator 2^j - 3^a (may be negative)."""
    return 2**j - 3**a


def is_valid(a, j):
    """Validity 3^a < 2^j (exact integer power comparison)."""
    return 3**a < 2**j


def is_compatible(alpha, beta):
    """Direction compatibility 3^alpha < 2^beta."""
    return 3**alpha < 2**beta


def formula_set(M):
    """A(M) per the L108 (ii) formula: residues d(j, a) mod M over
    one representative pair per ((j mod P2), (a mod P3)) cell, each
    representative lifted past the floors j >= s, a >= t."""
    s, t, u = split_modulus(M)
    P2, P3 = ord_mod(2, 3**t * u), ord_mod(3, 2**s * u)
    out = set()
    for jstar in range(P2):
        j = jstar
        while j < s:
            j += P2
        for astar in range(P3):
            a = astar
            while a < t:
                a += P3
            out.add(d_mod(j, a, M))
    return out


def period_divisor(alpha, beta, P2, P3):
    """The (iii-b) period divisor L(pi) = lcm(P2 / gcd(beta, P2),
    P3 / gcd(alpha, P3)), convention gcd(0, m) = m."""
    def lcm(x, y):
        return x * y // gcd(x, y)
    return lcm(P2 // gcd(beta, P2), P3 // gcd(alpha, P3))


def lattice_points(base, periods_list, counts):
    """All base + sum n_i pi_i, 0 <= n_i < counts[i], as (a, j)
    pairs; base and periods are (a-component, j-component) pairs."""
    pts = [base]
    for (al, be), c in zip(periods_list, counts):
        pts = [(a + n * al, j + n * be) for (a, j) in pts
               for n in range(c)]
    return pts
