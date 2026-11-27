"""Exact reconstruction of positive convolutions and joint affine projections."""

import math
from fractions import Fraction as Q

from sympy import Poly, QQ, invert, symbols


from .common import need as require


def prefixes(w):
    s = [0]
    for a in w:
        s.append(s[-1] + a)
    return lambda j: s[j % len(w)] + (j // len(w)) * s[-1]


def numerator(w, m):
    S = prefixes(w)
    return sum(m ** (len(w) - 1 - j) * 2 ** S(j) for j in range(len(w)))


def literal(w, m, b):
    D = 2 ** sum(w) - m ** len(w)
    root = x = Q(b * numerator(w, m), D)
    out = []
    for a in w:
        require(x.denominator % 2 == 1 and x.numerator % 2 == 1, 'odd rational phase')
        out.append(x)
        z = m * x + b
        require(
            z and abs(z.numerator) & -abs(z.numerator) == 2**a,
            'exact adjacent valuation',
        )
        x = z / 2**a
    require(x == root, 'full literal seam')
    return out


def period(w):
    return next(
        k
        for k in range(1, len(w) + 1)
        if len(w) % k == 0 and w[:k] * (len(w) // k) == w
    )


def replay(r):
    w, v, c = tuple(r['source']), tuple(r['target']), tuple(r['carries'])
    m, b = r['m'], r['offset']
    K, A = len(w), sum(w)
    D = 2**A - m**K
    S, H = prefixes(w), prefixes(v)
    require(len(v) == len(c) == K and sum(v) == A and min(w + v) > 0, 'literal counts')
    require(
        len({(j - z) % K for j, z in enumerate(c)}) == K,
        'actual target label permutation',
    )
    require(period(w) == K, 'original primitive source')
    X, Y = literal(w, m, b), literal(v, m, b)
    require(min(X + Y) > 0 and period(v) > 1, 'positive nontrivial source and target')
    require(math.gcd(abs(D), numerator(w, m)) == r['G'], 'retained source G')
    require((period(v), max(Y)) < (K, max(X)), 'original lexicographic rank')
    require(
        X[0].denominator % Y[0].denominator == 0, 'actual complete conductor retention'
    )
    x = symbols('x')
    f = Poly.from_list([2 ** S(j) for j in reversed(range(K))], x, domain=QQ)
    modulus = Poly(x**K - Q(1, 2**A), x, domain=QQ)
    g = invert(f, modulus)
    require((f * g).rem(modulus) == Poly(1, x, domain=QQ), 'exact polynomial inverse')
    gp = [Q(g.nth(j)) for j in range(K)]
    gd = math.lcm(*(a.denominator for a in gp))
    gn = [int(a * gd) for a in gp]
    exponents = [H(j - z) for j, z in enumerate(c)]
    shift = max(0, -min(exponents))
    rhs = [m**z * 2 ** (e + shift) for z, e in zip(c, exponents)]
    beta = [
        Q(
            2**A * sum(gn[t] * rhs[j - t] for t in range(j + 1))
            + sum(gn[t] * rhs[j - t + K] for t in range(j + 1, K)),
            gd * 2 ** (A + shift),
        )
        for j in range(K)
    ]
    require(min(beta) > 0, 'genuine full-support positive mixture')
    den = math.lcm(*(a.denominator for a in beta))
    bn = [int(a * den) for a in beta]
    bad = math.gcd(den, abs(D))
    require(bad == r['coefficient_bad'], 'exact full-D coefficient denominator')
    target_cut = (-c[0]) % K
    alpha = sum(a * Q(m) ** (-t) for t, a in enumerate(beta)) / (
        Q(m) ** c[0] * Q(2) ** H(-c[0])
    )
    gamma = Y[target_cut] - alpha * X[0]
    alpha0, gamma0 = alpha, gamma
    projection_bad = math.gcd(math.lcm(alpha.denominator, gamma.denominator), abs(D))
    require(
        projection_bad == r['projection_bad'],
        'joint actual-source projection denominator',
    )
    for i in range(K):
        f = v[(target_cut + i) % K]
        require(
            alpha * X[i] + gamma == Y[(target_cut + i) % K],
            'actual source/target phase projection',
        )
        an = alpha * Q(2) ** (w[i] - f)
        gn = (m * gamma + b * (1 - alpha)) / 2**f
        require(
            alpha * m / 2**f == an * m / 2 ** w[i]
            and (m * gamma + b) / 2**f == an * b / 2 ** w[i] + gn,
            'both incident literal rows as affine identities',
        )
        if r['accepted']:
            require(
                math.gcd(math.lcm(alpha.denominator, gamma.denominator), abs(D)) == 1,
                'every transported phase is integral at the whole D',
            )
        alpha, gamma = an, gn
    require((alpha, gamma) == (alpha0, gamma0), 'full affine state closure')
    lam = None
    if r['accepted']:
        lam = (
            pow(2, H(target_cut), abs(D))
            * pow(m, -target_cut, abs(D))
            * alpha0.numerator
            * pow(alpha0.denominator, -1, abs(D))
        ) % abs(D)
        require(
            (numerator(v, m) - lam * numerator(w, m)) % D == 0,
            'all prime-power transport',
        )
    q = X[0].denominator
    xn = [int(z * q) for z in X]
    corrected = 0
    for j, z in enumerate(c):
        weights = [n * 2 ** (S(j - t) + A) for t, n in enumerate(bn)]
        mass = sum(weights)
        require(
            Q(mass, den * 2**A) == Q(m) ** z * Q(2) ** H(j - z),
            'every exact convolution row',
        )
        average = Q(sum(a * xn[(j - t) % K] for t, a in enumerate(weights)), q * mass)
        E = (Y[(j - z) % K] - average) / b
        if j in (0, K - 1):
            cut = j - z
            span = max(c) - min(c)
            crossing = Q(0)
            for i in range(j - span + 1, j + span):
                target_index = i - c[i % K]
                sign = int(i > j and target_index < cut) - int(
                    i < j and target_index > cut
                )
                if sign:
                    crossing += (
                        sign
                        * Q(m) ** (cut - target_index - 1)
                        * Q(2) ** (H(target_index) - H(cut))
                    )
            require(crossing == E, 'finite crossing formula at both boundary cuts')
        ed = E.denominator
        for prime in (2, m):
            while ed % prime == 0:
                ed //= prime
        require(ed == 1, 'crossing correction uses only 2 and multiplier denominators')
        # Unit forcing is itself an actual adjacent-source relation.
        require(
            Y[(j - z) % K] == average + E * (2 ** w[0] * X[1] - m * X[0]),
            'actual-source affine relation including unit/native forcing',
        )
        corrected += E != 0
    return dict(
        name=r['name'],
        primitive_source=K,
        primitive_target=period(v),
        source_q=q,
        target_q=Y[0].denominator,
        source_max=str(max(X)),
        target_max=str(max(Y)),
        support=len(beta),
        carry_span=max(c) - min(c),
        coefficient_bad=bad,
        lam=lam,
        projection_bad=projection_bad,
        nonzero_corrections=corrected,
    )
