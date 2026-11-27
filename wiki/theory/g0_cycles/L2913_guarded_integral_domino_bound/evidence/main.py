"""Exact evidence for the qualified guarded integral-domino period bound.

Checks the residue-preserving expansion, five base windows and their uniform
tail factors, all mechanical domino decorations through n=32, both stated
rational word recipes with every literal/virtual row, and four ordinary map
controls. Integer/Fraction arithmetic only, no external inputs, runtime seconds.
The proof supplies the infinite reduction. Neither L328's source proof nor
the additional published cycle floor's computation is verified here.
"""

from __future__ import annotations

from fractions import Fraction
from itertools import pairwise, product
from math import gcd

from tools import Checker, evidence_parser

WORDS = {'P': (1, 2), 'R': (1, 3, 1), 'V': (1, 3, 1, 1)}
ROWS = {'P': (9, 8, 0), 'R': (27, 32, 7), 'A': (9, 8, 5), 'B': (9, 8, -5)}


def valuation_two(n: int) -> int:
    """Return the exact two-adic valuation of a positive integer."""
    return (n & -n).bit_length() - 1


def check_rational_word(
    checker: Checker,
    labels: tuple[str, ...],
    H: int,
) -> dict[str, int | bool | Fraction]:
    """Reconstruct all physical and virtual rows of one explicit control."""
    word = tuple(e for label in labels for e in WORDS[label])
    exponent = carry = 0
    for e in word:
        carry = 3 * carry + 2**exponent
        exponent += e
    K, E = len(word), exponent
    conductor = 2**E - 3**K
    checker.check('positive rational conductor', conductor > 0)
    if conductor <= 0:
        raise ValueError('rational control must have positive conductor')
    x = Fraction(carry, conductor)
    initial = x
    holes, physical, virtual, expanded_labels, ts = [], [], [], [], []
    b = 1 << H

    def hole(y: Fraction) -> bool:
        return (
            b <= y < 2 * b
            and 3 * y + 1 >= 4 * b
            and y.denominator % 2 == 1
            and (y.numerator + y.denominator) % 4 == 0
        )

    for label in labels:
        h = x
        holes.append(h)
        checker.check('literal rational hole', hole(h))
        w = (h + 5) / 8
        virtual.append(w)
        if label == 'V':
            virtual.append((9 * w + 5) / 8)
            expanded_labels.extend(('A', 'B'))
        else:
            expanded_labels.append(label)
        for i, e in enumerate(WORDS[label]):
            physical.append(x)
            numerator = 3 * x + 1
            checker.check(
                'odd denominator and exact physical valuation',
                numerator.denominator % 2 == 1
                and valuation_two(numerator.numerator) == e,
            )
            x = numerator / 2**e
            checker.check('literal full height guard', 0 < x < 4 * b)
            if i + 1 < len(WORDS[label]):
                checker.check('no earlier hole', not hole(x))
                checker.check('one top then old suffix', (x >= 2 * b) == (i == 0))
        checker.check('literal endpoint is a hole', hole(x))
        r = len(WORDS[label]) - 2
        ts.append((x + 1) / (4 * 3**r))
    checker.check('exact rational cycle closure', x == initial)
    checker.check('primitive physical cycle', len(set(physical)) == K)
    checker.check(
        'nonordinary rational control', any(x.denominator != 1 for x in holes)
    )
    for i, (x, label) in enumerate(zip(virtual, expanded_labels)):
        p, q, c = ROWS[label]
        checker.check(
            'every full virtual row', (p * x + c) / q == virtual[(i + 1) % len(virtual)]
        )
    checker.check('distinct virtual endpoints', len(set(virtual)) == len(virtual))
    c = expanded_labels.count('R')
    ranks = {x: i for i, x in enumerate(sorted(virtual))}
    rotation = all(
        ranks[virtual[(i + 1) % len(virtual)]] == (ranks[x] + c) % len(virtual)
        for i, x in enumerate(virtual)
    )
    minimum, maximum = min(physical), max(physical)
    checker.check('rational t lower relaxation', min(ts) >= 1)
    checker.check(
        'rational ordinary-size relaxation', 64 * maximum**5 < 243 * (minimum + 1) ** 8
    )
    return {
        'K': K,
        'E': E,
        'D': conductor,
        'C': carry,
        'guard': 4 * min(holes) - 3 * max(holes),
        'virtual_guard': 4 * min(virtual) - 3 * max(virtual),
        'rotation': rotation,
        'minimum': minimum,
        'min_t': min(ts),
        'n': len(virtual),
        'c': c,
    }


def main() -> int:
    """Check the exact period certificate, context identities and controls."""
    evidence_parser(__doc__, quick=False).parse_args()
    checker = Checker(quiet=True)
    checker.check('exact lower frequency comparison', 3**53 > 2**84)
    checker.check('exact upper frequency comparison', 142**5 < 2**8 * 47**5)
    checker.check(
        'large-period sharpened upper frequency',
        (3 * 27643 + 2) ** 241 < 2**382 * 27643**241,
    )
    checker.check('five-bin tail spacing factor', 3**530 > 2**715)
    checker.check(
        'separately qualified floor numerical comparison', 5 * 2**33 < 72_000_000_000
    )
    for s, ell, d in (
        (34, 137, 26),
        (35, 142, 27),
        (36, 145, 28),
        (37, 150, 29),
        (38, 153, 30),
    ):
        r = 9 * ell // 22
        checker.check('exact context exponent', d == ell - 2 * r + 1)
        checker.check('base context comparison', (ell + 3) * 2**d < 2**s)
        checker.check(
            'base spacing comparison',
            100**143 * 3 ** (10 * (2 * ell + r)) > 20**10 * (241 * 2 ** (s + 1)) ** 143,
        )
        checker.check('base extended-window length', ell + 2 < 2**s)
        checker.check('uniform count induction factor', ell + 25 < 2 * (ell + 3))
        checker.check(
            'uniform context exponent increment',
            ell + 22 - 2 * (9 * (ell + 22) // 22) + 1 == d + 4,
        )
        checker.check(
            'uniform spacing weight increment',
            2 * (ell + 22) + 9 * (ell + 22) // 22 == 2 * ell + r + 53,
        )

    for w in range(11, 5000, 64):
        u = (9 * w + 5) // 8
        checker.check(
            'jointly integral expansion', (9 * w + 5) % 8 == (9 * u - 5) % 8 == 0
        )
        checker.check(
            'exact expansion endpoint', (9 * u - 5) // 8 == (81 * w + 5) // 64
        )
        checker.check(
            'new endpoint residue and location',
            u % 8 == 5 and w < u < (81 * w + 5) // 64,
        )
    values = [
        (9 * w + ROWS[label][2]) // 8
        for w in range(1, 300)
        for label in ('P', 'A', 'B')
        if (9 * w + ROWS[label][2]) % 8 == 0
    ]
    checker.check(
        'collective integer up-branch order', all(x < y for x, y in pairwise(values))
    )

    for n in range(3, 33):
        for c in range(1, n):
            if 22 * c <= 9 * n or 2 * c >= n or gcd(n, c) != 1:
                continue
            binary = tuple((i + 1) * c // n - i * c // n for i in range(n))
            slots = [i for i in range(n) if binary[i] == binary[(i + 1) % n] == 0]
            checker.check('total domino slot count', len(slots) == n - 2 * c)
            checker.check(
                'no adjacent R',
                all(binary[i] + binary[(i + 1) % n] < 2 for i in range(n)),
            )
            checker.check(
                'no triple up',
                all(any(binary[(i + j) % n] for j in range(3)) for i in range(n)),
            )
            for ell in range(1, n - 1):
                for start in range(n):
                    r = sum(binary[(start + j) % n] for j in range(ell))
                    touching = sum(
                        binary[(start + j) % n] == binary[(start + j + 1) % n] == 0
                        for j in range(-1, ell)
                    )
                    checker.check(
                        'boundary-aware slot bound', touching <= ell - 2 * r + 1
                    )
            for choices in product((0, 1), repeat=len(slots)):
                decorated = ['R' if bit else 'P' for bit in binary]
                for slot, choice in zip(slots, choices):
                    if choice:
                        decorated[slot], decorated[(slot + 1) % n] = 'A', 'B'
                for ell in range(1, min(n - 1, 12)):
                    contexts = {
                        tuple(decorated[(i + j) % n] for j in range(ell))
                        for i in range(n)
                    }
                    checker.check(
                        'finite full decorated context bound',
                        len(contexts)
                        <= (ell + 3) * 2 ** (ell - 2 * (9 * ell // 22) + 1),
                    )

    gcd_control = check_rational_word(checker, tuple('PRR'), 3)
    checker.check(
        'varying-offset gcd relaxation fails',
        (gcd_control['D'], gcd_control['C']) == (1631, 18277)
        and gcd(gcd_control['D'], gcd_control['C']) == 7
        and gcd(2 ** (2 - 1) - 1, 2 ** (3 - 1) - 1) == 1,
    )
    narrow = check_rational_word(checker, tuple('VRPRPPRPRPR'), 8)
    checker.check(
        'exact guarded rational recipe',
        (narrow['K'], narrow['E'], narrow['D'], narrow['C'])
        == (29, 46, 1738366812781, 607149092993879),
    )
    checker.check(
        'guarded rational rotation',
        narrow['guard'] >= 19
        and narrow['virtual_guard'] >= 3
        and narrow['rotation']
        and (narrow['n'], narrow['c']) == (12, 5),
    )
    binary = [(i + 1) * 25 // 61 - i * 25 // 61 for i in range(61)]
    binary[2], binary[3] = binary[3], binary[2]
    checker.check(
        'initial pair available for exact long-word replacement', binary[:2] == [0, 0]
    )
    labels = ('V', *('R' if bit else 'P' for bit in binary[2:]))
    wide = check_rational_word(checker, labels, 12)
    checker.check(
        'exact outside-guard rational recipe',
        (wide['K'], wide['E'], wide['D'])
        == (
            147,
            233,
            100215470057906355436149411528249268366177189165848154207107510496805,
        ),
    )
    checker.check(
        'outside-guard and nonrotating control',
        wide['guard'] < 0
        and not wide['rotation']
        and wide['minimum'] > 3200
        and wide['min_t'] > 200
        and (wide['n'], wide['c']) == (61, 25),
    )

    for q, c, orbit in (
        (3, -1, (5, 7)),
        (3, -1, (17, 25, 37, 55, 41, 61, 91)),
        (5, 1, (13, 33, 83)),
        (5, 1, (17, 43, 27)),
    ):
        for x, y in zip(orbit, orbit[1:] + orbit[:1]):
            numerator = q * x + c
            checker.check(
                'ordinary affine control cycle',
                numerator // (numerator & -numerator) == y,
            )
    print(
        'Five exact base windows, uniform tail, integral expansion and both rational controls passed'
    )
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
