"""Exact composite-factor counterexample and one-run residue obstruction."""

from fractions import Fraction as F
from .core import (
    A,
    B,
    GP,
    GM,
    H,
    affine,
    class_witness,
    comps,
    fixed,
    orbit,
    rational_cycle,
)
from .checks import require


def modf(x, m=1241):
    return x.numerator * pow(x.denominator, -1, m) % m


def run():
    w = class_witness()
    require(
        (w['D'], w['Ns'], w['Nt'], w['g']) == (26207, 15257, 58975, 73),
        'class witness data',
    )
    require(
        w['source_max'] == '3980/359' and w['target_max'] == '203132/26207',
        'class witness heights',
    )
    require(
        w['gamma_gcd_D'] == 73 and w['gamma'] % 359 != 0, 'resonance is in g, not D/g'
    )

    def canonical(word):
        return min(word[j:] + word[:j] for j in range(len(word)))

    necklaces = {canonical(word) for word in comps(15, 8)}
    require(len(necklaces) == 429, 'complete type-eight-fifteen necklaces')
    eligible = []
    for word in necklaces:
        numerator = affine(word)[1] * 2**15
        require(numerator.denominator == 1, 'integral closed-word numerator')
        if numerator.numerator % 73 == 0:
            eligible.append((rational_cycle(word)[1], word))
    minimum = min(height for height, _ in eligible)
    minimizers = {word for height, word in eligible if height == minimum}
    require(
        minimum == F(3980, 359) and minimizers == {canonical(w['s'])},
        'the counterexample is the unique C73 height-minimizing necklace',
    )
    require(
        [modf(-h[1] / h[0]) for h in (GP, GM, H)] == [213, 189, 1141], 'state gates'
    )
    for word, order in ((A, 6), (B, 48)):
        require(
            tuple((modf(x) for x in affine(word * order))) == (1, 0),
            'affine residue order',
        )
        require(
            all(
                (
                    tuple((modf(x) for x in affine(word * j))) != (1, 0)
                    for j in range(1, order)
                )
            ),
            'order is exact',
        )
    for start, end in ((213, 189), (189, 213)):
        for q in range(48):
            for r in range(6):
                a, b = affine(B * q + A * r)
                require(
                    (modf(a) * start + modf(b)) % 1241 != end,
                    'one B-run cannot connect the gates',
                )
    prefix, cycle, z = orbit(GM[0] * -5 + GM[1])
    require(
        (len(prefix), len(cycle), sum(cycle)) == (13, 28, 66) and z > 0,
        'minus state pure-A anchor obstruction',
    )
    for g in (GP, GM):
        c = fixed(B)
        for scale in (-12, -24):
            slope = g[0] * F(2) ** scale
            require(
                slope * -5 + g[0] * c + g[1] - slope * c > 0,
                'scaled anchor stays positive',
            )
    print('composite-factor witness and all-period residue obstruction verified')
