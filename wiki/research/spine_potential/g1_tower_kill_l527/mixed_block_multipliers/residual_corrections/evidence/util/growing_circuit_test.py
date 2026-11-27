"""First test of lengthening the complete (10)^k source circuit.

The time-balanced relation is eta_(2k+d+e)=w^(d+e-2k)*eta_(2k)^2.
All k,d,e tests keep the original source.  A finite empty search does
not exclude a growing family, much less the full H1 supplier.
"""


def need(ok, why):
    if not ok:
        raise RuntimeError(why)


from fractions import Fraction as Q
from math import isqrt


def orbit(n, N):
    xs = [n]
    for _ in range(N):
        x = xs[-1]
        xs.append((3 * x + 1) // 2 if x % 2 else x // 2)
    return xs


def v(p, n):
    e = 0
    while n % p == 0:
        e += 1
        n //= p
    return e


def main():
    hits = []
    positive = 0
    integral = 0
    for k in range(1, 129):
        D = 4**k - 3**k
        for d in range(1, 4 * k + 1):
            den = 3**k * (2**d * 4**k * (2**k - 1) - 2 * D * 3**d)
            if den <= 0:
                continue
            positive += 1
            y = Q(4 * D * D * 3**d, den)
            if y.denominator != 1 or y < 2:
                continue
            integral += 1
            n = int(y) - 1
            xs = orbit(n, 3 * k + d + 1)
            wanted = "10" * k + "1" * d + "0" * k
            actual = "".join((str(x % 2) for x in xs[: len(wanted)]))
            if wanted != actual:
                continue
            need(d == k + v(3, n + 1) + v(3, 2**k - 1), "finite evidence obligation")
            h = 2 * k
            hp = 3 * k + d
            need(
                Q(xs[hp] + 1, xs[0] + 1)
                == Q(3, 2) ** (d - k) * Q(xs[h] + 1, xs[0] + 1) ** 2,
                "finite evidence obligation",
            )
            hits.append(
                dict(
                    k=k,
                    d=d,
                    e=k,
                    source=n,
                    new_head=hp,
                    head_values=[xs[t] for t in [0, h, hp]],
                    parity=actual,
                )
            )
    general_hits = []
    general_integral = []
    for k in range(1, 33):
        H, A = (4**k, 3**k)
        D = H - A
        for d in range(1, 2 * k + 1):
            for e in range(1, 2 * k + 1):
                q = d + e - 2 * k
                m = max(0, -q)
                V, W = (3 ** (d + m), 3 ** (q + m))
                ca = V * A - W * A * A
                cb = 2 * V * D + 3**m * 2**d * H * (2**e - 1) - 4 * W * A * D
                cc = -4 * W * D * D
                roots = []
                if ca == 0:
                    if cb and -cc % cb == 0:
                        roots = [-cc // cb]
                else:
                    disc = cb * cb - 4 * ca * cc
                    if disc < 0:
                        continue
                    sq = isqrt(disc)
                    if sq * sq != disc:
                        continue
                    for num in [-cb + sq, -cb - sq]:
                        if num % (2 * ca) == 0:
                            roots.append(num // (2 * ca))
                for y in set(roots):
                    if y < 2:
                        continue
                    general_integral.append(dict(k=k, d=d, e=e, source=y - 1))
                    if (y - 2) % H:
                        continue
                    n = y - 1
                    hp = 2 * k + d + e
                    xs = orbit(n, hp)
                    wanted = "10" * k + "1" * d + "0" * e
                    actual = "".join((str(x % 2) for x in xs[:-1]))
                    if actual != wanted or xs[-1] % 2 != 1:
                        continue
                    need(
                        Q(xs[hp] + 1, xs[0] + 1)
                        == Q(3, 2) ** q * Q(xs[2 * k] + 1, xs[0] + 1) ** 2,
                        "finite evidence obligation",
                    )
                    general_hits.append(
                        dict(k=k, d=d, e=e, source=n, new_head=hp, parity=actual)
                    )
    result = dict(
        k_max=128,
        d_range="1..4k",
        positive_roots=positive,
        integral_roots=integral,
        compatible_hits=hits,
        unbalanced_test=dict(
            k_max=32,
            d_e_range="1..2k",
            positive_integer_roots=general_integral,
            compatible_hits=general_hits,
        ),
        scope="finite first test; no infinite-family exclusion",
    )
    return result
