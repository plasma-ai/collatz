"""Exact checks of exit shears, their costs, and product completion.

Only finite ordinary-source tests; no infinite occurrence inference.
"""


def require(condition, message):
    if not condition:
        raise ArithmeticError(message)


from fractions import Fraction
from math import gcd


def v2(n):
    n = abs(n)
    if not n:
        raise ValueError('valuation of zero')
    return (n & -n).bit_length() - 1


def height(a, b):
    return abs(a) + abs(b)


def history(z, p=3, sigma=1, length=1000):
    out = [(z, 1, 0)]
    for t in range(length):
        y, a, e = out[-1]
        if y % 2 == 0:
            nxt = (p * y // 2, p * a, p * e)
        else:
            nxt = ((y + sigma) // 2, a, e + sigma * 2**t)
        require(
            2 ** (t + 1) * nxt[0] == nxt[1] * z + nxt[2],
            '2 ** (t + 1) * nxt[0] == nxt[1] * z + nxt[2]',
        )
        out.append(nxt)
    return out


def best_progression(z, value, residue, modulus):
    j = (value - z * residue) // (z * modulus)
    candidates = [residue + modulus * j, residue + modulus * (j + 1)]
    return min(candidates, key=lambda a: (height(a, value - z * a), a))


def centered(a, m):
    a %= m
    return a if 2 * a <= m else a - m


def run():
    cases = [
        (704, 3, 1, 600),
        (28, 3, 1, 400),
        (77032, 3, 1, 700),
        (837800, 3, 1, 800),
        (63728128, 3, 1, 1200),
        (22, 5, 1, 1500),
        (4, 3, -1, 50),
    ]
    counts = dict(
        exits=0,
        noncoprime_source_exits=0,
        products=0,
        transport=0,
        moving_kernel_rows=0,
    )
    cost_witness = None
    rounding_witness = None
    signed = None
    prefix_module_witness = None
    for z, p, sigma, length in cases:
        H = history(z, p, sigma, length)
        if p == 5:
            require(
                all((y % 3 == 1 for y, _, _ in H)), 'all((y % 3 == 1 for y, _, _ in H))'
            )
        if sigma == -1:
            require(
                [y for y, _, _ in H[:4]] == [4, 6, 9, 4],
                '[y for y, _, _ in H[:4]] == [4, 6, 9, 4]',
            )
            require(z - 4 == 0, 'z - 4 == 0')
        d = v2(z)
        kap = (2 * p) ** d
        y, a, e = H[d]
        yy, aa, ee = H[d + 1]
        c0, c1 = (2 ** (d + 1) * yy, -(2**d) * y)
        require(
            (c0 * a + c1 * aa, c0 * e + c1 * ee) == (sigma * kap, -sigma * kap * z),
            '(c0 * a + c1 * aa, c0 * e + c1 * ee) == (sigma * kap, -sigma * kap * z)',
        )
        unit = z // 2**d
        require(
            (p**d * unit + sigma - unit * aa, -unit * ee) == (sigma, -sigma * z),
            '(p ** d * unit + sigma - unit * aa, -unit * ee) == (sigma, -sigma * z)',
        )
        for _, at, et in H:
            require(et % 2**d == 0, 'et % 2 ** d == 0')
            j = et // (sigma * 2**d)
            i = at - p**d * j
            require(
                (i + j * p**d, j * sigma * 2**d) == (at, et),
                '(i + j * p ** d, j * sigma * 2 ** d) == (at, et)',
            )
        if z == 704:
            _, at, et = H[53]
            j = et // 2**d
            i = at - p**d * j
            gg = gcd(at, et)
            ap, bp = (at // gg, et // gg)
            scalar = 2**d // gcd(2**d, bp)
            cp1 = scalar * bp // 2**d
            cp0 = scalar * ap - p**d * cp1
            require(gcd(ap, bp) == 1, 'gcd(ap, bp) == 1')
            require(
                (cp0 + p**d * cp1, 2**d * cp1) == (scalar * ap, scalar * bp),
                '(cp0 + p ** d * cp1, 2 ** d * cp1) == (scalar * ap, scalar * bp)',
            )
            prefix_module_witness = dict(
                z=z,
                t=53,
                early_times=[0, d + 1],
                early_rows=[[1, 0], [p**d, sigma * 2**d]],
                late_row=[at, et],
                early_weights=[i, j],
                early_cost=abs(i) + abs(j),
                late_cost=1,
                primitive=[ap, bp],
                least_early_scalar=scalar,
                primitive_early_weights=[cp0, cp1],
                all_scalar_early_cost=abs(cp0) + abs(cp1),
                primitive_kernel_weights=[p**d * unit + sigma, -unit],
            )
        exits = []
        for T in range(1, length - 100 if length > 100 else length):
            y, a, e = H[T]
            if sigma == 1 and p == 3 and (y <= 3):
                break
            if y % 2 == 0 or H[T - 1][0] % 2:
                continue
            b = e - sigma * 2**T
            n = a * z + b
            k = v2(y - sigma)
            q = (y - sigma) // 2**k
            require(
                q > 0 and gcd(q, 2 * p) == 1 and (gcd(a, b) == 1),
                'q > 0 and gcd(q, 2 * p) == 1 and (gcd(a, b) == 1)',
            )
            require(n == 2 ** (T + k) * q, 'n == 2 ** (T + k) * q')
            require(H[T + k][0] == q + sigma, 'H[T + k][0] == q + sigma')
            if gcd(z, q) > 1:
                counts['noncoprime_source_exits'] += 1
            N = 2 * (T + k)
            q2 = q * q
            A0 = a * a * z + 2 * a * b
            require(A0 % kap == 0, 'A0 % kap == 0')
            m0 = centered(A0 * pow(kap, -1, q2), q2)
            require((kap * m0 - A0) % q2 == 0, '(kap * m0 - A0) % q2 == 0')
            As = (A0 - kap * m0) // q2
            Bs = (b * b + kap * m0 * z) // q2
            require(
                (As * z + Bs, As % kap) == (2**N, 0),
                '(As * z + Bs, As % kap) == (2 ** N, 0)',
            )
            require(abs(m0) * 2 <= q2, 'abs(m0) * 2 <= q2')
            for j in (-2, -1, 0, 1, 2):
                m = m0 + j * q2
                A = (A0 - kap * m) // q2
                B = (b * b + kap * m * z) // q2
                require(
                    (A * z + B, A % kap) == (2**N, 0),
                    '(A * z + B, A % kap) == (2 ** N, 0)',
                )
            Aopt = best_progression(z, 2**N, 0, kap)
            delta = A0 - q2 * Aopt
            require(delta % kap == 0, 'delta % kap == 0')
            mopt = delta // kap
            require(
                (a * a * z + 2 * a * b - delta, b * b + delta * z)
                == (q2 * Aopt, q2 * (2**N - z * Aopt)),
                '(a * a * z + 2 * a * b - delta, b * b + delta * z) == (q2 * Aopt, q2 * (2 ** N - z * Aopt))',
            )
            require(
                height(Aopt, 2**N - z * Aopt) <= height(As, Bs),
                'height(Aopt, 2 ** N - z * Aopt) <= height(As, Bs)',
            )
            Bopt = 2**N - z * Aopt
            require(
                abs(kap * z * mopt + b * b) <= kap * z * q2,
                'abs(kap * z * mopt + b * b) <= kap * z * q2',
            )
            require(
                ((y + sigma) * a - y * a, (y + sigma) * e - y * (e + sigma * 2**T))
                == (sigma * a, -sigma * a * z),
                '((y + sigma) * a - y * a, (y + sigma) * e - y * (e + sigma * 2 ** T)) == (sigma * a, -sigma * a * z)',
            )
            Amove = best_progression(z, 2**N, 0, a)
            jmove = Amove // a
            vmove = sigma * (2 ** (N - T) - jmove * y)
            umove = jmove - vmove
            require(
                (umove * a + vmove * a, umove * e + vmove * (e + sigma * 2**T))
                == (Amove, 2**N - z * Amove),
                '(umove * a + vmove * a, umove * e + vmove * (e + sigma * 2 ** T)) == (Amove, 2 ** N - z * Amove)',
            )
            counts['moving_kernel_rows'] += 1
            if (
                cost_witness is None
                and abs(mopt) > q2
                and (height(As, Bs) > height(Aopt, 2**N - z * Aopt))
            ):
                cost_witness = dict(
                    z=z,
                    p=p,
                    T=T,
                    k=k,
                    q=q,
                    kap=kap,
                    a=a,
                    b=b,
                    m_small=m0,
                    m_opt=mopt,
                    q_squared=q2,
                    small_row=[As, Bs],
                    optimal_row=[Aopt, 2**N - z * Aopt],
                    Q_small=str(Fraction(2**N, height(As, Bs))),
                    Q_opt=str(Fraction(2**N, height(Aopt, 2**N - z * Aopt))),
                )
            around = round(Fraction(2**N, kap * z)) * kap
            if rounding_witness is None and height(around, 2**N - z * around) > height(
                Aopt, 2**N - z * Aopt
            ):
                rounding_witness = dict(
                    z=z,
                    p=p,
                    T=T,
                    N=N,
                    kap=kap,
                    rounded=around,
                    best=Aopt,
                    rounded_height=height(around, 2**N - z * around),
                    best_height=height(Aopt, 2**N - z * Aopt),
                )
            if sigma == -1 and signed is None:
                signed = dict(z=z, T=T, k=k, q=q, kap=kap, a=a, b=b, m_opt=mopt)
            counts['exits'] += 1
            exits.append((T, k, q, a, b, mopt, Bopt))
        for (T, k, q, a, b, mopt, Bopt), (U, l, r, c, d, mnext, Bnext) in zip(
            exits, exits[1:]
        ):
            Qodd = q * r
            N = T + k + U + l
            A0 = a * c * z + a * d + b * c
            B0 = b * d
            require(
                A0 * z + B0 == 2**N * Qodd and A0 % kap == 0,
                'A0 * z + B0 == 2 ** N * Qodd and A0 % kap == 0',
            )
            Aopt = best_progression(z, 2**N, 0, kap)
            delta = A0 - Qodd * Aopt
            require(delta % kap == 0, 'delta % kap == 0')
            require(
                (A0 - delta, B0 + delta * z) == (Qodd * Aopt, Qodd * (2**N - Aopt * z)),
                '(A0 - delta, B0 + delta * z) == (Qodd * Aopt, Qodd * (2 ** N - Aopt * z))',
            )
            counts['products'] += 1
            h = U - T - k
            mult = p**h
            deposit = sigma * (p**h - 2**h) * 2 ** (T + k)
            require(
                c == mult * a and d == mult * b + deposit,
                'c == mult * a and d == mult * b + deposit',
            )
            require(
                gcd(q, r) == gcd(q, p**h - 2**h), 'gcd(q, r) == gcd(q, p ** h - 2 ** h)'
            )
            require(
                kap * z * (mnext - mult**2 * mopt)
                == -2 * mult * b * deposit
                - deposit**2
                + r * r * Bnext
                - mult**2 * q * q * Bopt,
                'kap * z * (mnext - mult ** 2 * mopt) == -2 * mult * b * deposit - deposit ** 2 + r * r * Bnext - mult ** 2 * q * q * Bopt',
            )
            counts['transport'] += 1
    if rounding_witness is None:
        for z in range(2, 150):
            for kap in range(1, 150):
                for N in range(1, 20):
                    best = best_progression(z, 2**N, 0, kap)
                    near = round(Fraction(2**N, z * kap)) * kap
                    if height(best, 2**N - z * best) < height(near, 2**N - z * near):
                        rounding_witness = dict(
                            z=z,
                            kap=kap,
                            N=N,
                            rounded=near,
                            best=best,
                            rounded_height=height(near, 2**N - z * near),
                            best_height=height(best, 2**N - z * best),
                        )
                        break
                if rounding_witness:
                    break
            if rounding_witness:
                break
    require(
        cost_witness is not None and rounding_witness is not None,
        'cost_witness is not None and rounding_witness is not None',
    )
    result = dict(
        counts=counts,
        cost_witness=cost_witness,
        rounding_witness=rounding_witness,
        signed=signed,
        prefix_module_witness=prefix_module_witness,
    )
    return result
