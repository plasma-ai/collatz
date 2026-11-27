"""First finite comparison of coefficient-built excess at equal raw budgets.

Uses pairs of actual prefix rows at consecutive odd exits, support <= 2,
and primitive coefficients of l1 norm <= 1024. It exhausts the pairs that
can have positive excess. A completed row uses at most four prefixes.
No finite-data separation is promoted to a hypothesis about DIV or H2.
"""


def require(condition, message):
    if not condition:
        raise ArithmeticError(message)


from collections import defaultdict
from fractions import Fraction
from math import gcd
from completion import history, v2, height, best_progression, centered


def run():
    out = []
    C = 1024
    for z, p, L in [
        (704, 3, 600),
        (77032, 3, 700),
        (837800, 3, 800),
        (63728128, 3, 1200),
        (22, 5, 1500),
    ]:
        H = history(z, p, 1, L)
        ex = []
        for T in range(1, L):
            if p == 3 and H[T][0] <= 3:
                break
            if H[T][0] % 2 and H[T - 1][0] % 2 == 0:
                ex.append(T)
        for T, U in list(zip(ex, ex[1:]))[:4]:
            gap = U - T
            if 2**gap >= C:
                continue
            y, a, b = H[T]
            yy, c, d = H[U]
            e1, e2 = (2**T * y, 2**U * yy)
            best = None
            count = 0
            for s in range(1, (C - 1) // 2**gap + 1, 2):
                u = s * 2**gap
                for v in range(-(C - u), C - u + 1):
                    if not v % 2 or gcd(u, v) != 1:
                        continue
                    e = u * e1 + v * e2
                    if not e:
                        continue
                    excess = v2(e) - U
                    require(excess >= 1, 'excess >= 1')
                    count += 1
                    if best is None or excess > best['excess']:
                        A, B = (u * a + v * c, u * b + v * d)
                        g = gcd(A, B)
                        best = dict(
                            weights=[u, v],
                            raw_cost=u + abs(v),
                            excess=excess,
                            raw_precision=v2(e),
                            primitive_precision=v2(e // g),
                            primitive=[A // g, B // g],
                            Q=str(Fraction(2 ** v2(e // g), height(A, B) // g)),
                        )
            if best is None:
                continue
            u, v = best['weights']
            A, B = (u * a + v * c, u * b + v * d)
            e = A * z + B
            if e < 0:
                u, v, A, B, e = (-u, -v, -A, -B, -e)
            N = v2(e)
            q = e // 2**N
            Aprim = best_progression(z, 2**N, 0, 1)
            delta = A - q * Aprim
            full_A, full_B = (A - delta, B + delta * z)
            require(
                (full_A, full_B) == (q * Aprim, q * (2**N - Aprim * z)),
                '(full_A, full_B) == (q * Aprim, q * (2 ** N - Aprim * z))',
            )
            g = gcd(full_A, full_B)
            require(
                abs((full_A * z + full_B) // g) & abs((full_A * z + full_B) // g) - 1
                == 0,
                'abs((full_A * z + full_B) // g) & abs((full_A * z + full_B) // g) - 1 == 0',
            )
            dd = v2(z)
            unit = z // 2**dd
            coeff = defaultdict(int)
            coeff[T] += u
            coeff[U] += v
            coeff[0] -= delta * (p**dd * unit + 1)
            coeff[dd + 1] += delta * unit
            got = [sum((w * H[t][j] for t, w in coeff.items())) for j in (1, 2)]
            require(got == [full_A, full_B], 'got == [full_A, full_B]')
            best['completed'] = dict(
                odd_divisor=q,
                kernel_multiplier=delta,
                primitive=[full_A // g, full_B // g],
                Q=str(Fraction(2 ** v2(e // g), height(full_A, full_B) // g)),
                exhibited_full_prefix_cost=sum(map(abs, coeff.values())),
                prefix_weights=dict(coeff),
            )
            out.append(
                dict(
                    z=z,
                    p=p,
                    times=[T, U],
                    budget=C,
                    positive_excess_pairs_checked=count,
                    best=best,
                )
            )
    return out
