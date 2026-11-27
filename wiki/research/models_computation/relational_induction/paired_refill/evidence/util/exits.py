"""Positive-integer separation, bounded detours, and a compact long repair."""

from fractions import Fraction

from .common import (
    A,
    B,
    C,
    D,
    DELTA,
    ES,
    PS,
    V,
    crt,
    follow,
    image,
    native_guard,
    no_descent_at_base,
    require,
    valuation,
)


def constants():
    r, q = 13, 5
    cq = 19 * 3**34 * (A**q - D**q) // DELTA
    kappa = Fraction(2 ** (11 * r + 3) * D**q, 3 * A**q * 3 ** (7 * r))
    beta = -Fraction(2 ** (11 * r + 3) * cq, 3 * A**q * 3 ** (7 * r)) - Fraction(47, 3)
    return cq, kappa, beta


def separation(data):
    cq, kappa, beta = constants()
    require(
        Fraction(1, 2) < kappa < 1 and beta < -6,
        'original price as a function of exit Y',
    )
    words = data['separation_words']
    offsets = (0, 21, 5, 1, 1, 8, 1)
    require(len(words) == 7, 'separation covers every bank head')
    for e, p, a, word in zip(ES, PS, offsets, words, strict=True):
        require(len(word) == 168, 'separation base clock')
        require(follow(5 * 3**e - p, word) == 2, 'positive anchor reaches two')
        require(native_guard(3**e, -p, word) == (5, 168), 'full bank separation guard')
        cc, bb = image(3**e, -p, word)
        require(
            cc * 2**168 == 3 ** (84 + a) and cc * 5 + bb == 2,
            'separation coefficient and carry',
        )
        n = kappa * (5 + 4**84) + beta
        require(
            0 < 3 ** (84 + a) + 2 < (n + 1) / 2,
            'bank below original induction parameter at base',
        )
        require(kappa * 4**84 / 2 > 3 ** (84 + a), 'bank price improves with s and U')
    require(valuation(DELTA * (3 * 5 - 17) + C, 2) == 6, 'separation is defect six')
    no_descent_at_base(13, B * 5 + 'E')
    for s in (84, 85, 134, 284):
        mod = 2 ** (57 * 5 + 2 * s + 1)
        w2 = (D**5 * (5 + 4**s) - cq) * pow(A**5 * 3**91, -1, mod) % mod
        w3 = 47 * pow(2**146, -1, 9) % 9
        w = crt(w2, mod, w3, 9)
        n = (2**146 * w - 47) // 3
        x = follow(n, 'OOE' + V * 13 + B * 5)
        y = (x + 17) // 3
        u, rem = divmod(y - 5, 4**s)
        require(
            rem == 0 and u > 0 and u % 2 == 1 and u % 3 == 1,
            'ordinary CRT separation source',
        )
        require(n == kappa * y + beta and y - 6 > n, 'separation whole source price')
        require(valuation(DELTA * x + C, 2) == 6, 'literal maximal B run')
        endpoint = follow(x, 'E' + 'O' * (2 * s - 1))
        require(endpoint == 9**s * u - 1, 'long odd source endpoint')
        heads = []
        for e, p, a, word in zip(ES, PS, offsets, words, strict=True):
            h = follow(3**e * y - p, word + 'EO' * (s - 84))
            require(
                h == 3 ** (s + a) * u + 2 and 0 < h < (n + 1) // 2,
                'literal separated bank endpoint',
            )
            heads.append(h)
        require(endpoint > max(heads), 'literal separation')
        require(
            4**s * u - 1 == y - 6 and (2 * (y - 6) - 1) % 3 != 0,
            'pure odd inverse chain terminal',
        )


def detours(data):
    excess = []
    for e in range(2, 4097, 2):
        k = 1 + valuation(e, 3)
        de = 2 ** (e - k) * (2**k + 5 * 3**k) - 1
        v = valuation(de, 3)
        require(v < 34 + k and v <= e + k, 'bounded one-block detour valuation')
        require(de < 3 ** (e + k + 1), 'detour size bound')
        excess.append(v - k)
    require(len(excess) == 2048 and max(excess) == 7, 'complete bounded detour range')
    cq, _, _ = constants()
    depth = 273
    w3 = 47 * pow(2**146, -1, 9) % 9
    ystar = (A**5 * 3**91 * w3 + cq) * pow(D**5, -1, 3**depth) % 3**depth
    require(valuation(ystar, 3) == 34, 'reachable source ternary valuation')
    modulus = 3 ** (depth + 1)
    target = -2 * pow(3 * ystar - 17, -1, modulus) % modulus
    require(target % 3 == 1, 'long detour lift starts in the principal unit group')
    z, period, mod = 0, 1, 3
    digits = []
    for _ in range(2, depth + 2):
        mod *= 3
        choices = [d for d in range(3) if pow(4, z + d * period, mod) == target % mod]
        require(len(choices) == 1, 'unique next ternary lift digit')
        digit = choices[0]
        digits.append(digit)
        z += digit * period
        period *= 3
    e = 2 * z if z else 2 * 3**depth
    a = 2 * e + 9
    stored = data['detour']
    require(
        (stored['source_ternary_depth'], stored['log_precision']) == (depth, depth + 1),
        'long detour declared precision',
    )
    require(
        int(stored['Y_residue']) == ystar and stored['log4_digits'] == digits,
        'retained lift witness',
    )
    require((int(stored['e']), int(stored['a'])) == (e, a), 'retained finite exponents')
    require(e >= 2 and e % 2 == 0 and a - 1 >= depth, 'long detour exponent domain')
    require(
        (1 + pow(2, e - 1, modulus) * (3 * ystar - 17)) % modulus == 0,
        'deep guard extends the reachable source class',
    )
    require(3 * 2**9 < 3**9, 'long detour leading coefficient is below one half')
    # All computations are modulo 3**274 or smaller. The mathematical proof
    # supplies the guard modulo 3**(a-1) and the symbolic native word; neither
    # this astronomical modulus nor the word is expanded here.


def ranks_and_controls():
    require(image(12, -17, 'OO') == (27, -37), 'mutual helper source edge on Y=4u')
    require(image(36, -5, 'OO') == (81, -10), 'mutual helper companion edge on Y=4u')
    require(
        native_guard(12, -17, 'OO') == (0, 0) and native_guard(36, -5, 'OO') == (0, 0),
        'mutual helper complete native guards',
    )
    for source_c, source_b, head_c, head_b, p, q, target_c, target_b in (
        (72, -5, 216, -10, 'OOE', 'EOO', 9, 0),
        (2304, 1615, 6912, 4850, 'OOOOEEOE', 'EOEOOEOO', 243, 171),
    ):
        require(
            image(source_c, source_b, p) == (9 * target_c, 9 * target_b - 5),
            'J source full return',
        )
        require(
            image(head_c, head_b, q) == (27 * target_c, 27 * target_b - 10),
            'J companion full return',
        )
        require(
            native_guard(source_c, source_b, p) == (0, 0), 'J source full return guard'
        )
        require(
            native_guard(head_c, head_b, q) == (0, 0), 'J companion full return guard'
        )
    require(
        2484 // 3 ** valuation(2484, 3) == 92
        and 2358 // 3 ** valuation(2358, 3) == 262,
        'three-free rank counterexample',
    )
    require(
        1972 * 2 ** valuation(1972, 2) == 7888
        and 1872 * 2 ** valuation(1872, 2) == 29952,
        'binary-weight rank counterexample',
    )
    for a, b, first, second in ((3, -1, 3, 7), (5, 1, 3, 13), (3, -1, 4, 17)):
        cycles = []
        for n in (first, second):
            seen, path = {}, []
            while n not in seen:
                require(
                    len(path) < 1000,
                    'control must close within its declared finite budget',
                )
                seen[n] = len(path)
                path.append(n)
                n = (a * n + b) // 2 if n % 2 else n // 2
            cycles.append(set(path[seen[n] :]))
        require(cycles[0].isdisjoint(cycles[1]), 'control pairs remain disjoint')
