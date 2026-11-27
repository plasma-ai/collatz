"""Finite coverage for Newton corrections, residue escape and rational images."""

from __future__ import annotations

from . import (
    field_projector,
    field_rational,
    field_syzygy,
    newton_constructions,
    newton_frames,
    residue_escape,
)
from .exact import require


def check_projection(checker):
    """Check the original-bank field identity and the edge of its parameter domain."""
    from flint import fmpq

    from .centered_packets import G, S
    from .core import bank
    from .field_descent import monomial, mul, power, project

    for multiplier in (3, 5, 9, 15):
        r = monomial(26, multiplier)
        z0 = monomial(295, multiplier**11)
        b = fmpq(multiplier, 2) ** 10
        terms = []
        for k in range(32):
            value = (
                project(mul(power(r, k * (k - 1) // 2), power(z0, k))) / multiplier**10
            )
            expected = fmpq(2) ** (S(k) + G(k) + k) / multiplier ** S(k + 1)
            require(value == expected, 'projection supplies the exact periodic clock')
            terms.append(value)
        for k in range(31):
            require(
                b * fmpq(multiplier, 2) ** (k + 1) * terms[k + 1]
                == 2 ** (G(k + 1) - G(k)) * terms[k],
                'source index-shift normalization',
            )
        partial = -sum((2 ** (G(k + 1) - G(k)) - 1) * terms[k] for k in range(31))
        modulus = 1 << 512
        reduced = int(partial.p) * pow(int(partial.q), -1, modulus) % modulus
        require(
            reduced == bank(multiplier, 1, 10, 512), 'projection uses the original bank'
        )
        for h, ell in ((1, 0), (1, 1), (2, 2)):
            data = field_rational.run(h, ell, m=2 * h + ell, a=multiplier)
            require(
                data['rational_rank'] == (1 if ell == 0 else 2),
                'boundary rational-image rank',
            )
        checker.check(
            f'a={multiplier}: exact bank projection and minimal m boundary', True
        )
    require(3**13500 < 2**21397, 'delta is strictly greater than 0.703')


def run(checker, quick=False):
    check_projection(checker)
    expected = {
        4: ([0, 0, 155, 544, 1343], [0, 0, 154, 544, 1343]),
        6: ([0, 0, 114, 501, 1271, 2541, 4429], [0, -29, 111, 501, 1271, 2541, 4429]),
        8: (
            [0, 0, 96, 454, 1171, 2401, 4225, 6819, 10236],
            [0, -47, 64, 438, 1171, 2401, 4225, 6819, 10236],
        ),
    }
    for n in (2, 4) if quick else (2, 3, 4, 6, 8):
        print(f'Rebuilding Newton lattice n={n}', flush=True)
        result = newton_frames.run(n)
        require(n not in expected or result == expected[n], 'Newton profile witness')
        checker.check(
            f'n={n}: regenerated Newton profile and confluent integer basis', True
        )
    newton_frames.controls()
    checker.check('Newton nodes and primitive products on both actual cycles', True)
    product_values = {
        2: (206, 227),
        4: (1756, 2007),
        6: (5690, 6607),
        8: (13048, 15297),
    }
    for n in (2, 4) if quick else (2, 4, 6, 8):
        print(f'Checking explicit Newton constructions n={n}', flush=True)
        rows = newton_constructions.run(n, wide=True)
        first = next(row for row in rows if row['kind'] == 'product')
        require(
            (first['V'], first['H']) == product_values[n], 'primitive Newton product'
        )
        require(
            all(row['margin'] < 0 for row in rows if 'margin' in row),
            'finite divided-difference failures',
        )
        checker.check(
            f'n={n}: full-content products and three divided differences', True
        )
    for a, eta in ((3, -1), (5, 1)):
        rows = newton_constructions.run(4, a, eta)
        require(
            all(row['margin'] < 0 for row in rows if 'margin' in row),
            'finite multiplier and offset interpolation controls',
        )
    expected_escape = {
        2: (1614, 790, 824),
        4: (12065, 6068, 5997),
        6: (39380, 20189, 19191),
        8: (91594, 47461, 44133),
    }
    for n in (2, 4) if quick else (2, 4, 6, 8):
        print(f'Checking centered residue escape n={n}', flush=True)
        row = residue_escape.run(n)
        require(
            (row['lower_value'], row['H'], row['margin']) == expected_escape[n],
            'centered residue-escape witness',
        )
        checker.check(f'n={n}: lower-aligned primitive residue escape', True)
    for a, eta, expected_margin in ((3, -1, 5997), (5, 1, 5867)):
        row = residue_escape.run(4, a, eta)
        require(
            row['margin'] == expected_margin, 'offset and multiplier residue witness'
        )
    residue_escape.controls()
    checker.check('both actual cycles fail residue escape', True)
    positive = {
        1: [(135, 130), (134, 128)],
        2: [(291, 248), (295, 253)],
        4: [(748, 585), (747, 587)],
    }
    for h in (1, 2) if quick else (1, 2, 4):
        for ell in (0, 1, 2):
            print(f'Checking rational image h={h}, ell={ell}', flush=True)
            data = field_rational.run(h, ell)
            require(
                data['rational_rank'] == (1 if ell == 0 else 2),
                'finite rational-image rank',
            )
            if ell == 1:
                require(
                    [(row['lower_value'], row['H']) for row in data['rows']]
                    == positive[h],
                    'finite positive rational-image witness',
                )
                require(
                    all(
                        row['constant_mod_a'] and not row['linear_mod_a']
                        for row in data['rows']
                    ),
                    'root-free rational-image witnesses',
                )
            if ell == 0:
                require(
                    all(row['margin'] < 0 for row in data['rows']),
                    'one-parameter negative control',
                )
            checker.check(
                f'h={h},ell={ell}: exact rational image, denominator and values', True
            )
    for a, eta, margins in ((3, -1, [43, 42]), (5, 1, [-6, -6])):
        data = field_rational.run(2, 1, a=a, eta=eta)
        require(
            [row['margin'] for row in data['rows']] == margins, 'field control margins'
        )
    for h in (1, 2) if quick else (1, 2, 4, 8):
        for ratio in (5, 7, 10):
            for endpoint in (0, 2 * h):
                data = field_projector.run(h, ratio * h, endpoint)
                require(data['margin'] < 0, 'finite q-projector margin')
        checker.check(
            f'h={h}: exact endpoint projectors and negative finite margins', True
        )
    for a, eta in ((3, -1), (5, 1)):
        data = field_projector.run(2, 10, 0, a, eta)
        require(data['margin'] < 0, 'q-projector controls')
    for h, ell in (
        ((1, 6), (2, 6)) if quick else ((1, 6), (2, 6), (4, 6), (4, 24), (8, 24))
    ):
        field_syzygy.run(h, ell)
        checker.check(
            f'h={h},ell={ell}: zero relations, source rank and every normal form', True
        )
    for a, eta in ((3, -1), (5, 1)):
        field_syzygy.run(2, 6, a, eta)
    field_syzygy.controls()
    checker.check('rational-image construction retains both actual cyclic roots', True)
    if not quick:
        for h, ell, best in ((2, 1, -158), (4, 1, -386), (2, 2, -154), (4, 2, -291)):
            data = field_rational.run(h, ell, kernel_test=True)['kernel_test']
            require(
                data['image_rank'] == 2 and data['zero_images'] == 0,
                'finite coefficient-kernel images',
            )
            require(
                max(row['margin'] for row in data['rows']) == best,
                'finite coefficient-kernel failure',
            )
            checker.check(
                f'h={h},ell={ell}: unweighted preimage reduction and output margin',
                True,
            )
    require(3**41 < 2**65, 'strict comparison in the conditional coefficient budget')

    require(3**13500 < 2**21397, 'delta is strictly greater than 0.703')
