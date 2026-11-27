"""Exact finite checks; infinite scope is supplied by the owning proof."""

from fractions import Fraction as F
from functools import lru_cache
from .measure import bound, TH, rho
from .common import require


def T(x, a=3, c=1):
    return (a * x + c) // 2 if x & 1 else x // 2


def data(w, a=3, c=1):
    A, C, D = (1, 0, 1)
    for s in w:
        if s == 'O':
            A, C = (a * A, a * C + c * D)
        D *= 2
    return (A, C, D)


@lru_cache(None)
def finite_paid(x, p, a, c):
    r = rho(a, c)
    if r < TH:
        return True
    if p == 0 or r * F(2, 3) ** p >= TH or x % 3 == 0:
        return False
    if x % 3 == 1:
        return finite_paid(2 * x % 3**p, p, a + 1, c)
    return finite_paid(
        (2 * x - 1) // 3 % 3 ** (p - 1), p - 1, a + 1, c - 1
    ) or finite_paid(4 * x % 3**p, p, a + 2, c)


def cyc(x, a, c):
    seen = {}
    o = []
    while x not in seen:
        seen[x] = len(o)
        o.append(x)
        x = T(x, a, c)
    return set(o[seen[x] :])


def run():
    checks = 0
    for p in range(5):
        for a, c in [(1, 0), (-1, 1), (0, 1), (-2, 2), (2, 0)]:
            for x in range(3**p):
                B = bound(x, p, a, c, F(1, 10000))
                require(0 <= B <= 1, '0 <= B <= 1')
                if finite_paid(x, p, a, c):
                    require(B == 1, 'B == 1')
                checks += 1
    lower = sum((finite_paid(x, 3, 1, 0) for x in range(3**3)))
    old_fresh = TH / (2 * F(2))
    require(F(lower, 3**3) > old_fresh, 'F(lower, 3 ** 3) > old_fresh')
    Fw = 'EOEEEOEOEEEO'
    Gw = 'EEEOOEOEOOEE'
    require(data(Fw) == (81, 2774, 4096), 'data(Fw) == (81, 2774, 4096)')
    require(data(Gw) == (243, 2936, 4096), 'data(Gw) == (243, 2936, 4096)')
    z = 2905
    u, v = (3 * z - 1, z - 1)
    for f, g in zip(Fw, Gw):
        require(f == ('O' if u & 1 else 'E'), "f == ('O' if u & 1 else 'E')")
        require(g == ('O' if v & 1 else 'E'), "g == ('O' if v & 1 else 'E')")
        u, v = (T(u), T(v))
    require(u == v == 173, 'u == v == 173')
    require(
        pow(3, 1024, 4096) == 1 and pow(3, 512, 4096) != 1,
        'pow(3, 1024, 4096) == 1 and pow(3, 512, 4096) != 1',
    )
    require(pow(3, 422, 4096) == z, 'pow(3, 422, 4096) == z')
    for N, c, a in [(2471, 35, 239), (74151, 19, 159)]:
        n = (512 * 2**N - 1024 - 3 * c) // 729
        p = 2 ** (N - 1) - 1
        require(
            n % 256 == a and 0 < p < n and (N % 1024 == 423),
            'n % 256 == a and 0 < p < n and (N % 1024 == 423)',
        )
    require(
        cyc(3, 3, -1).isdisjoint(cyc(7, 3, -1)),
        'cyc(3, 3, -1).isdisjoint(cyc(7, 3, -1))',
    )
    require(
        cyc(3, 5, 1).isdisjoint(cyc(13, 5, 1)), 'cyc(3, 5, 1).isdisjoint(cyc(13, 5, 1))'
    )
    require(
        T(3**3 + 1, 3, -1) % 2 == 0 and Fw[1] == 'O',
        "T(3 ** 3 + 1, 3, -1) % 2 == 0 and Fw[1] == 'O'",
    )
    Af, Cf, Df = data(Fw, 5)
    Ag, Cg, Dg = data(Gw, 5)
    five_defect = -Af + 3 * Cf + Ag - 3 * Cg
    require(five_defect != 0, 'five_defect != 0')
    return {
        'conditional_checks': checks,
        'fresh_lower': str(F(lower, 3**3)),
        'old_fresh_upper': str(old_fresh),
        'fresh_old_bound_refuted': True,
        'generic_join_endpoint': u,
        'five_formal_defect': five_defect,
    }
