"""Costed use of the same canonical relation's genuine zero row."""

from fractions import Fraction
from math import gcd

from forks import all_forks, fork_data, history, image, odd, prime_to_6, v2


def shear_test(z, d, abc, C=32):
    H = history(z, 3, 5000)
    R = fork_data(H, 3, d, *abc)
    a, b, c = abc
    cc = [R['alpha'], -R['alpha'], -R['beta'], R['beta']]
    K = image(H, [a, b, b + 1, c + 1], cc, d)
    if not (K[0] % 2 and K[1] == -z * K[0]):
        raise AssertionError('Exact obligation: K[0] % 2 and K[1] == -z * K[0]')
    F, G = (R['F'], R['G'])
    best = None
    pure = None
    first_pure = None
    first_threshold = None
    count = 0
    for u in range(C + 1):
        for v in range(-(C - u), C - u + 1):
            for t in range(-(C - u - abs(v)), C - u - abs(v) + 1):
                cost = u + abs(v) + abs(t)
                if not cost or gcd(gcd(u, v), t) != 1:
                    continue
                B = [u * x + v * y + t * k for x, y, k in zip(F, G, K)]
                e = B[0] * z + B[1]
                if e == 0:
                    continue
                g = gcd(*B)
                if not g == gcd(u * F[0] + v * G[0] + t * K[0], e):
                    raise AssertionError(
                        'Exact obligation: g == gcd(u * F[0] + v * G[0] + t * K[0], e)'
                    )
                f = [x // g for x in B]
                ep = e // g
                Q = Fraction(2 ** v2(ep), sum(map(abs, f)))
                O = dict(
                    weights=[u, v, t],
                    cost=cost,
                    primitive=f,
                    content=g,
                    primitive_value=ep,
                    Q=Q,
                    odd_cofactor=odd(ep),
                )
                count += 1
                if best is None or Q > best['Q']:
                    best = O
                if odd(ep) == 1 and (pure is None or Q > pure['Q']):
                    pure = O
                if odd(ep) == 1 and (first_pure is None or cost < first_pure['cost']):
                    first_pure = O
                if Q > Fraction(z, 3) and (
                    first_threshold is None or cost < first_threshold['cost']
                ):
                    first_threshold = O
    E = gcd(*R['evaluations'])
    old_lambda = R['det'] // E
    new_lambda = gcd(old_lambda, K[0])
    return dict(
        seed=z,
        d=d,
        starts=abc,
        zero_row=K,
        budget=C,
        checked=count,
        old_kernel_multiplier=old_lambda,
        new_kernel_multiplier=new_lambda,
        kernel_index_reduction=abs(old_lambda) // new_lambda,
        best=best,
        best_pure=pure,
        first_pure=first_pure,
        first_threshold=first_threshold,
    )


def index_controls():
    out = []
    for z in (28, 704, 4092, 5120, 837800, 63728128, 9780657631):
        count = 0
        nonpure = 0
        first = None
        for R in all_forks(history(z, 3, 5000), 3, max_starts=100):
            k0 = R['alpha'] * R['U'][0] - R['beta'] * R['V'][0]
            lam = R['det'] // gcd(*R['evaluations'])
            new = gcd(k0, lam)
            residual = prime_to_6(new, 3)
            count += 1
            if residual > 1:
                nonpure += 1
                if first is None:
                    first = dict(
                        starts=R['starts'],
                        d=R['d'],
                        kernel_multiplier=new,
                        nonthree_part=residual,
                        old_multiplier=lam,
                        zero_multiplier=k0,
                    )
        out.append(dict(seed=z, tested=count, non_pure_three=nonpure, first=first))
    return out


def local_controls(rows):
    out = []
    for r in rows:
        H = history(r['seed'], 3, 5000)
        A, B = r['best']['primitive']
        local = []
        for t, (At, Et) in enumerate(zip(H[2], H[3])):
            u = A * 2**t
            v = B * At - A * Et
            g = gcd(u, v)
            u //= g
            v //= g
            local.append((abs(u) + abs(v), t, u, v))
        out.append(
            dict(
                seed=r['seed'],
                starts=r['starts'],
                min_local=min(local),
                simple_matches=[q for q in local if q[0] <= 8],
            )
        )
    return out
