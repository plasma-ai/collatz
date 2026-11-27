"""Odd alpha completion costs, including the exact zero-gamma competitor."""

from fractions import Fraction
from itertools import product
from math import gcd

from forks import all_forks, history, image, odd, v2, xgcd
from two_row import ceildiv, certified_factor


def bank_data(H, R):
    a, b, c = R['starts']
    d, r, p, M = (R['d'], R['contacts'][0], R['p'], R['M'])
    ts = [a, b, b + 1, c + 1]
    K = image(H, ts, [R['alpha'], -R['alpha'], -R['beta'], R['beta']], d)
    o = sum(H[1][b + d : b + d + r + 1])
    q = H[1][b + d + r + 1]
    epsilon = H[1][a + d + r] - H[1][b + d + r]
    n, m = (p ** (o - 1), 0) if q == 0 else (0, p**o)
    B = n + m
    t = a + d + r
    W = [
        (p - 1) * H[2][t] * 2 ** (M + r - t),
        ((p - 1) * H[3][t] - 2**t) * 2 ** (M + r - t),
    ]
    if not R['G'] == [
        n * f + m * k + epsilon * R['alpha'] * w for f, k, w in zip(R['F'], K, W)
    ]:
        raise AssertionError(
            "Exact obligation: R['G'] == [n * f + m * k + epsilon * R['alpha'] * w for f, k, w in zip(R['F'], K, W)]"
        )
    if not R['F'] == [k + (p - 1) * R['alpha'] * u for k, u in zip(K, R['U'])]:
        raise AssertionError(
            "Exact obligation: R['F'] == [k + (p - 1) * R['alpha'] * u for k, u in zip(K, R['U'])]"
        )
    alpha_odd = odd(R['alpha'])
    modulus = alpha_odd // gcd(alpha_odd, K[0])
    return dict(
        K=K,
        B=B,
        n=n,
        epsilon=epsilon,
        W=W,
        alpha_odd=alpha_odd,
        completion_modulus=modulus,
    )


def zero_gamma_setup(R, B):
    F = [f - k for f, k in zip(R['F'], B['K'])]
    G = [g - B['B'] * k for g, k in zip(R['G'], B['K'])]
    h = gcd(gcd(*F), gcd(*G))
    F, G = ([x // h for x in F], [x // h for x in G])
    z = R['seed']
    e1, e2 = (F[0] * z + F[1], G[0] * z + G[1])
    E, u, v = xgcd(e1, e2)
    lam = (F[0] * G[1] - F[1] * G[0]) // E
    A0 = u * F[0] + v * G[0]
    if not (lam % 2 and gcd(gcd(lam, E), A0) == 1):
        raise AssertionError('Exact obligation: lam % 2 and gcd(gcd(lam, E), A0) == 1')
    N = abs(lam)
    while gcd(N, E) > 1:
        N //= gcd(N, E)
    factors = certified_factor(N)
    ds = [1]
    for p, e in factors:
        ds = [d * p**j for d in ds for j in range(e + 1)]
    moduli = [(d, A0 * pow(E, -1, d) % d if d > 1 else 0) for d in ds]
    return dict(
        F=F,
        G=G,
        z=z,
        h=h,
        E=E,
        lam=lam,
        A0=A0,
        N=N,
        factors=factors,
        moduli=moduli,
        l=v2(E),
        e1=e1,
        e2=e2,
        B=B['B'],
    )


def candidate(S, a, e):
    f = (a, e - S['z'] * a)
    if gcd(*f) != 1:
        return None
    pre = (a * S['e2'] - S['G'][0] * e, S['F'][0] * e - a * S['e1'])
    g = gcd(*pre)
    u, v = (x // g for x in pre)
    t = -u - S['B'] * v
    raw = [u * x + v * y for x, y in zip(S['F'], S['G'])]
    c = gcd(*raw)
    if not tuple((x // c for x in raw)) in (f, tuple((-x for x in f))):
        raise AssertionError(
            'Exact obligation: tuple((x // c for x in raw)) in (f, tuple((-x for x in f)))'
        )
    if not g == 2 ** min(v2(e), S['l']) * gcd(S['N'], S['E'] * a - S['A0'] * e):
        raise AssertionError(
            "Exact obligation: g == 2 ** min(v2(e), S['l']) * gcd(S['N'], S['E'] * a - S['A0'] * e)"
        )
    return dict(
        primitive=f,
        e=e,
        weights=(u, v, t),
        cost=abs(u) + abs(v) + abs(t),
        Q=Fraction(e, sum(map(abs, f))),
    )


def pure_opt(S, C):
    best = None
    vmax = (C * max(abs(S['e1']), abs(S['e2']))).bit_length() - 1
    e1, e2, A1, A2, B = (S['e1'], S['e2'], S['F'][0], S['G'][0], S['B'])
    linear = ((e2, -A2), (-e1, A1), (e2 - B * e1, B * A1 - A2))
    for v in range(vmax + 1):
        e = 2**v
        for d, r0 in S['moduli']:
            cap = C * 2 ** min(v, S['l']) * d
            lo, hi = (None, None)
            valid = True
            for signs in product((-1, 1), repeat=3):
                coef = sum((s * x for s, (x, y) in zip(signs, linear)))
                rhs = cap - e * sum((s * y for s, (x, y) in zip(signs, linear)))
                if coef > 0:
                    bound = rhs // coef
                    hi = bound if hi is None else min(hi, bound)
                elif coef < 0:
                    bound = ceildiv(-rhs, -coef)
                    lo = bound if lo is None else max(lo, bound)
                elif rhs < 0:
                    valid = False
                    break
            if not valid or lo > hi:
                continue
            residue, step = (r0 * e % d, d)
            if v:
                if residue % 2 == 0:
                    residue += d
                step *= 2
            jlo, jhi = (ceildiv(lo - residue, step), (hi - residue) // step)
            if jlo > jhi:
                continue
            j = (e - S['z'] * residue) // (S['z'] * step)
            for jj in {min(jhi, max(jlo, j)), min(jhi, max(jlo, j + 1))}:
                rec = candidate(S, residue + step * jj, e)
                if not (rec and rec['cost'] <= C):
                    raise AssertionError("Exact obligation: rec and rec['cost'] <= C")
                if best is None or rec['Q'] > best['Q']:
                    best = rec
    return dict(best=best, budget=C, precision_cap=vmax)


def first_cost(S, threshold):

    def qualifies(C):
        result = pure_opt(S, C)
        return result['best'] is not None and result['best']['Q'] > threshold

    lo, hi = (0, 1)
    while not qualifies(hi):
        hi *= 2
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if qualifies(mid):
            hi = mid
        else:
            lo = mid
    return pure_opt(S, hi)


def brute(S, C):
    best = None
    for u in range(-C, C + 1):
        for v in range(-C + abs(u), C - abs(u) + 1):
            t = -u - S['B'] * v
            if not 0 < abs(u) + abs(v) + abs(t) <= C:
                continue
            F = [u * x + v * y for x, y in zip(S['F'], S['G'])]
            e = F[0] * S['z'] + F[1]
            if not e:
                continue
            g = gcd(*F)
            if odd(e // g) == 1:
                Q = Fraction(abs(e), sum(map(abs, F)))
                if best is None or Q > best:
                    best = Q
    return best


def congruence_checks():
    count = 0
    for p, z in ((3, 28), (3, 704), (3, 4092), (3, 5120), (5, 22)):
        H = history(z, p, 1200)
        for j, R in enumerate(all_forks(H, p, max_starts=70)):
            if j == 80:
                break
            B = bank_data(H, R)
            modulus = B['completion_modulus']
            for u in range(-4, 5):
                for v in range(-4, 5):
                    for t in range(-4, 5):
                        if not 0 < abs(u) + abs(v) + abs(t) <= 6:
                            continue
                        J = [
                            u * f + v * g + t * k
                            for f, g, k in zip(R['F'], R['G'], B['K'])
                        ]
                        e = J[0] * z + J[1]
                        if not e:
                            continue
                        gamma = u + B['B'] * v + t
                        content = gcd(*J)
                        cofactor = odd(e // content)
                        mandatory = modulus // gcd(modulus, gamma)
                        if not cofactor % mandatory == 0:
                            raise AssertionError(
                                'Exact obligation: cofactor % mandatory == 0'
                            )
                        if gamma:
                            Q = Fraction(
                                2 ** v2(e // content), sum(map(abs, J)) // content
                            )
                            if not Q <= Fraction(z * gcd(modulus, gamma), modulus):
                                raise AssertionError(
                                    'Exact obligation: Q <= Fraction(z * gcd(modulus, gamma), modulus)'
                                )
                        count += 1
    return count
