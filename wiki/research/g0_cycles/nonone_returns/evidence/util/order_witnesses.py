"""Replay the binary-order counterexamples from explicit words, without search caches.

Every ordinary witness follows its native valuations. Every rational cycle
is closed and positive but is explicitly not an ordinary countercycle.
"""

from fractions import Fraction as F
from tools import Checker

CHECK = Checker(quiet=True)


def require(test, message):
    CHECK.check(message, test)
    if not test:
        raise ValueError(message)


def rho(word):
    value = a = 0
    for e in word:
        value = 3 * value + 2**a
        a += e
    return value


def step(x, multiplier=3, forcing=1):
    y = multiplier * x + forcing
    require(y != 0, 'nonzero native numerator')
    n = y.numerator
    e = 0
    while n % 2 == 0:
        n //= 2
        e += 1
    require(e >= 1, 'odd source has a positive valuation')
    return y / 2**e, e


def follow(x, word, multiplier=3, forcing=1):
    for e in word:
        require(
            x.denominator % 2 == 1 and x.numerator % 2 == 1, 'native odd rational state'
        )
        x, actual = step(x, multiplier, forcing)
        require(actual == e, 'native valuation matches the word')
    return x


def pair_edge(d, L, aa, bb):
    possible = False
    for x in (1, 3, 7):
        e = 2 if x == 1 else 1
        y = (2**d * x + L) % 8
        f = 2 if y == 1 else (1 if y in (3, 7) else 0)
        if (e, f) == (aa, bb):
            possible = True
    require(possible, 'pair edge has a native dyadic residue')
    num = 3 * L + 1 - 2**d
    require(num % 2**bb == 0, 'integer carry edge')
    return d + aa - bb, num // 2**bb


def trace(d, L, aa, bb):
    require(len(aa) == len(bb), 'synchronous odd steps')
    for a, b in zip(aa, bb):
        d, L = pair_edge(d, L, a, b)
    return d, L


FAMILIES = [
    dict(
        name='ordinary_order',
        D=26,
        E=22,
        carry=(6, -63),
        loop='2',
        repeats=[1, 2, 3],
        pa='222222222122121',
        pb='121111221211221',
        sa='11112112211',
        sb='22212222212',
    ),
    dict(
        name='binary_sigma',
        D=22,
        E=22,
        carry=(2, -3),
        loop='2',
        repeats=[9, 10, 11],
        pa='2111222221222212121221222211111111',
        pb='1111111212111222222222111221212121',
        sa='12122222121112112211',
        sb='21112121212212222212',
    ),
    dict(
        name='seven_residual_sigma',
        D=70,
        E=70,
        carry=(4, -69),
        loop='122',
        repeats=[21, 24],
        pa='22222222212212221111121212111111212',
        pb='11221211211121122111122122221112112',
        sa='111211222211211211',
        sb='122221112221112222',
    ),
]


def replay_family(spec):
    pa, pb, sa, sb, loop = [
        list(map(int, spec[key])) for key in ('pa', 'pb', 'sa', 'sb', 'loop')
    ]
    D, E = spec['D'], spec['E']
    require(trace(0, D, pa, pb) == spec['carry'], 'entry to the fixed carry loop')
    require(trace(*spec['carry'], loop, loop) == spec['carry'], 'repeatable carry loop')
    require(trace(*spec['carry'], sa, sb) == (0, -E), 'debt repayment and reversal')
    out = []
    for r in spec['repeats']:
        alpha, beta = pa + loop * r + sa, pb + loop * r + sb
        k, a = len(alpha), sum(alpha)
        require((len(beta), sum(beta)) == (k, a), 'equal count pair')
        u, v = 2**a, 3**k
        ra, rb = rho(alpha), rho(beta)
        require(u > v and k < a < 2 * k, 'contracting binary cell')
        require(ra - rb == D * v + E * u, 'positive carry equation')
        x = ((u - ra) * pow(v, -1, 2 * u)) % (2 * u)
        y = x + D
        xx, yy = follow(F(x), alpha), follow(F(y), beta)
        require(xx - yy == E and x > 0 and yy > 0, 'ordinary order reversal')
        rec = dict(
            name=spec['name'],
            r=r,
            k=k,
            a=a,
            alpha=alpha,
            beta=beta,
            rho_alpha=ra,
            rho_beta=rb,
            u=u,
            v=v,
            inputs=[x, y],
            outputs=[str(xx), str(yy)],
            input_gap=D,
            output_gap=E,
        )
        if D == E:
            x0 = F(ra - D * u, u - v)
            x1 = x0 + D
            require(x0 > 0 and x0.denominator > 1, 'positive nonordinary cycle')
            require(
                follow(x0, alpha) == x1 and follow(x1, beta) == x0,
                'actual cyclic antipodes',
            )
            require(
                (u - v) % x0.denominator == 0, 'remaining denominator divides delta'
            )
            w = alpha + beta
            period = next(
                p
                for p in range(1, len(w) + 1)
                if len(w) % p == 0 and w == w[:p] * (len(w) // p)
            )
            rec.update(
                cycle_start=str(x0),
                antipode=str(x1),
                denominator=x0.denominator,
                delta=u - v,
                sigma=u + v,
                primitive_period=period,
                conductor_multiple_of_seven=((u * u - v * v) % 7 == 0),
            )
            if spec['name'] == 'seven_residual_sigma':
                require(
                    (2 * a - k) % 3 == 0 and (u * u - v * v) % 7 == 0, 'seven residual'
                )
        out.append(rec)
    return out


def controls():
    fixtures = [
        (3, -1, 5, [1, 2]),
        (3, -1, 17, [1, 1, 1, 2, 1, 1, 4]),
        (5, 1, 13, [1, 1, 5]),
        (5, 1, 17, [1, 3, 3]),
        (3, 1, -1, [1]),
        (3, 1, -5, [1, 2]),
        (3, 1, -17, [1, 1, 1, 2, 1, 1, 4]),
    ]
    for a, c, x, w in fixtures:
        require(follow(F(x), w, a, c) == x, 'native signed or multiplier control')
    require(
        follow(F(33), [2, 2]) == 19 and follow(F(545), [2, 2]) == 307,
        'both first local inputs have an ordinary paired past',
    )
    require(
        follow(F(19), [1]) == 29 and follow(F(307), [1]) == 461,
        'local weighted sign flip on native paired one steps',
    )
    require(307 - 16 * 19 == 3 and 461 - 16 * 29 == -3, 'first local carry signs')
    require(step(F(461))[1] == 3, 'first local example then leaves the grammar')
    require(
        follow(F(513), [2, 2]) == 289 and follow(F(131585), [2, 2]) == 74017,
        'both second local inputs have an ordinary paired past',
    )
    require(
        follow(F(289), [2, 2]) == 163 and follow(F(74017), [2, 2]) == 41635,
        'local sign flip survives a complete paired zero block',
    )
    require(
        74017 - 256 * 289 == 33 and 41635 - 256 * 163 == -93,
        'second local carry signs with unpaid debt eight',
    )
    return len(fixtures)
