"""Exact author checks of the ten reset-core witnesses and native controls.

Run from the repository root with uv run --no-sync python <this path>.
Integer and Fraction arithmetic; normally below one second. The proof supplies
ordinary recovery and arbitrary cyclic concatenation. No source census or
universal ordinary-source selection is claimed.
"""

from __future__ import annotations

import json
from collections.abc import Sequence
from fractions import Fraction as F
from pathlib import Path
from typing import TypedDict

from tools import Checker, evidence_parser

CHECK = Checker(quiet=True)


class Core(TypedDict):
    """One retained substitution and its source height charge."""

    name: str
    source: list[int]
    target: list[int]
    kappa: str
    charge: int


def require(name: str, condition: bool) -> None:
    """Record an exact condition and stop on failure."""
    if not CHECK.check(name, bool(condition)):
        raise ValueError(name)


def numerator(word: Sequence[int]) -> int:
    """Return the reset numerator by exact composition."""
    value, total = 0, 0
    for a in word:
        value = 3 * value + 2**total * (2**a - 2)
        total += a
    return value


def affine(word: Sequence[int], slope: F = F(1), offset: F = F(0)) -> list[tuple[F, F]]:
    """Return every affine label, including both block endpoints."""
    result = [(slope, offset)]
    for a in word:
        slope, offset = 3 * slope / 2**a, (3 * offset + 1) / 2**a
        result.append((slope, offset))
    return result


def cycle(
    word: Sequence[int], coefficient: int = 3, sign: int = 1
) -> tuple[list[F], int]:
    """Reconstruct and check a rational closed word."""
    c, total = 0, 0
    for a in word:
        c = coefficient * c + sign * 2**total
        total += a
    denominator = 2**total - coefficient ** len(word)
    x = F(c, denominator)
    result = []
    for a in word:
        result.append(x)
        x = (coefficient * x + sign) / 2**a
    require('cycle closure', x == result[0])
    return result, denominator


def cores() -> list[Core]:
    """Check all retained core identities and complete height charges."""
    rows: list[Core] = json.loads(
        (Path(__file__).parent / 'assets/cores.json').read_text()
    )
    require(
        'ten distinct retained cores',
        len(rows) == 10 and len({r['name'] for r in rows}) == 10,
    )
    expected_names = {
        'triple',
        'double',
        'triple_shared',
        'isolated_shared',
        'triple_with_isolated',
    }
    expected_names.update(f'joint_{g}' for g in (2, 3, 4, 6, 7))
    require('exact core inventory', {r['name'] for r in rows} == expected_names)
    gap_table = {
        2: (F(97, 36), F(1601685, 524288)),
        3: (F(97, 36), F(3173823, 1048576)),
        4: (F(97, 36), F(6259005, 2097152)),
        6: (F(431089, 147456), F(51295599, 8388608)),
        7: (F(1393619, 294912), F(245456973, 16777216)),
    }
    for row in rows:
        source, target, kappa = row['source'], row['target'], F(row['kappa'])
        require(
            'positive letters and equal counts',
            min(source + target) >= 1
            and len(source) == len(target)
            and sum(source) == sum(target),
        )
        require(
            'reset numerator identity', numerator(target) == kappa * numerator(source)
        )
        require('positive descending reset', F(1, 2) < kappa < 1)
        source_labels = affine(source)
        target_labels = affine(target, kappa, kappa - 1)
        a, b = source_labels[-1]
        require(
            'endpoint reset identity',
            target_labels[-1] == (kappa * a, kappa * (b + 1) - 1),
        )
        require(
            'positivity for every input at least one',
            all(a > 0 and a + b > 0 for a, b in target_labels),
        )
        a, b = source_labels[row['charge']]
        slope_gap = min(a - c for c, d in target_labels[:-1])
        initial_gap = min(a + b - c - d for c, d in target_labels[:-1])
        require(
            'every affine target label strictly below its source charge',
            slope_gap >= 0 and initial_gap > 0,
        )
        if row['name'].startswith('joint_'):
            g = int(row['name'].split('_')[1])
            require(
                'printed joint height table', (slope_gap, initial_gap) == gap_table[g]
            )
        if row['name'] == 'isolated_shared':
            require(
                'isolated endpoint formula',
                source_labels[-1] == (F(531441, 65536), F(1515665, 65536)),
            )
            require(
                'isolated target peak formula',
                target_labels[8] == (F(54783, 8192), F(116575, 8192)),
            )
        print(
            row['name'],
            'N',
            numerator(source),
            numerator(target),
            'height margins',
            slope_gap,
            initial_gap,
        )
    return rows


def controls(rows: list[Core]) -> None:
    """Check the signed, coefficient-five, terminal and rational controls."""
    for coefficient, sign, word, maximum in (
        (3, -1, (1, 2), 20),
        (3, -1, (1, 1, 1, 2, 1, 1, 4), 272),
        (5, 1, (1, 5, 1), 416),
        (5, 1, (1, 3, 3), 216),
        (3, 1, (2, 2, 2), 4),
    ):
        labels, denominator = cycle(word, coefficient, sign)
        require(
            'ordinary odd control labels',
            all(x.denominator == 1 and x.numerator % 2 == 1 for x in labels),
        )
        require(
            'complete control maximum',
            max(coefficient * x + sign for x in labels) == maximum,
        )
        if coefficient == 5:
            require('coefficient-five smooth-recovery obstruction', denominator == 3)
    for source, target, sm, tm, denominator in (
        ((1, 2, 1, 2, 3, 2), (1, 1, 1, 1, 2, 5), 14444, 27980, 1319),
        ((1, 2, 1, 1, 1, 5, 2), (1, 1, 2, 1, 1, 2, 5), 141728, 107492, 6005),
    ):
        xs, _ = cycle(source)
        ys, _ = cycle(target)
        require(
            'rational complete-height fixture',
            3 * max(xs) + 1 == F(sm, denominator)
            and 3 * max(ys) + 1 == F(tm, denominator),
        )
    first = next(r for r in rows if r['name'] == 'isolated_shared')
    second = next(r for r in rows if r['name'] == 'triple_with_isolated')
    source = first['source'] + second['source'] + [1] * 4
    target = first['target'] + second['target'] + [1] * 4
    xs, _ = cycle(source)
    ys, _ = cycle(target)
    require(
        'non-subunit rational calibration',
        min(xs) == F(8509144588219, 1170495537221) and min(xs) > 7,
    )
    require(
        'rational calibration reset and complete descent',
        ys[0] + 1 == F(2029, 3888) * (xs[0] + 1) and max(ys) < max(xs),
    )
    print(
        'Native controls and rational calibrations checked; no ordinary source is inferred.'
    )


def main() -> int:
    """Run the exact author evidence."""
    evidence_parser(__doc__).parse_args()
    controls(cores())
    return CHECK.finish()


if __name__ == '__main__':
    raise SystemExit(main())
