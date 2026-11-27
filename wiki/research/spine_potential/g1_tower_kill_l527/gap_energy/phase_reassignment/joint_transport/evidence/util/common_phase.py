"""Exact two-direction norm reduction and fixed-source high-height witnesses."""

import math
import random
from fractions import Fraction as F

import coupled as p


def general_joint(q, N, E, b, h, r, W, D):
    T = (1 << N) * E
    s = min(h, r)
    U = q ** (h - s) * W
    V = (1 << b) * q ** (r - s) * D
    L = U + V
    A, C = q**s * U, q**s * V
    B = T - q**s * L
    p.require(L and B and W % 2 and D % 2 and W % q and D % q, 'joint domain')
    g = math.gcd(U, V)
    e = math.gcd(g, E)
    full, Hf, _, _ = p.norm([A, B, C], q)
    small, Hc, _, _ = p.norm([U, V], q)
    Mf = max(T, abs(A), abs(B), abs(C))
    Mc = max(abs(U), abs(V), abs(L))
    price = F(e**3, E * g**2)
    exact = F(Mf * p.out(L, q), Mc * abs(B)) * price
    p.require(full == small * exact, 'joint identity including smooth content of L')
    p.require(price <= 1, 'outside common gcd cannot be spent twice')
    p.require(Hc * q**s <= 2 * Hf, 'common phase is absent from the intrinsic height')
    p.require(p.nondegenerate([A, B, C]), 'automatic complete nondegeneracy')
    if q**s * abs(L) >= 2 * T:
        p.require(
            full <= 2 * small * price, 'dominant subtotal complete norm comparison'
        )
        branch = 'dominant'
    else:
        p.require(Hf <= 3 * T * Hc, 'balanced subtotal full primitive height bound')
        branch = 'balanced'
    return branch


def joint_audit():
    rng = random.Random(102712)
    result = {}
    for q in (3, 5):
        counts = dict(dominant=0, balanced=0)
        for _ in range(24000):
            N = rng.randrange(3, 20)
            b = rng.randrange(1, N)
            E = rng.choice([1, 7, 11, 77])
            h, r = rng.randrange(1, 24), rng.randrange(1, 24)
            W, D = (
                rng.choice([-77, -11, -7, -1, 1, 7, 11, 77]),
                rng.choice([-77, -11, -7, -1, 1, 7, 11, 77]),
            )
            branch = general_joint(q, N, E, b, h, r, W, D)
            counts[branch] += 1
        result[q] = counts
    return result


def comparison(q, N, E, b, d, r, W, D):
    T = (1 << N) * E
    L = q**d * W - (1 << b) * D
    require = p.require
    require(
        W and D and L and W % 2 and D % 2 and W % q and D % q,
        'prime-to-2q outside coefficients',
    )
    require(q**r >= 2 * T, 'common-phase separation')
    A = q ** (r + d) * W
    C = -(1 << b) * q**r * D
    B = T - q**r * L
    full, Hf, Wf, phif = p.norm([A, B, C], q)
    small, Hc, Wc, phic = p.norm([q**d * W, -(1 << b) * D], q)
    g = math.gcd(W, D)
    e = math.gcd(g, E)
    require(math.gcd(A, B, C) == e, 'full original endpoint gcd')
    require(math.gcd(q**d * W, (1 << b) * D) == g, 'comparison full gcd')
    Mf = max(T, abs(A), abs(B), abs(C))
    Mc = max(abs(q**d * W), abs((1 << b) * D), abs(L))
    ratio = F(Mf * abs(L) * e**3, Mc * abs(B) * E * g**2)
    require(full == small * ratio, 'exact complete-norm joint comparison')
    require(
        full <= 2 * small * F(e**3, E * g**2) <= 2 * small,
        'joint comparison pays endpoint and internal outside gcds',
    )
    require(Hc * q**r <= 2 * Hf, 'primitive height removes the common phase')
    require(p.nondegenerate([A, B, C]), 'whole joint relation is nondegenerate')
    return dict(
        q=q,
        N=N,
        E=E,
        b=b,
        d=d,
        r=r,
        W=W,
        D_hex=hex(D),
        Phi=phif,
        comparison_Phi=phic,
        logH=p.lg(Hf),
        comparison_logH=p.lg(Hc),
        full_gcd=e,
        comparison_gcd=g,
    )


def audit():
    counts = {}
    for q in (3, 5):
        total = 0
        cs = [x for x in (-11, -7, -1, 1, 7, 11) if x % q]
        for N in (4, 8, 12):
            for E in (1, 7, 77):
                T = (1 << N) * E
                r = 1
                while q**r < 2 * T:
                    r += 1
                for b in (1, N // 2, N - 1):
                    for d in (1, 2, 7, 19):
                        for W in cs:
                            for D in cs:
                                comparison(q, N, E, b, d, r, W, D)
                                total += 1
        counts[q] = total
    return counts


def actual_row(q, sign, seed, length):
    x = seed
    y = (q - 2) * x + sign
    source = y
    ts = []
    for n in range(length):
        if x & 1:
            x = (q * x + sign) // 2
            source *= q
            ts = [q * t for t in ts]
        else:
            x //= 2
            ts.append(sign * (1 << n))
        y = (q - 2) * x + sign
        p.require(
            source + sum(ts) == (y << (n + 1)), 'every actual original-source letter'
        )
        p.require((y - sign) % (q - 2) == 0, 'control chart lattice')
    return [source] + ts, y << length


def witnesses():
    records = []
    for q, sign, seed, lengths in [
        (3, 1, 2, (8, 12, 16, 20)),
        (3, -1, 10, (9, 12, 15, 18)),
        (5, 1, 8, (10, 15, 20)),
    ]:
        for length in lengths:
            xs, z = actual_row(q, sign, seed, length)
            N, b = p.vp(z, 2), p.vp(xs[-1], 2)
            nu = p.vp(z, q)
            G = p.out(z, q)
            p.require(
                G == 1 and p.vp(xs[-1], q) == nu,
                'pure smooth endpoint with exact terminal phase',
            )
            p.require(
                p.out(xs[1], q) == p.out(xs[-1], q) == 1,
                'both original directions are smooth',
            )
            d = 1 << (b - 2)
            D = (q**d - 1) // (1 << b)
            p.require(
                (q**d - 1) % (1 << b) == 0 and D % 2 and D % q,
                'exact primitive binomial quotient',
            )
            r = max(1, p.vp(xs[1], q) - nu)
            while q**r < 2 * (1 << N):
                r += 1
            rec = comparison(q, N, 1, b, d, r, 1, D)
            A = q ** (r + d)
            C = -(1 << b) * q**r * D
            B = (1 << N) - q**r
            Ys = [q**nu * t for t in (A, B, C)]
            p.require(
                (Ys[0] - xs[0]) % xs[1] == 0,
                'source transfer uses the first original toll',
            )
            p.require(
                (xs[-1] - Ys[2]) % xs[-1] == 0,
                'terminal transfer uses the last original toll',
            )
            a = (Ys[0] - xs[0]) // xs[1]
            beta = (xs[-1] - Ys[2]) // xs[-1]
            p.require(
                Ys[1] == sum(xs[1:-1]) - a * xs[1] + beta * xs[-1],
                'entire middle residual and both original coefficients retained',
            )
            p.require(sum(Ys) == z, 'same original integer endpoint')
            value, H, W, phi = p.norm(Ys, q)
            exact = F(q ** (r + d), D * (q**r - (1 << N)))
            p.require(value == exact, 'full high-height witness norm')
            p.require(
                (1 << b) < value < (1 << (b + 2)), 'linear clock is really retained'
            )
            p.require(H == q ** (r + d), 'exponential relative-phase height is paid')
            rec.update(
                sign=sign,
                seed=seed,
                original_length=length,
                original_Phi=p.norm(xs, q)[3],
                original_logH=p.lg(p.norm(xs, q)[1]),
                a_out_bits=p.lg(p.out(a, q)) if a else 0,
                beta_out_bits=p.lg(p.out(beta, q)) if beta else 0,
            )
            # d and r regenerate every integer. Avoid an enormous decimal output.
            rec.pop('D_hex')
            records.append(rec)
    return records


def cascade_price():
    """A same-source counterfamily to adding the two local Phi values.

    The intermediate odd outside coefficient L is charged twice locally and
    disappears globally. Its full chain-rule contribution is exactly log L.
    """
    records = []
    for q, sign, seed, length in [(3, 1, 2, 4), (3, -1, 10, 6), (5, 1, 8, 5)]:
        xs, z = actual_row(q, sign, seed, length)
        nu = p.vp(z, q)
        common = q**nu
        T = z // common
        b = p.vp(xs[-1], 2)
        p.require(T == 1 << length, 'fixed smooth actual endpoint')
        for d in (5, 11, 31, 127, 511):
            L = q**d - (1 << b)
            A = q ** (d + 1)
            C = -(1 << b) * q
            B = T - q * L
            p.require(
                B < 0 and A > max(T, abs(B), abs(C)), 'declared sign and height regime'
            )
            full, Hf, _, phif = p.norm([A, B, C], q)
            inside, _, _, phii = p.norm([q**d, -(1 << b)], q)
            boundary, _, _, phib = p.norm([q * L, B], q)
            p.require(
                full == L * inside * boundary, 'exact intermediate outside chain price'
            )
            Ys = [common * v for v in (A, B, C)]
            a = (Ys[0] - xs[0]) // xs[1]
            beta = (xs[-1] - Ys[2]) // xs[-1]
            p.require(xs[0] + a * xs[1] == Ys[0], 'original source lift is integral')
            p.require(
                xs[-1] - beta * xs[-1] == Ys[2], 'original final-toll lift is integral'
            )
            p.require(
                Ys[1] == sum(xs[1:-1]) - a * xs[1] + beta * xs[-1],
                'complete two-direction residual retained',
            )
            p.require(
                sum(Ys) == z and p.norm(Ys, q)[0] == full,
                'same source, endpoint and norm',
            )
            p.require(
                p.nondegenerate([A, B, C])
                and p.nondegenerate([q**d, -(1 << b)])
                and p.nondegenerate([q * L, B]),
                'all three relations nondegenerate',
            )
            records.append(
                dict(
                    q=q,
                    sign=sign,
                    seed=seed,
                    N=length,
                    b=b,
                    d=d,
                    logL=p.lg(L),
                    Phi=phif,
                    inside_Phi=phii,
                    boundary_Phi=phib,
                    logH=p.lg(Hf),
                    a_hex=hex(a),
                    beta_hex=hex(beta),
                )
            )
    return records
