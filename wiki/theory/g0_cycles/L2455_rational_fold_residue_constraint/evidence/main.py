"""Complete L2455 denominator and periodic-input certificates.

Run from the repository root with uv run --no-sync python -O and this path.
Default and quick have identical scope and take a few seconds. All arithmetic
is exact, all necessary starting intervals are exhausted, and unresolved
paths fail. There is no cutoff on visited orbit heights.
"""

from __future__ import annotations

from fractions import Fraction as F
from pathlib import Path
from runpy import run_path

from tools import Checker, evidence_parser

CHECK = Checker(quiet=True)


def require(ok: object, label: str) -> None:
    """Keep theorem checks active under optimized Python."""
    if not CHECK.check(label, bool(ok)):
        raise RuntimeError(label)


def census(b: int, kind: str) -> list[tuple[int, int, int, tuple[int, ...]]]:
    """Resolve every potential odd minimum with memoized actual trajectories."""
    forcing, bound = (-b, 6 * b) if kind == 'P' else (5 * b, 29 * b)
    resolved: set[int] = set()
    cycles: set[tuple[int, ...]] = set()
    maximum = 0
    for m in range(1, bound, 2):
        path, positions = [], {}
        x = m
        while x > 0 and x not in positions and x not in resolved:
            require(len(path) < 10000, 'every tested orbit resolves')
            positions[x] = len(path)
            path.append(x)
            t = 3 * x + forcing
            if t == 0:
                x = 0
                break
            while t % 2 == 0:
                t //= 2
            x = t
        if x in positions:
            cc = path[positions[x] :]
            index = cc.index(min(cc))
            cycles.add(tuple(cc[index:] + cc[:index]))
        resolved.update(path)
        maximum = max(maximum, len(path))
    compatible = []
    for cc in sorted(cycles):
        total = 0
        for i, x in enumerate(cc):
            y, exponent = 3 * x + forcing, 0
            require(y > 0, 'positive cycle branch')
            while y % 2 == 0:
                y //= 2
                exponent += 1
            require(
                y == cc[(i + 1) % len(cc)] and exponent >= 1,
                'exact primitive ordinary odd cycle',
            )
            total += exponent
        if 2 * total == 3 * len(cc) if kind == 'P' else 3 * total == 5 * len(cc):
            compatible.append((min(cc), len(cc), total, cc))
    print(
        'b',
        b,
        kind,
        'odd starts',
        (bound // 2),
        'max new steps',
        maximum,
        'compatible cycles',
        [(m, k, a) for m, k, a, _ in compatible],
    )
    return compatible


def residue_periods(b: int, kind: str) -> set[int]:
    """Exhaust the exact permutation quotient, including composite denominators."""
    aa, nn, dd = (9, 5, 8) if kind == 'P' else (27, 23, 32)
    inv = pow(dd, -1, b)
    remaining = set(range(b))
    periods = set()
    while remaining:
        start = next(iter(remaining))
        x, count = start, 0
        while True:
            require(x in remaining, 'permutation cycle has no earlier intersection')
            remaining.remove(x)
            count += 1
            x = (aa * x + nn) * inv % b
            if x == start:
                break
        periods.add(count)
    return periods


def main() -> int:
    """Check every finite premise of the stated unrestricted-state obstruction."""
    evidence_parser(__doc__).parse_args()
    require(
        F(9, 8) * F(23, 32) + F(5, 8) - F(27, 32) * F(5, 8) - F(23, 32) == F(3, 16),
        'unit translation',
    )
    require(288 < 289 and 32 * 29**3 > 92**3, 'both complete minimum bounds')
    cases = (
        (5, 'P', 4),
        (7, 'P', 3),
        (11, 'P', 10),
        (17, 'Q', 16),
        (19, 'P', 18),
        (23, 'P', 11),
        (29, 'Q', 14),
        (31, 'Q', 10),
        (37, 'P', 36),
        (53, 'P', 52),
        (59, 'P', 58),
        (71, 'P', 35),
        (73, 'P', 6),
        (79, 'P', 39),
        (83, 'P', 82),
        (101, 'P', 20),
        (217, 'Q', 30),
        (449, 'P', 56),
        (503, 'P', 251),
        (583, 'P', 260),
    )
    for b, kind, period in cases:
        compatible = census(b, kind)
        periods = {a // (3 if kind == 'P' else 5) for _, _, a, _ in compatible}
        require(periods == {1}, 'all compatible state periods are one')
        require(
            period in residue_periods(b, kind) and period > 1,
            'longer source residue period cannot be lifted',
        )
    compatible = census(217, 'P')
    require(
        any((m, k, a) == (313, 36, 54) for m, k, a, _ in compatible),
        'rational denominator control has P period eighteen',
    )
    helper = Path(__file__).resolve().parents[5] / (
        'wiki/research/g0_cycles/integral_return_folding/evidence/util/finite_folds.py'
    )
    base = run_path(str(helper))
    base['controls']()
    require(base['CHECK'].finish() == 0, 'ordinary comparison cycles')
    return CHECK.finish()


if __name__ == '__main__':
    raise SystemExit(main())
