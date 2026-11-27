"""Two original-source ternary refinements, checked without search caches.

The inputs are the exact words and guards below. Full-cylinder identities
prove the conditional formulas; eight finite ordinary fixtures check replay.
No finite fixture is claimed to have an entire depth-two/three future.
"""

from fractions import Fraction as F

from .exact import T, residue


def require(condition, message):
    if not condition:
        raise RuntimeError(message)


def literal(x, length):
    word = []
    for _ in range(length):
        word.append(str(x % 2))
        x = T(x)
    return x, ''.join(word)


def affine(word, multiplier=3, sign=1):
    p, b = F(1), F(0)
    for bit in map(int, word):
        p = F(multiplier ** bit, 2) * p
        b = F(multiplier ** bit, 2) * b + F(sign * bit, 2)
    return p, b


def phase_b(multiplier=3, sign=1):
    word = '11011'
    p, b = F(0), F(0)
    for length, weight in ((0, 1), (1, 1), (2, 1), (4, -1), (5, -1)):
        pp, bb = affine(word[:length], multiplier, sign)
        p += weight * pp
        b += weight * bb
    return p, b


def run():
    rows = (
        (35651584, -69920577, 43046721, 37502676, '111110',
         '11111111111101110001100010100110', 77650740639, 64310865919,
         156628520302, F(-16990700211, 2147483648)),
        (139264, -270459, 177147, 32076, '111110110',
         '111111101101110001011110010', 1339440543, 1053000319,
         3039493405, F(-591493833, 67108864)),
    )
    fixtures = 0
    for num, const, den, guard, incoming, output, first_n, first_m, first_y, signed in rows:
        alpha, beta = F(num, den), F(const, den)
        require(guard % 729 == 0, 'new guard lies inside n=0 mod729')
        require((num * guard + const) % den == 0, 'original odd guard')
        require(0 < alpha < 1 and beta < 0 and alpha * 31 + beta > 0,
                'strict positive descent for every source n>=31')
        full = incoming + '11011'
        mod2 = 2 ** len(full)
        r = residue(tuple(map(int, full)))
        n0 = r + mod2 * ((guard - r) * pow(mod2, -1, den) % den)
        require(n0 == first_n, 'least joint parity and ternary residue')
        for multiplier, sign in ((3, 1), (3, -1), (5, 1)):
            pi, bi = affine(incoming, multiplier, sign)
            po, bo = affine(output, multiplier, sign)
            pb, bb = phase_b(multiplier, sign)
            lead = po * alpha - pb * pi
            offset = po * beta + bo - pb * bi - bb
            require((lead == 0 and offset == 0) == (multiplier == 3 and sign == 1),
                    'symbolic identity distinguishes the two controls')
            if multiplier == 3 and sign == -1:
                require(lead == 0 and offset == signed, 'exact signed residual')
            if multiplier == 5:
                require(pb == F(-563, 32), 'quinary B leading coefficient')
        for j in (0, 1, 2, 64):
            n = n0 + j * mod2 * den
            require(literal(n, len(full))[1] == full, 'ordinary input cylinder')
            x = literal(n, len(incoming))[0]
            m = alpha * n + beta
            require(m.denominator == 1 and 0 < m < n, 'same original integer source')
            endpoint, seen = literal(int(m), len(output))
            orbit = [x]
            for _ in range(5):
                orbit.append(T(orbit[-1]))
            actual_b = orbit[0] + orbit[1] + orbit[2] - orbit[4] - orbit[5]
            require(seen == output and endpoint == actual_b == F(17 * x - 75, 32),
                    'literal output joins the actual B endpoint')
            if j == 0:
                require((int(m), endpoint) == (first_m, first_y), 'retained minimal fixture')
            fixtures += 1
    return fixtures
