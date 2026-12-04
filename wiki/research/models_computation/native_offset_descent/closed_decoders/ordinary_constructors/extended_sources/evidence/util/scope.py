"""Finite exceptional scan and optional complete bounded-graph checks."""

import json
from fractions import Fraction as F
from pathlib import Path

from .checks import require
from .roots import ROOTS, cycles, factors, pts


def run():
    types = pairs = 0
    for n in range(3, 151):
        for e in range(n + 1, 2 * n):
            d = 2**e - 3**n
            if d <= 1:
                continue
            types += 1
            require((2**e - 1) % d != 0, 'finite first exceptional absence')
            for ep in range(n + 1, e):
                if 2**ep <= 3**n:
                    continue
                pairs += 1
                require(
                    pow(2, e + ep, d) != 1,
                    'finite second exceptional congruence absence',
                )
    require((types, pairs) == (4625, 93235), 'exceptional scan exact domain')


def root_extensions():
    rows = json.loads(
        (
            Path(__file__).resolve().parents[1] / 'assets/root_candidates.json'
        ).read_text()
    )
    false = []
    min_phases, complexities = [], []
    for row in rows:
        d, word = row['d'], row['word']
        _, xs, _, _ = pts(word)
        require(
            all(p % 8 in (1, 3) for p in factors(d)), 'root denominator prime classes'
        )
        bound = max(xs) * d
        require(bound.denominator == 1, 'integral numerator ceiling')
        found = cycles(d, int(bound))
        require(bool(found), 'nonempty bounded class')
        first = found[0]
        if first['hi'] != bound:
            false.append(d)
            require(
                F(3 * first['hi'] + d, d) == F(10756, 1201),
                'smaller divisor-class cycle',
            )
        min_phases.append(F(first['lo'], d))
        complexities.append(sum(a >= 2 for a in first['word']))
    require(false == [116497, 128507], 'exact nonminimal candidates')
    require(
        max(min_phases) == F(4379443, 186793) and max(complexities) == 11,
        'finite root-domain thresholds',
    )
    for d, word, maximum_power in ((11, ROOTS[0][1], 5), (59, ROOTS[1][1], 3)):
        _, xs, _, _ = pts(word)
        for power in range(1, maximum_power + 1):
            dd = d**power
            require(
                not cycles(dd, int(max(xs) * dd) - 1),
                'no smaller rational cycle in bounded prime lift',
            )
