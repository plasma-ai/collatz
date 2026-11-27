"""Finite paired-order certificates and explicit counterexamples.

The full census is k=2..36, k<a<2k, 2**a>3**k. Closed inverse
components cover endpoint gaps 2..200 at all lengths; the parametric
tree covers all endpoint gaps only through inverse depth sixteen.
Neither finite scope proves the uniform paired-order conjecture.
"""

from fractions import Fraction as F

from .arithmetic import source_word
from .order_debt import choices
from .order_grammar import GO, reverse_component
from .order_parameters import search
from .order_spacing import level
from .order_witnesses import FAMILIES, controls, follow, replay_family, require, rho


def accepts(word):
    states = set(range(4))
    for exponent in word:
        states = {GO[p, exponent] for p in states if (p, exponent) in GO}
    return bool(states)


def witnesses():
    """Replay every literal family; do not replay the discovery searches."""
    require(controls() == 7, 'seven native controls')
    rows = [replay_family(spec) for spec in FAMILIES]
    first = rows[0][0]
    require(
        first['inputs'] == [13659610284033, 13659610284059], 'ordinary input fixture'
    )
    require(
        first['outputs'] == ['11841926815151', '11841926815129'],
        'ordinary output fixture',
    )
    for family in rows:
        for row in family:
            require(
                not (accepts(row['alpha']) and accepts(row['beta'])),
                'binary witness leaves paired fragments',
            )
            if 'primitive_period' in row:
                require(
                    row['primitive_period'] == 2 * row['k'],
                    'primitive rational full word',
                )
    for index, start in (
        (1, F(32631339841412036716153756803421, 123089326797391906610753508949)),
        (
            2,
            F(
                1798262318070657390877309335169530985160023597547037028591,
                2334616309231614197768369354039452620227287343359226095,
            ),
        ),
    ):
        row = rows[index][0]
        require(F(row['cycle_start']) == start, 'exact rational start fixture')
        require(
            start.denominator == row['delta'], 'full uncancelled delta in named fixture'
        )
    # Denominator containment is not equality of real period slopes.
    require(follow(F(23, 5), [1, 2, 2]) == F(23, 5), 'denominator-five source cycle')
    require(follow(F(1, 5), [3]) == F(1, 5), 'denominator-five different-slope cycle')
    # Additional controls separate the unit forcing and binary hypotheses.
    alpha, beta = [5, 1, 1, 1, 1, 2], [1, 1, 3, 2, 1, 3]
    require(
        follow(F(3061), alpha) == 1093 and follow(F(3063), beta) == 1091,
        'unrestricted-exponent ordinary reversal',
    )
    require(
        follow(F(45), [2, 2, 1], 3, 13) == 53 and follow(F(47), [1, 2, 2], 3, 13) == 49,
        'binary changed-forcing reversal',
    )


def source_splits():
    """Use both half-words of each one complete rational source."""
    for labels, expected in (
        ('01021212222212211', 6),
        ('11122011221122122', 26),
        ('011211', 6),
    ):
        word = source_word(tuple(map(int, labels)))
        k, a = len(word) // 2, sum(word) // 2
        u, v = 2**a, 3**k
        count = 0
        for i in range(len(word)):
            rotated = word[i:] + word[:i]
            alpha, beta = rotated[:k], rotated[k:]
            if sum(alpha) != a:
                continue
            count += 1
            require(
                accepts(alpha) and accepts(beta), 'all balanced internal cuts accepted'
            )
            r1, r2 = rho(alpha), rho(beta)
            p, m = F(r1 + r2, u - v), F(r1 - r2, u + v)
            x0, x1 = (p - m) / 2, (p + m) / 2
            require(
                follow(x0, alpha) == x1 and follow(x1, beta) == x0,
                'actual source antipodes',
            )
            require(m.denominator > 1, 'sigma not admitted at calibration cut')
            if labels == '011211':
                require(
                    p == 12, 'all midpoint-only counterfixture cuts have midpoint six'
                )
        require(count == expected, 'complete balanced-cut census')
        if labels != '011211':
            require((2 * k, 2 * a) == (58, 92), 'S2/V7 source counts')


def parameter_control():
    """Recover the actual unrestricted reversal through exact inverse refinement."""
    spec = FAMILIES[0]
    alpha = list(map(int, spec['pa'] + spec['loop'] + spec['sa']))
    beta = list(map(int, spec['pb'] + spec['loop'] + spec['sb']))
    d, carry, n0, modulus, coefficient = 0, -2, 1, 1, 2
    for aa, bb in zip(reversed(alpha), reversed(beta)):
        dd = d - aa + bb
        require(dd >= 0, 'known positive-debt inverse path')
        numerator = 2**bb * carry - 1 + 2**dd
        digit = numerator * pow(2**bb * coefficient, -1, 3) % 3
        previous = (numerator - 2**bb * coefficient * digit) // 3
        require(
            (d, carry - coefficient * digit, aa, bb) in choices(dd, previous),
            'known inverse path native branch',
        )
        n0, modulus = n0 + modulus * digit, 3 * modulus
        coefficient *= 2**bb
        d, carry = dd, previous
    require(
        (d, carry, n0) == (0, 26, 11), 'inverse refinement retains ordinary reversals'
    )


def inverse_certificates():
    components = []
    for n in range(1, 101):
        for left in (1, 2):
            for right in (0, 3):
                row = reverse_component(n, left, right)
                require(
                    row['complete'] and not row['positive_boundary'],
                    'inverse component exhausted without positive boundary',
                )
                components.append(row)
    require(
        len(components) == 400 and max(r['states'] for r in components) == 50,
        'declared all-length small-gap domain',
    )
    row = search(depth=16, cap=5000000)
    require(
        row['complete'] and row['witness'] is None,
        'complete depth-sixteen parameter tree',
    )
    require(
        (row['nodes'], row['boundaries'], row['max_debt'], row['positive_interiors'])
        == (117514, 4932, 8, 0),
        'declared parametric domain and sign checks',
    )
    parameter_control()


def spacing():
    cells = words = 0
    worst = None
    worst_cell = None
    for k in range(2, 37):
        row = level(k)
        require(not row['failures'], f'exact all-height order at length {k}')
        for cell in row['cells']:
            cells += 1
            words += cell['words']
            require(
                cell['minimum_input_gap'] > 0 and cell['crude_separation'],
                'distinct native cylinders and sufficient strict separation',
            )
            if cell['rho_range']:
                ratio = F(3**k * cell['minimum_input_gap'], cell['rho_range'])
                if worst is None or ratio < worst:
                    worst, worst_cell = ratio, (k, cell['a'])
    require((cells, words) == (258, 6517183), 'complete paired fragment census')
    require((worst, worst_cell) == (F(405, 37), (4, 7)), 'spacing witness cell')


def run():
    witnesses()
    source_splits()
    inverse_certificates()
    spacing()
