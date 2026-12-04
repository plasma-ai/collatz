"""Literal native controls and the full offset-235 insertion certificate."""
from __future__ import annotations

from fractions import Fraction as F
from math import gcd

from .checks import require
from .grammars import B, U
from .words import num


def fixed_phases(word, multiplier=3, offset=1):
    d = 2 ** len(word) - multiplier ** word.count('1')
    x = x0 = F(offset * num(word, multiplier), d)
    out = []
    for bit in word:
        out.append(x)
        x = (multiplier * x + offset) / 2 if bit == '1' else x / 2
    require(x == x0, 'literal fixed-point closure')
    return out


def check():
    control_words = ['10', '11100', '1100']
    require(fixed_phases('10') == [1, 2], 'terminal unit cycle')
    for word, start in [('11100', F(19, 5)), ('1100', F(5, 7))]:
        require(fixed_phases(word)[0] == start, 'rational control fixed point')
        q, a = 2 ** len(word), 3 ** word.count('1')
        d = q - a
        require(
            0 < abs(d * (start - 1)) < 4 * q - 3 * a,
            'rational control: first divisor already too large',
        )
        require(q > a > 0, 'positive increasing insertion divisor')

    fixtures = [
        (3, -1, [5, 7, 10], '1', 3, 2, 11, 4),
        (3, -1, [17, 25, 37, 55, 82, 41, 61, 91, 136, 68, 34], '1', 3, 2, 2465, 2224),
        (5, 1, [13, 33, 83, 208, 104, 52, 26], '11000', 25, 32, 971, 36),
        (5, 1, [17, 43, 108, 54, 27, 68, 34], '11000', 25, 32, 971, 48),
    ]
    for multiplier, offset, source, block, aa, bb, first, available in fixtures:
        word = ''.join(str(x % 2) for x in source)
        control_words.append(word)
        require(
            fixed_phases(word, multiplier, offset) == source, 'complete native control'
        )
        q, a = 2 ** len(word), multiplier ** word.count('1')
        d = q - a
        require(abs(d * (source[0] - 1)) == available, 'available control numerator')
        require(
            abs(bb * q - aa * a) == first > available > 0, 'all-r initial exclusion'
        )
        require(
            gcd(aa, bb * q - aa * a) == 1, 'no cancellation by insertion multiplier'
        )
        # These two ordered-base conditions prove monotonicity for every r:
        # positive case bb>aa and Q>A; negative case aa>bb and A>Q.
        require(
            (bb > aa and q > a) or (aa > bb and a > q), 'all-r monotonicity hypotheses'
        )
        for r in range(1, 9):
            dr = bb**r * q - aa**r * a
            y = 1 + F(aa**r * d * (source[0] - 1), dr)
            require(
                fixed_phases(word + block * r, multiplier, offset)[0] == y,
                'control insertion identity',
            )
            require(
                y.denominator > 1 and abs(dr) > available, 'native divisor exclusion'
            )

    for word in control_words:
        periodic = word * (1 + (len(U) + len(word) - 1) // len(word))
        require(
            B not in periodic and U not in periodic,
            'controls lack required expanding blocks',
        )

    source = fixed_phases('11100', 3, 235)
    target = fixed_phases('1110010', 3, 235)
    require(source == [893, 1457, 2303, 3572, 1786], 'offset235 complete source')
    require(
        target == [445, 785, 1295, 2060, 1030, 515, 890], 'offset235 complete target'
    )
    require((max(source), max(target)) == (3572, 2060), 'offset235 complete maxima')
    require(num('11100') == 19 and num('1110010') == 89, 'literal affine numerators')
    require(
        5 * (source[0] - 235) == 3290 and 3290 % 47 == 0, 'full divisor certificate'
    )
    admissible, successful = [], []
    r = 1
    while (dr := 32 * 4**r - 27 * 3**r) <= 3290:
        admissible.append(r)
        if 3290 % dr == 0:
            successful.append(r)
        r += 1
    require(
        admissible == [1, 2, 3] and successful == [1] and dr == 6005,
        'complete source-dependent r range',
    )
    for odd_scale in (1, 3, 11):
        require(
            fixed_phases('1110010', 3, 235 * odd_scale)
            == [odd_scale * x for x in target],
            'native odd scaling certificate',
        )
    print('original controls and complete offset235 certificate reconstructed')
