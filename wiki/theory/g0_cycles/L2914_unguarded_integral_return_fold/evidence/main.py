"""Exact checks of the integral fold and its bounded-decoration consumer.

Reconstructs three ordinary unclosed return paths, two nonordinary rational
cycles, all cyclic tile gap lists through five gaps, small mechanical full
languages, the five effective tail windows and comparison-map cycles.
Integer/Fraction arithmetic only; no inputs or cached outputs. Runtime seconds.
The proof supplies the infinite argument. Source qualifications are unchanged.
"""

from __future__ import annotations

from fractions import Fraction
from itertools import pairwise, product
from math import gcd

from tools import Checker, evidence_parser

WORDS = {'P': (1, 2), 'R': (1, 3, 1), 'V': (1, 3, 1, 1)}
ROWS = {
    'P': (9, 8, 0),
    'A': (9, 8, 5),
    'B': (9, 8, -5),
    'R': (27, 32, 7),
    'D': (27, 32, 24),
    'E': (27, 32, 9),
}
TILES = (('U', 'P'), ('D', 'R'), ('UU', 'AB'), ('DU', 'DB'), ('UDU', 'AEB'))


def row(x: Fraction, name: str) -> Fraction:
    """Evaluate a complete affine row, including its carry."""
    p, q, carry = ROWS[name]
    return (p * x + carry) / q


def literal_path(
    check: Checker, labels: str, height: int, start_w: int | None = None
) -> tuple[list[Fraction], str]:
    """Reconstruct a specified ordinary path or an exact rational fixed cycle."""
    closed = start_w is None
    word = tuple(e for label in labels for e in WORDS[label])
    exponent = carry = 0
    for e in word:
        carry = 3 * carry + 2**exponent
        exponent += e
    conductor = 2**exponent - 3 ** len(word)
    if closed:
        check.check('positive rational conductor', conductor > 0)
        if conductor <= 0:
            raise ValueError('a positive conductor is required')
        x = Fraction(carry, conductor)
    else:
        x = Fraction(8 * start_w - 5)
    initial = x
    b = 2**height
    vertices: list[Fraction] = []
    names = ''
    physical: list[Fraction] = []

    def hole(y: Fraction) -> bool:
        return (
            b <= y < 2 * b
            and 3 * y + 1 >= 4 * b
            and y.denominator % 2 == 1
            and (y.numerator + y.denominator) % 4 == 0
        )

    for label in labels:
        check.check('source is a literal hole', hole(x))
        w = (x + 5) / 8
        vertices.append(w)
        if label == 'V':
            vertices.append(row(w, 'A'))
            names += 'AB'
        else:
            names += label
        for i, e in enumerate(WORDS[label]):
            physical.append(x)
            numerator = 3 * x + 1
            check.check(
                'exact physical valuation',
                numerator.denominator % 2 == 1
                and numerator.numerator & -numerator.numerator == 2**e,
            )
            x = numerator / 2**e
            check.check('full literal height bound', 0 < x < 4 * b)
            if i + 1 < len(WORDS[label]):
                check.check('no earlier hole', not hole(x))
                check.check('one top followed by old suffix', (x >= 2 * b) == (i == 0))
        check.check('target is a literal hole', hole(x))
    if closed:
        check.check('exact rational closure', x == initial)
        check.check('primitive physical word', len(set(physical)) == len(physical))
        check.check(
            'all control vertices nonordinary',
            all(w.denominator != 1 for w in vertices),
        )
    else:
        vertices.append((x + 5) / 8)
        check.check('ordinary path is not a cycle', x != initial)
        check.check(
            'all path vertices ordinary', all(w.denominator == 1 for w in vertices)
        )
    check.check('distinct expanded vertices', len(set(vertices)) == len(vertices))
    for i, name in enumerate(names):
        check.check(
            'every expanded source row',
            row(vertices[i], name) == vertices[(i + 1) % len(vertices)],
        )
    return vertices, names


def fold(
    check: Checker, vertices: list[Fraction], names: str
) -> tuple[list[Fraction], str, Fraction, int]:
    """Fold high vertices and verify every transformed equation."""
    cutoff = (8 * max(vertices) + 5) / 9
    high = [w > cutoff for w in vertices]
    values = [3 * (w + 1) / 4 if flag else w for w, flag in zip(vertices, high)]
    labels = ''
    for i, name in enumerate(names):
        j = (i + 1) % len(vertices)
        if high[i]:
            check.check(
                'high vertex is an isolated R input', name == 'R' and not high[j]
            )
            label = 'B'
        elif high[j]:
            check.check('predecessor of high vertex', name in ('P', 'B'))
            label = {'P': 'D', 'B': 'E'}[name]
        else:
            label = name
        labels += label
        check.check('every transformed full row', row(values[i], label) == values[j])
    check.check('fold has no collision', len(set(values)) == len(values))
    check.check(
        'preserved down count',
        sum(label in 'RDE' for label in labels) == names.count('R'),
    )
    return values, labels, cutoff, sum(high)


def cyclic_tilings(skeleton: str) -> set[str]:
    """Enumerate exact cyclic tiles by independently parsing every possible seam."""
    n = len(skeleton)
    words: set[str] = set()
    for shift in range(n):
        rotated = skeleton[shift:] + skeleton[:shift]

        def parse(
            pos: int, word: str, seam: int = shift, target: str = rotated
        ) -> None:
            if pos == n:
                words.add(word[-seam:] + word[:-seam] if seam else word)
                return
            for binary, labels in TILES:
                if target.startswith(binary, pos):
                    parse(pos + len(binary), word + labels, seam, target)

        parse(0, '')
    return words


def transfer_count(gaps: tuple[int, ...]) -> int:
    """Evaluate the proposed two-state transfer independently of the parser."""
    matrices = {1: ((1, 2), (1, 1)), 2: ((2, 3), (1, 2))}
    current = ((1, 0), (0, 1))
    for gap in gaps:
        matrix = matrices[gap]
        current = tuple(
            tuple(sum(current[i][k] * matrix[k][j] for k in range(2)) for j in range(2))
            for i in range(2)
        )
    return current[0][0] + current[1][1]


def contexts(word: str, length: int) -> set[str]:
    """Read cyclic contexts without identifying their complete carries."""
    return {
        ''.join(word[(i + j) % len(word)] for j in range(length))
        for i in range(len(word))
    }


def check_languages(check: Checker) -> None:
    """Check transfer counts and the sparse-edit comparison on finite full languages."""
    for count in range(1, 6):
        for gaps in product((1, 2), repeat=count):
            skeleton = ''.join('D' + 'U' * r for r in gaps)
            number = len(cyclic_tilings(skeleton))
            check.check(
                'cyclic parser equals matrix trace', number == transfer_count(gaps)
            )
            check.check('abstract decoration lower bound', number >= 2**count)
    for n in range(3, 16):
        for c in range(1, n):
            if 22 * c <= 9 * n or 2 * c >= n or gcd(n, c) != 1:
                continue
            binary = tuple((i + 1) * c // n - i * c // n for i in range(n))
            skeleton = ''.join('D' if bit else 'U' for bit in binary)
            for word in cyclic_tilings(skeleton):
                comparison = list(word)
                folds = word.count('D') + word.count('E')
                for i, label in enumerate(word):
                    if label == 'D':
                        check.check('DB tile', word[(i + 1) % n] == 'B')
                        comparison[i], comparison[(i + 1) % n] = 'R', 'P'
                    elif label == 'E':
                        check.check(
                            'AEB tile',
                            word[(i - 1) % n] == 'A' and word[(i + 1) % n] == 'B',
                        )
                        (
                            comparison[(i - 1) % n],
                            comparison[i],
                            comparison[(i + 1) % n],
                        ) = 'P', 'R', 'P'
                compared = ''.join(comparison)
                changed = {i for i in range(n) if compared[i] != word[i]}
                check.check('at most three edits per fold', len(changed) <= 3 * folds)
                check.check(
                    'same complete binary skeleton',
                    tuple(int(x == 'R') for x in compared) == binary,
                )
                check.check(
                    'remaining AB pairing',
                    all(
                        (x != 'A' or compared[(i + 1) % n] == 'B')
                        and (x != 'B' or compared[(i - 1) % n] == 'A')
                        for i, x in enumerate(compared)
                    ),
                )
                for length in range(1, n - 1):
                    base = (length + 3) * 2 ** (length - 2 * (9 * length // 22) + 1)
                    check.check(
                        'comparison context bound',
                        len(contexts(compared, length)) <= base,
                    )
                    affected = sum(
                        any((i + j) % n in changed for j in range(length))
                        for i in range(n)
                    )
                    check.check(
                        'edited window union bound', affected <= 3 * folds * length
                    )
                    check.check(
                        'full context edit inequality',
                        len(contexts(word, length))
                        <= len(contexts(compared, length)) + affected,
                    )


def main() -> int:
    """Run the finite inputs to the written infinite proof and its controls."""
    evidence_parser(__doc__, quick=False).parse_args()
    check = Checker(quiet=True)
    for b in (16, 32):
        least = next(w for w in range(24) if w % 8 in (0, 3) and 24 * w >= 4 * b + 14)
        check.check(
            'both height residue minima',
            Fraction(least) - Fraction(b, 6) >= Fraction(8, 3),
        )
    for j in range(12):
        w = Fraction(27 + 32 * j)
        u = 3 * (w + 1) / 4
        check.check(
            'fold residue separates both old vertex types',
            u.denominator == 1 and u % 8 == 5 and u % 3 == 0,
        )
        check.check('folded R is B', row(u, 'B') == row(w, 'R'))
        p, old_b = Fraction(24 + 256 * j), Fraction(53 + 256 * j)
        check.check('folded P target is D', row(p, 'D') == 3 * (row(p, 'P') + 1) / 4)
        check.check(
            'folded B target is E', row(old_b, 'E') == 3 * (row(old_b, 'B') + 1) / 4
        )
    for labels, residues, modulus in (('PAB', (0, 3, 5), 8), ('EDR', (21, 24, 27), 32)):
        outputs = [
            row(Fraction(modulus * j + r), label)
            for j in range(6)
            for r, label in zip(residues, labels)
        ]
        check.check(
            'collective residue order', all(x < y for x, y in pairwise(outputs))
        )
    check.check('integer input separation threshold', Fraction(8 * 4 - 39, 27) > -1)
    check.check('integer output separation threshold', Fraction(9 * 4 - 44, 32) > -1)
    for labels, start, height, expected in (
        ('PR', 24, 7, 'DB'),
        ('PPR', 704, 12, 'PDB'),
        ('VR', 5963, 15, 'AEB'),
    ):
        vertices, names = literal_path(check, labels, height, start)
        values, transformed, cutoff, _ = fold(check, vertices, names)
        check.check(
            'actual ordinary transformed path',
            transformed == expected and all(w.denominator == 1 for w in values),
        )
        if labels == 'VR':
            check.check(
                'threshold endpoint retained exactly',
                cutoff == vertices[1] == values[1] == 6709,
            )
    wide = ['R' if (i + 1) * 25 // 61 - i * 25 // 61 else 'P' for i in range(61)]
    wide[2], wide[3] = wide[3], wide[2]
    check.check('long control first two P rows', wide[:2] == ['P', 'P'])
    for labels, height, expected_n, expected_c, expected_f in (
        ('VRPRPPRPRPR', 8, 12, 5, 5),
        ('V' + ''.join(wide[2:]), 12, 61, 25, 11),
    ):
        vertices, names = literal_path(check, labels, height)
        values, transformed, _, folds = fold(check, vertices, names)
        c, n = sum(label in 'RDE' for label in transformed), len(values)
        ranks = {w: i for i, w in enumerate(sorted(values))}
        check.check(
            'control counts', (n, c, folds) == (expected_n, expected_c, expected_f)
        )
        check.check(
            'rational control folds to rotation',
            all(
                ranks[values[(i + 1) % n]] == (ranks[w] + c) % n
                for i, w in enumerate(values)
            ),
        )
        check.check(
            'rational folding does not supply integrality',
            all(w.denominator != 1 for w in values),
        )
    check_languages(check)
    check.check('lower frequency comparison', 3**53 > 2**84)
    check.check('upper frequency comparison', 142**5 < 2**8 * 47**5)
    check.check(
        'large-period frequency sharpening',
        (3 * 27643 + 2) ** 241 < 2**382 * 27643**241,
    )
    check.check('uniform spacing factor', 3**530 > 2**715)
    check.check(
        'separately qualified period floor comparison', 5 * 2**33 < 72_000_000_000
    )
    for s, length in ((34, 137), (35, 142), (36, 145), (37, 150), (38, 153)):
        r = 9 * length // 22
        power = length - 2 * r + 1
        check.check(
            'bounded-fold context count',
            (length + 3) * 2**power + 54_000_000 * length < 2**s,
        )
        check.check(
            'exact base spacing',
            100**143 * 3 ** (10 * (2 * length + r))
            > 20**10 * (241 * 2 ** (s + 1)) ** 143,
        )
        check.check('window fits period', length + 2 < 2**s)
        check.check('context induction factor', length + 25 < 2 * (length + 3))
        check.check('edit induction factor', length + 22 < 32 * length)
        check.check(
            'context exponent increment',
            length + 22 - 2 * (9 * (length + 22) // 22) + 1 == power + 4,
        )
        check.check(
            'spacing exponent increment',
            2 * (length + 22) + 9 * (length + 22) // 22 == 2 * length + r + 53,
        )
    for multiplier, offset, orbit in (
        (3, -1, (5, 7)),
        (3, -1, (17, 25, 37, 55, 41, 61, 91)),
        (5, 1, (13, 33, 83)),
        (5, 1, (17, 43, 27)),
    ):
        for x, y in zip(orbit, orbit[1:] + orbit[:1]):
            numerator = multiplier * x + offset
            check.check(
                'literal comparison-map cycle',
                numerator // (numerator & -numerator) == y,
            )
    print(
        'Integral fold, exact boundary, full tile grammar, bounded-fold tail and controls checked'
    )
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
