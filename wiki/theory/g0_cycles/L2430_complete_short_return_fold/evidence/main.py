"""Exact checks for the complete short-return fold and its open consumer.

The written proof supplies the universal statements. The finite consumer
recomputes an unresolved remainder, not an exclusion of the short class.
"""

from __future__ import annotations

from fractions import Fraction as F
from itertools import pairwise, product

from util.checks import CHECK, require
from util.consumer import finite_bridge, label_count
from util.controls import DELTA, DOWNC
from util.fold import check, universe
from util.gaps import gap_controls
from util.rows import U_row, first_return, names

from tools import evidence_parser


def rows_and_witnesses() -> None:
    """Check every short row and six literal ordinary fold incidences."""
    expected = {
        'P': (9, 0, 8, 0),
        'Q': (27, 11, 32, 15),
        'Dp': (27, 12, 32, 28),
        'R': (27, 14, 32, 22),
        'V': (81, 10, 64, 22),
    }
    for word, name in names.items():
        a, c, d, residue = expected[name]
        require(U_row(word) == (a, c, d), 'exact short affine row')
        require(
            [u for u in range(d) if (a * u + c) % d == 0] == [residue],
            'complete necessary residue class',
        )
    for h, height, name in [
        (187, 7, 'P'),
        (439, 8, 'Q'),
        (107, 6, 'Dp'),
        (467, 8, 'R'),
        (47699, 15, 'V'),
    ]:
        result = first_return(h, height)
        require(
            result is not None and names[result[0]] == name, 'literal short witness'
        )
    require((3 * (111 + 2)) % 4 != 0, 'copied Q fold is fractional')
    require((3 * (28 + 2)) % 4 != 0, 'copied physical D fold is fractional')

    for height, h, pred, kind, target in [
        (7, 187, 'P', 'R', (48, 54, 42, 46)),
        (9, 731, 'P', 'Q', (184, 207, 155, 175)),
        (9, 891, 'P', 'Dp', (224, 252, 189, 213)),
        (14, 23123, 'B', 'R', (6506, 7318, 5490, 6175)),
        (16, 90963, 'B', 'Q', (25586, 28783, 21587, 24286)),
        (14, 24659, 'B', 'Dp', (6938, 7804, 5853, 6585)),
    ]:
        first = first_return(h, height)
        require(first is not None, 'ordinary predecessor return exists')
        word, path = first
        require(names[word] == ('V' if pred == 'B' else 'P'), 'predecessor type')
        u = (h + 5) // 4
        vertices = [u]
        if pred == 'B':
            require((9 * u + 10) % 8 == 0, 'inserted integer predecessor')
            u = (9 * u + 10) // 8
            vertices.append(u)
        source = (path[-1] + 5) // 4
        second = first_return(path[-1], height)
        require(second is not None and names[second[0]] == kind, 'next down type')
        following = (second[1][-1] + 5) // 4
        vertices.extend([source, following])
        require(9 * source > 8 * max(vertices) + 10, 'source lies above the fold cut')
        delta = DELTA[kind]
        require((3 * source + delta) % 4 == 0, 'replacement is integral')
        folded = (3 * source + delta) // 4
        require((u, source, folded, following) == target, 'retained exact witness')
        carry = 8 * delta - (30 if pred == 'B' else 0)
        beta = (DOWNC[kind] - 9 * delta) // 4
        require(27 * u + carry == 32 * folded, 'incoming row preserved')
        require(9 * folded + beta == 8 * following, 'outgoing row preserved')
        require(folded not in vertices, 'no witness collision')

    for height, size in zip(range(8, 15), [7, 12, 24, 50, 97, 197, 392]):
        vertices = universe(height)
        require(len(vertices) == size, 'complete candidate universe size')
        for maximum in vertices:
            failure = check(vertices, maximum, DELTA)
            require(failure is None, f'full candidate fold at H={height}, z={maximum}')
    print('short rows, six incident types, and all finite candidate maxima passed')


def grammar() -> None:
    """Compare full labelled paths with the aggregate matrix count."""
    edges = {
        0: [
            ('P', 0),
            ('A', 1),
            ('Q', 0),
            ('d', 0),
            ('R', 0),
            ('DQ', 2),
            ('Dd', 3),
            ('DR', 4),
        ],
        1: [('B', 0), ('EQ', 2), ('Ed', 3), ('ER', 4)],
        2: [('FQ', 0)],
        3: [('Fd', 0)],
        4: [('B', 0)],
    }

    def down(label: str) -> bool:
        return label in ('Q', 'd', 'R') or label.startswith(('D', 'E'))

    for length in range(1, 9):
        for word in product((0, 1), repeat=length):
            if any(a == b == 1 for a, b in pairwise(word)):
                continue
            if any(word[i : i + 3] == (0, 0, 0) for i in range(length - 2)):
                continue
            paths = {(state, ()) for state in edges}
            for direction in word:
                paths = {
                    (target, (*labels, label))
                    for state, labels in paths
                    for label, target in edges[state]
                    if down(label) == bool(direction)
                }
            count = len({labels for _, labels in paths})
            require(
                count == label_count(word), 'complete tile path and matrix counts agree'
            )
            d = sum(word)
            require(
                count <= F(45, 8) * F(8, 5) ** (length - d) * F(75, 16) ** d,
                'full labelled weight bound',
            )
    require(label_count((0, 1, 0)) == 39, 'UDU full count')
    require(label_count((0, 0, 1)) == 42, 'UUD full count')
    require(F(16875, 1024) < 17, 'uniform grammar prefactor')
    require(2**84 < 3**53, 'lower slope comparison')
    require(F(13, 512) > F(1, 192), 'upper slope contradiction')
    require(F(8, 5) ** 39 * F(75, 16) ** 27 > 3**53, 'consumer exponent at lower slope')
    require(F(15, 2) ** 3 > 3**5, 'consumer exponent at upper slope')
    require({5, 4, 9} == {5, 5 - 1, 2 * 5 - 1}, 'three induced gap shifts')
    print('complete labelled grammar and quantitative consumer comparisons passed')


def comparison_controls() -> None:
    """Keep sign, multiplier, nesting and normalized aliases explicit."""
    for multiplier, shift, start, expected in [
        (3, -1, 5, [5, 7]),
        (3, -1, 17, [17, 25, 37, 55, 41, 61, 91]),
        (5, 1, 13, [13, 33, 83]),
        (5, 1, 17, [17, 43, 27]),
    ]:
        x, states = start, []
        while not states or x != start:
            require(x not in states, 'no earlier control repetition')
            states.append(x)
            y = multiplier * x + shift
            x = y // (y & -y)
        require(states == expected, 'comparison cycle preserved')
    require((9 * 786403 + 5) // 4 == 1769408, 'first nested endpoint')
    require((9 * 786427 + 5) // 4 == 1769462, 'second nested endpoint')
    require(1769408 < 1769462 < 1769464 < 1769472, 'nested returns retained')
    for x, y in pairwise([9, 7, 11, 17, 13, 5, 1]):
        z = 3 * x + 1
        require(z // (z & -z) == y, 'ordinary alias path')
    require(3 * (11 + 1) // 2 == 2 * (3 * (5 + 1) // 2), 'dyadic alias persists')


def main() -> int:
    """Run all declared evidence, including the unresolved finite consumer."""
    evidence_parser(__doc__, quick=False).parse_args()
    rows_and_witnesses()
    grammar()
    gap_controls()
    comparison_controls()
    finite_bridge()
    return CHECK.finish()


if __name__ == '__main__':
    raise SystemExit(main())
