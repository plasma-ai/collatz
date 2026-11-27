"""Recompute the full six-row grammar bounds and exact finite CF certificate.

Integer/Fraction arithmetic only. Tests all mechanical skeletons through n=15,
three ordinary paths, two rational controls, four comparison-map cycles, and
all relevant upper convergents through denominator (5/2)*25000**50.
No cached output or external source theorem is used. Runtime seconds.
"""

from __future__ import annotations

import importlib.util
import json
from fractions import Fraction as F
from itertools import pairwise
from math import gcd
from pathlib import Path

from tools import Checker, evidence_parser

Matrix = tuple[tuple[int, ...], ...]

MATRICES = {1: ((1, 2), (1, 1)), 2: ((2, 3), (1, 2))}
TILES = (('U', 'P'), ('D', 'R'), ('UU', 'AB'), ('DU', 'DB'), ('UDU', 'AEB'))


def matmul(a: Matrix, b: Matrix) -> Matrix:
    """Multiply two ordered positive transfer matrices exactly."""
    return tuple(
        tuple(sum(a[i][k] * b[k][j] for k in range(2)) for j in range(2))
        for i in range(2)
    )


def tile_words(skeleton: str) -> set[str]:
    """Independently parse all cyclic tilings of a binary skeleton."""
    result = set()
    n = len(skeleton)
    for seam in range(n):
        rotated = skeleton[seam:] + skeleton[:seam]

        def visit(i: int, word: str, seam: int = seam, rotated: str = rotated) -> None:
            if i == n:
                result.add(word[-seam:] + word[:-seam] if seam else word)
                return
            for binary, full in TILES:
                if rotated.startswith(binary, i):
                    visit(i + len(binary), word + full)

        visit(0, '')
    return result


def cyclic(word: str, start: int, length: int) -> str:
    """Read a finite context in a periodic word."""
    return ''.join(word[(start + j) % len(word)] for j in range(length))


def check_grammar(check: Checker) -> None:
    """Test exact transfer weights, window covers and literal controls."""
    v = (3, 2)
    for gap, factor in ((1, F(5, 2)), (2, F(4))):
        mv = tuple(sum(MATRICES[gap][i][j] * v[j] for j in range(2)) for i in range(2))
        check.check(
            'positive vector bound', all(mv[i] <= factor * v[i] for i in range(2))
        )
    check.check('boundary constant', 25000**5 < 10**22)
    check.check('spacing beats 11/2', 3**106 > 128 * 25000**11)
    check.check('tail base', 26 * 1085 * 25000 == 705250000 < 2**30)
    check.check('tail growth', 2**18 > 3**11)
    check.check('large n contains t48', 26 * (22 * 48 + 7) < 25000**2)
    for t in range(48, 81):
        check.check(
            'explicit lower tail', 729 * 128**t > 4 * (26 * (22 * t + 29) * 25000) ** 11
        )

    skeletons = decorations = groups_seen = 0
    for n in range(3, 16):
        for c in range(1, n):
            if gcd(n, c) != 1 or not (9 * n < 22 * c < 11 * n):
                continue
            skeleton = ''.join(
                'D' if (i + 1) * c // n - i * c // n else 'U' for i in range(n)
            )
            words = tile_words(skeleton)
            skeletons += 1
            decorations += len(words)
            check.check('tile parser nonempty', bool(words))
            for length in range(1, n + 1):
                groups = {}
                bounds = {}
                for i in range(n):
                    extension = cyclic(skeleton, i - 3, length + 6)
                    d = next(
                        -offset
                        for offset in range(1, 4)
                        if cyclic(skeleton, i - offset, 1) == 'D'
                    )
                    e = next(
                        length - 1 + offset
                        for offset in range(1, 4)
                        if cyclic(skeleton, i + length - 1 + offset, 1) == 'D'
                    )
                    downs = [
                        j for j in range(d, e + 1) if cyclic(skeleton, i + j, 1) == 'D'
                    ]
                    gaps = [b - a - 1 for a, b in pairwise(downs)]
                    matrix = ((1, 0), (0, 1))
                    for gap in gaps:
                        check.check('complete up gap', gap in (1, 2))
                        matrix = matmul(matrix, MATRICES[gap])
                    entry_sum = sum(sum(row) for row in matrix)
                    cover_length = e - d
                    r = len(gaps)
                    a, b = 3 * r - cover_length, cover_length - 2 * r
                    weight = F(5, 2) ** a * 4**b
                    check.check(
                        'whole-gap cover endpoints',
                        length + 1 <= cover_length <= length + 5,
                    )
                    check.check('down balance', 22 * r > 9 * cover_length - 22)
                    check.check('entry sum bound', entry_sum <= F(5, 2) * weight)
                    check.check(
                        'exact weight identity',
                        weight**22
                        == F(25000**cover_length)
                        * F(125, 128) ** (22 * r - 9 * cover_length),
                    )
                    check.check(
                        'same extension same bound',
                        extension not in bounds or bounds[extension] == entry_sum,
                    )
                    bounds[extension] = entry_sum
                    groups.setdefault(extension, set()).update(
                        cyclic(word, i, length) for word in words
                    )
                check.check('extended binary complexity', len(groups) <= length + 7)
                for extension, contexts in groups.items():
                    groups_seen += 1
                    check.check(
                        'endpoint parser versus transfer',
                        len(contexts) <= bounds[extension],
                    )
                all_contexts = set().union(*groups.values())
                check.check(
                    'full context bound without roots',
                    len(all_contexts) ** 22 < (26 * (length + 7)) ** 22 * 25000**length,
                )

    # The retained structural evidence reconstructs literal ordinary paths
    # and rational controls. Import only those reconstruction helpers.
    source = (
        Path(__file__).resolve().parents[2]
        / 'L2914_unguarded_integral_return_fold/evidence/main.py'
    )
    spec = importlib.util.spec_from_file_location('held_fold', source)
    held = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(held)
    ordinary = []
    for labels, start, height, expected in (
        ('PR', 24, 7, 'DB'),
        ('PPR', 704, 12, 'PDB'),
        ('VR', 5963, 15, 'AEB'),
    ):
        values, rows = held.literal_path(check, labels, height, start)
        folded, transformed, _, _ = held.fold(check, values, rows)
        check.check(
            'ordinary first test',
            transformed == expected and all(x.denominator == 1 for x in folded),
        )
        ordinary.append({'word': labels, 'height': height, 'fold': transformed})
    wide = ['R' if (i + 1) * 25 // 61 - i * 25 // 61 else 'P' for i in range(61)]
    wide[2], wide[3] = wide[3], wide[2]
    controls = []
    for labels, height in (('VRPRPPRPRPR', 8), ('V' + ''.join(wide[2:]), 12)):
        values, rows = held.literal_path(check, labels, height)
        folded, transformed, _, folds = held.fold(check, values, rows)
        n = len(folded)
        c = sum(label in 'RDE' for label in transformed)
        ranks = {x: i for i, x in enumerate(sorted(folded))}
        check.check(
            'rational control rank rotation',
            all(
                ranks[folded[(i + 1) % n]] == (ranks[x] + c) % n
                for i, x in enumerate(folded)
            ),
        )
        check.check(
            'rational control not ordinary', all(x.denominator != 1 for x in folded)
        )
        for length in range(1, n + 1):
            contexts = {cyclic(transformed, i, length) for i in range(n)}
            check.check(
                'rational grammar context bound',
                len(contexts) ** 22 < (26 * (length + 7)) ** 22 * 25000**length,
            )
        controls.append({'n': n, 'c': c, 'folds': folds, 'ordinary': False})

    result = {
        'mechanical_skeletons': skeletons,
        'abstract_cyclic_decorations': decorations,
        'extended_binary_groups': groups_seen,
        'ordinary_paths': ordinary,
        'rational_controls': controls,
        'status': 'passed',
    }
    print(json.dumps(result, indent=2))


def log_interval(base: int, bits: int) -> tuple[int, int, int]:
    """Bound 2 atanh(1/base) by integer endpoints divided by 2**bits."""
    scale = 1 << bits
    terms = bits // 2 + 32
    power = base
    total = 0
    for j in range(terms):
        total += scale // ((2 * j + 1) * power)
        power *= base * base
    numerator = 2 * scale * base * base
    denominator = (2 * terms + 1) * (base * base - 1) * power
    tail = (numerator + denominator - 1) // denominator
    return 2 * total, 2 * total + 2 * terms + tail, scale


def check_cf(check: Checker) -> None:
    """Certify every relevant upper convergent over the entire finite band."""

    def verify(ok: bool, message: str) -> None:
        check.check(message, ok)
        if not ok:
            raise ValueError(message)

    BITS = 4096
    lo2, hi2, scale = log_interval(3, BITS)
    lo3, hi3, _ = log_interval(2, BITS)
    verify(3 * lo2 > 2 * scale, 'ln2 > 2/3')
    N0 = 25000**50
    qcap = (5 * N0 + 1) // 2
    left, right = F(lo3, hi2), F(hi3, lo2)
    pm2, pm1, qm2, qm1 = 0, 1, 1, 0
    rows = []
    terms = []
    while True:
        digit = left.numerator // left.denominator
        verify(digit == right.numerator // right.denominator, 'interval fixes CF digit')
        terms.append(digit)
        p, q = digit * pm1 + pm2, digit * qm1 + qm2
        if q > qcap:
            break
        n, c = 2 * q - p, 2 * p - 3 * q
        upper = p * lo2 - q * hi3 > 0
        lower = p * hi2 - q * lo3 < 0
        verify(upper != lower, 'orientation certified')
        if upper and n > 36000000 and 9 * n < 22 * c and 2 * c < n:
            t = 0
            while 26 * (22 * (t + 1) + 7) * 25000 ** (t + 1) < n:
                t += 1
            verify(t >= 1, 'spacing length available')
            Lbound = p * lo2 - q * hi3
            margin_num = 81 * 3 ** (53 * t) * Lbound
            margin_den = 2 * q * scale
            verify(margin_num > margin_den, 'exact log defect exceeds context ceiling')
            rows.append(
                {
                    'A': str(p),
                    'K': str(q),
                    'n': str(n),
                    'c': str(c),
                    't': t,
                    'margin_lower': str(margin_num // margin_den),
                }
            )
        left, right = 1 / (right - digit), 1 / (left - digit)
        pm2, pm1, qm2, qm1 = pm1, p, qm1, q

    # Q_(t+1) bounds n when t is the greatest admitted positive integer.
    # With ln2>2/3 and K<5n/2 it suffices that m>(25/4)n².
    Q2 = 26 * 51 * 25000**2
    verify(25 * Q2**2 < 54 * 3**53, 'initial Legendre interval')
    verify(25000**2 * F(73, 51) ** 2 < 3**53, 'Legendre induction ratio')

    check.check('complete CF coverage count', len(terms) == 423)
    check.check('all relevant upper convergents', len(rows) == 203)
    margin = min(int(row['margin_lower']) for row in rows)
    check.check('certified minimum defect ratio', margin == 5129)
    print(
        f'CF certificate: {len(terms)} digits, {len(rows)} upper candidates, margin > {margin}'
    )


def main() -> int:
    """Run the retained grammar, arithmetic and comparison-map inputs."""
    evidence_parser(__doc__, quick=False).parse_args()
    check = Checker(quiet=True)
    check_grammar(check)
    check_cf(check)
    for multiplier, offset, orbit in (
        (3, -1, (5, 7)),
        (3, -1, (17, 25, 37, 55, 41, 61, 91)),
        (5, 1, (13, 33, 83)),
        (5, 1, (17, 43, 27)),
    ):
        for x, y in zip(orbit, orbit[1:] + orbit[:1]):
            numerator = multiplier * x + offset
            check.check(
                'ordinary comparison cycle', numerator // (numerator & -numerator) == y
            )
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
