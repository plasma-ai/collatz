"""Exact rational identities and explicitly scoped fixtures."""

from math import isqrt

from .checks import require
from .core import affine, at


def run():

    def factors(n):
        out = []
        p = 2
        while p * p <= n:
            if n % p == 0:
                out.append(p)
                while n % p == 0:
                    n //= p
            p += 1
        if n > 1:
            out.append(n)
        return out

    def coc(f, g, m):
        return (g[0] * f[0] % m, (g[0] * f[1] + g[1]) % m)

    def power(f, k, m):
        out = (1, 0)
        while k:
            if k % 2:
                out = coc(out, f, m)
            f = coc(f, f, m)
            k //= 2
        return out

    J = 3**19 + 2**30
    require(
        all((J % a for a in range(2, isqrt(J) + 1))),
        'all((J % a for a in range(2, isqrt(J) + 1)))',
    )
    L = 124222405
    fac = factors(L)
    av = -8 * pow(9, -1, J) % J
    require(
        (J - 1) % L == 0 and pow(av, L, J) == 1,
        '(J - 1) % L == 0 and pow(av, L, J) == 1',
    )
    require(
        all((pow(av, L // p, J) != 1 for p in fac)),
        'all((pow(av, L // p, J) != 1 for p in fac))',
    )
    A = (1, 2)
    B = (1, 2, 3)
    P = A * 7 + B
    Q = A * 8 + B
    fa, fb = (affine(P), affine(Q))
    c = fa[1] / (1 - fa[0])
    d = at(fb, c) - c
    mod = J**3

    def red(z):
        return z.numerator * pow(z.denominator, -1, mod) % mod

    ac, bc, dc = (red(fa[0]), red(fb[0]), red(d))
    f = coc(power((bc, dc), 2, mod), power((ac, 0), L, mod), mod)
    V = (1 - f[0]) % mod
    T = f[1]
    require(
        V % J == T % J == 0 and V % (J * J) != 0 and (T % (J * J) != 0),
        'V % J == T % J == 0 and V % (J * J) != 0 and (T % (J * J) != 0)',
    )
    u_res = T // J * pow(V // J, -1, J) % J
    require(u_res != 0, 'u_res != 0')
    (red(c) + u_res) % J
    r = fa[0] ** 300
    u_bound = r * d * (1 + fb[0]) / (1 - r * fb[0] ** 2)
    require(
        r * fb[0] ** 2 < 1 and 80 < c < c + u_bound < 81 and (L > 300),
        'r * fb[0] ** 2 < 1 and 80 < c < c + u_bound < 81 and (L > 300)',
    )
