"""Exact multiplication support, normalization and additive escape witnesses."""

from fractions import Fraction as Q
from math import gcd, lcm

from .bridge import arithmetic as a
from .bridge import require


def word_of(start, offset, multiplier=3):
    return ''.join(str(n % 2) for n in a.cycle(start, offset, multiplier))


def multiplication_columns(coefficients, data):
    heights, torsions = a.basis(data)
    return [a.act(coefficients, h, r, data) for h, r in zip(heights, torsions)]


def rank(columns):
    require(columns and all(len(c) == len(columns[0]) for c in columns))
    rows = [list(row) for row in zip(*columns)]
    pivot_row = 0
    for column in range(len(columns)):
        pivot = next((j for j in range(pivot_row, len(rows))
                      if rows[j][column] != 0), None)
        if pivot is None:
            continue
        rows[pivot_row], rows[pivot] = rows[pivot], rows[pivot_row]
        for j in range(len(rows)):
            if j != pivot_row and rows[j][column]:
                factor = Q(rows[j][column], rows[pivot_row][column])
                rows[j] = [x - factor * y for x, y in zip(rows[j], rows[pivot_row])]
        pivot_row += 1
    return pivot_row


def repeated_support():
    details = []
    for multiplier, offset, start in [(3, 235, 893), (3, 13, 131),
                                      (3, 10289, 19615), (5, 1, 13)]:
        word = word_of(start, offset, multiplier)
        for copies in (1, 2, 3):
            _, height, data = a.encode(word * copies)
            c = a.vector(height, data)
            columns = multiplication_columns(c, data)
            require(all(a.act(col, 0, data[2] // copies, data) == col
                        for col in columns), 'repeated image support')
            actual_rank = rank(columns)
            require(actual_rank == word.count('1'), 'fixture rank')
            details.append([multiplier, offset, start, copies, actual_rank, len(c)])
    return details


def primitive_singular():
    p, k = 48, 30
    pattern = [0, 0, 0, 1, 1, 0]
    exponents = [pattern[((j + 1) // 5) % 6] for j in range(k)]
    heights = [(-8 * j) % 5 for j in range(k)]
    positions = [(heights[j] + 5 * exponents[j] + 8 * j) // 5 for j in range(k)]
    require(positions[0] == 0 and positions[-1] < p)
    require(all(x < y for x, y in zip(positions, positions[1:])))
    word = ''.join('1' if t in positions else '0' for t in range(p))
    require(word == '101011011010110110101100110101101101011110101101')
    require(all(word[:d] * (p // d) != word for d in range(1, p) if p % d == 0),
            'word is not primitive')
    word, height, data = a.encode(word)
    c = a.vector(height, data)
    require(rank(multiplication_columns(c, data)) == 25, 'singular rank witness')
    aa, numerator, denominator = a.affine(word)
    divisor = denominator - aa
    offset = divisor // gcd(divisor, numerator)
    require(offset == 151470630493)
    source = a.source(word, offset)
    require(min(source['phases']) == 2452715169199)
    require(max(source['phases']) == 13357205465834)
    require(min(source['phases']) > 16 * offset)
    return dict(word=word, rank=25, dimension=30, offset=offset,
                minimum=int(min(source['phases'])), maximum=int(max(source['phases'])))


def normalized_signed():
    source = a.source(word_of(13, 1, 5), 1, 5)
    target = a.source(word_of(17, 1, 5), 1, 5)
    require(source['c'] == [1, 4, 2] and source['U'] == [83, 52, 66])
    require(target['c'] == [1, 1, 2] and target['U'] == [43, 27, 34])
    columns = multiplication_columns(source['c'], source['data'])
    half = [x / 2 for x in target['c']]
    coefficients, _ = a.solve(columns, half)
    denominator = lcm(*(x.denominator for x in coefficients))
    f = [int(denominator * x) for x in coefficients]
    heights, torsions = a.basis(source['data'])
    fu = [sum(f[i] * a.act(source['U'], heights[i], torsions[i], source['data'])[j]
              for i in range(len(f))) for j in range(len(f))]
    require(f == [1, 1, 0] and denominator == 10)
    require(fu == [215, 135, 170])
    require([x / denominator for x in fu] == [x / 2 for x in target['U']])
    require(any(x % denominator for x in fu), 'fractional normalization counterexample')
    require(max(target['phases']) == 108 < max(source['phases']) == 208)
    return dict(F=f, q=denominator, FU=list(map(int, fu)))


def additive_escape():
    source = a.source(word_of(319, 13) * 3, 13)
    target = a.source(word_of(131, 13), 13)
    data = source['data']
    require(data == target['data'])
    require(a.act(source['c'], 0, 1, data) == source['c'])
    require(a.act(target['c'], 0, 1, data) != target['c'])
    carries = [(32 * u - 2 * v) / 13 for u, v in zip(source['U'], target['U'])]
    require(all(x.denominator == 1 for x in carries))
    expected = [1086, 822, 624, 944, 712, 1080, 816, 616, 936, 708,
                1076, 814, 618, 942, 714]
    require(carries == expected)
    _, _, _, p0, _, _, v = data
    residual = [x - 3 * y for x, y in zip(a.act(carries, p0, -v, data), carries)]
    require(residual == [32 * c - 2 * d for c, d in zip(source['c'], target['c'])])
    require(max(source['phases']) == 842 and max(target['phases']) == 2786)
    return dict(scale=32, carries=expected, source_maximum=842, target_maximum=2786,
                descent=False)
