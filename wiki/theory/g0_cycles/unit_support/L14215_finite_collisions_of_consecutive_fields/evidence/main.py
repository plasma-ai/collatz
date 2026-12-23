"""Check the finite reductions for consecutive quadratic fields.

From the repository root run
uv run --no-sync python wiki/theory/g0_cycles/unit_support/L14215_finite_collisions_of_consecutive_fields/evidence/main.py
Allow a few seconds. Both modes check integer constants, sample Pell
reductions and the final 36 index pairs. Full mode also reruns the
directed integer certificates of L10642 on all 16666 small cores.
Use --quick to omit that replay. No data files are required. Neither
mode proves the logarithm bound or the infinite reductions.
"""

from __future__ import annotations

from itertools import combinations
from math import gcd
from pathlib import Path
from runpy import run_path

from tools import Checker, evidence_parser


def factors(z: int) -> dict[int, tuple[int, int]]:
    """Compute W and V at odd indices below 16 from the U recurrence."""
    previous, current = 0, 1
    values = {}
    for k in range(1, 16, 2):
        values[k] = current + previous, current - previous
        previous, current = current, 2 * z * current - previous
    return values


def check_middle_sites(checker: Checker) -> None:
    """Compare the two square identities and the gcd in each separate field."""
    rows = pairs = 0
    for g, c in ((1, 4), (5, 2), (11, 2)):
        for z, sign, divisor in ((2 * c * g - 1, 1, 2 * c), (6 * g + 1, -1, 6)):
            traces = [1, z]
            for _ in range(2, 16):
                traces.append(2 * z * traces[-1] - traces[-2])
            sites = {}
            for k, (w, v) in factors(z).items():
                site, remainder = divmod(traces[k] + sign, divisor)
                if (
                    remainder
                    or site % 2 != 1
                    or traces[k] - 1 != (z - 1) * w**2
                    or traces[k] + 1 != (z + 1) * v**2
                ):
                    checker.check(f'Odd square reduction at {(g, c, sign, k)}', False)
                    return
                sites[k] = site
                rows += 1
            for i, j in combinations(sites, 2):
                if gcd(sites[i], sites[j]) != sites[gcd(i, j)]:
                    checker.check(f'Middle gcd at {(g, c, sign, i, j)}', False)
                    return
                pairs += 1
    checker.check('48 odd rows and 168 within-field pairs', (rows, pairs) == (48, 168))


def check_constants(checker: Checker) -> None:
    """Check the margins in both logarithm estimates using e > 27/10."""
    checker.check(
        'Logarithm bounds for the two units and the cutoff substitutions',
        27**3 > 14 * 10**3
        and 27**16 > 14 * 100000 * 10**16
        and 27**40 > 6 * 10**15 * 10**40
        and 27**7 > 1000 * 10**7,
    )
    checker.check(
        'Matveev constants with three and at most four logarithms',
        2**38 * 16 * 3 * 16 < 10**15 and 2**44 * 4 * 2 * 12 * 81 < 10**18,
    )
    checker.check(
        'Bounds for H and N after reinsertion',
        2 * 10**19 * 83 * 81 + 170 < 2 * 10**23
        and 10**30 > 2 * 10**23 * 71**3
        and 3 * 10**15 * (10**30) ** 3 * 501 < 10**109,
    )
    constant = 2**38 * 16 * 3 * 32**2 * 8
    checker.check(
        'Initial index cutoff at gap one',
        constant < 10**18 and 3 * 10**22 > 2 + 67 * constant,
    )


def check_rise(checker: Checker) -> None:
    """Test all odd pairs 1 < j < J < 16 with g <= J and g = 5 modulo 6."""
    counts = {}
    survivors = []
    for g in range(5, 16, 6):
        outgoing, incoming = factors(6 * g + 1), factors(4 * g - 1)
        counts[g] = 0
        for j, big_j in combinations(range(3, 16, 2), 2):
            if big_j < g:
                continue
            w, v = outgoing[j][0], incoming[big_j][1]
            signed = (-1) ** ((big_j - 1) // 2) * big_j
            if (
                w % 3 != j % 3
                or v % 3 != 1
                or w % 8 != (-1) ** ((j - 1) // 2) % 8
                or v % 8 != signed % 8
                or (w - j) % (2 * g)
                or (v - signed) % (2 * g)
                or w == v
            ):
                checker.check(f'Gap-one comparison at {(g, j, big_j)}', False)
                return
            counts[g] += 1
            if (w - v) % 24 == 0:
                survivors.append((g, j, big_j, j - signed))
    checker.check(
        'All odd index comparisons, including multiples of three',
        counts == {5: 21, 11: 15},
    )
    checker.check(
        'Remaining pairs modulo 24 fail modulo twice the core',
        survivors == [(5, 13, 15, 28), (11, 13, 15, 28)]
        and all(delta % (2 * g) for g, _, _, delta in survivors),
    )


def main() -> int:
    """Run the finite checks and optionally certify the strict index cutoff."""
    args = evidence_parser('Check consecutive quadratic field reductions.').parse_args()
    checker = Checker()
    check_middle_sites(checker)
    check_constants(checker)
    check_rise(checker)
    if not args.quick:
        area = Path(__file__).resolve().parents[2]
        owner = area / 'L10642_matched_exponent_one_separation'
        result = run_path(str(owner / 'evidence' / 'util' / 'finite.py'))['run']()
        worst = result['worst_cutoff']
        checker.check(
            'L10642 strict cutoff at 16666 cores, maximum 16 at g=5',
            result['count'] == 16666
            and result['N_strictly_below'] == 10**22
            and worst['J_strictly_below'] == 16
            and worst['g'] == 5,
        )
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
