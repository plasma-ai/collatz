"""Exact finite checks of the multiplier-tail construction, not of natural H1.

From the repository root:
  uv run --no-sync python wiki/research/spine_potential/reaching_one_iff_kills_l315/outside_methods/multiplier_tail_transfer/evidence/main.py

Dependencies: the repository tools.Checker and evidence_parser, Python integers
and fractions only. One thread; normally a few seconds; below 1 GiB. The full
run checks all 1920 two-odd inputs d=12..71, odd u=1..63; all 1408 source inputs
j in {5,7,11,13}, residual depths 0..10, odd u=1..63; all 510 words of lengths
1..8 in the prescribed-shadow construction; 25 affine degenerations; and the
retained signed paths, positive pd control, and actual meeting. No quick mode.

The pd statements use either a proved all-future geometric cutoff or a fully
checked final cycle. The negative control has a complete eventual tail. These
checks neither assert a positive natural H1 example nor decide H1 transfer.
No discovery search, network, local path, cached success, or floating arithmetic
is consumed. Exhaustion of a required positive orbit certificate fails the run.
"""

from __future__ import annotations

import json
import sys
from fractions import Fraction
from itertools import pairwise
from pathlib import Path

from tools import Checker, evidence_parser


def step(value: int) -> int:
    """Apply one literal shortcut step on a signed integer."""
    return (3 * value + 1) // 2 if value % 2 else value // 2


def depth(value: int) -> int:
    """Return the finite depth, refusing the infinite-depth pole."""
    centered = abs(value + 1)
    if centered == 0:
        raise ValueError('the pole has infinite depth')
    return (centered & -centered).bit_length() - 1


def controller(d: int) -> tuple[int, int, int]:
    """Select the odd position, literal carry and integral multiplier."""
    a = next(a for a in range(1, 7) if ((1 << d) + 3 + (1 << a)) % 9 == 0)
    if ((1 << d) + 3 + (1 << a)) % 27 == 0:
        a += 6
    carry = 3 + (1 << a)
    return a, carry, ((1 << d) + carry) // 9


def iterate(value: int, length: int) -> tuple[int, int, int, tuple[int, ...]]:
    """Actual branches, with their independent affine carry accumulation."""
    ones = carry = 0
    bits = []
    for t in range(length):
        bit = value % 2
        bits.append(bit)
        ones += bit
        carry = 3**bit * carry + bit * (1 << t)
        value = step(value)
    return value, ones, carry, tuple(bits)


def phase13_at_least(lower: int) -> int:
    """Choose a tested depth phase at or above the requested cutoff."""
    return 13 + 18 * max(0, (lower - 13 + 17) // 18)


def check_operations(checker: Checker) -> None:
    """Check both guarded operations on their complete declared grids."""
    errors = []
    source_errors = []
    phases = set()
    count = source_count = 0
    for d in range(12, 72):
        a, carry, multiplier = controller(d)
        phases.add(d % 18)
        for core in range(1, 64, 2):
            count += 1
            x = (1 << d) * core - 1
            z = (x + carry * core) // 2
            end, ones, actual_carry, bits = iterate(multiplier * x, d + 1)
            expected = tuple(int(t in (0, a)) for t in range(d + 1))
            valid = (
                1 <= a < d
                and a <= 12
                and 0 < carry <= 4099
                and 9 * multiplier == (1 << d) + carry
                and multiplier % 6 in (1, 5)
                and ones == 2
                and actual_carry == carry
                and bits == expected
                and end == z
                and 0 < 5 * z < 4 * x
                and (d < 14 or 3 * z < 2 * x)
            )
            if not valid:
                errors.append((d, core))
    for j in (5, 7, 11, 13):
        multiplier = ((1 << j) + 1) // 3
        for residual in range(11):
            for core in range(1, 64, 2):
                source_count += 1
                x = (1 << (j + residual)) * core - 1
                end, ones, carry, bits = iterate(multiplier * x, j)
                expected = x + ((x + 1) >> j)
                valid = (
                    end == expected
                    and depth(end) == residual
                    and ones == carry == 1
                    and bits == (1,) + (0,) * (j - 1)
                )
                if not valid:
                    source_errors.append((j, residual, core))
    checker.check(
        '1920 two-odd operations with every actual guard',
        count == 1920 and not errors,
        str(errors[:1]),
    )
    checker.check('all eighteen carry phases covered', phases == set(range(18)))
    checker.check(
        '1408 source operations, with multiplier as the start',
        source_count == 1408 and not source_errors,
        str(source_errors[:1]),
    )


def check_prescribed_shadows(checker: Checker) -> None:
    """Check output words and the source's all-future pd certificates."""
    errors = []
    count = pd_count = 0
    for length in range(1, 9):
        d = phase13_at_least(34 * (length + 1))
        _, carry, _ = controller(d)
        coefficient = (1 << d) + carry
        for encoded in range(1 << length):
            bits = tuple((encoded >> t) & 1 for t in range(length))
            ones = word_carry = 0
            for t, bit in enumerate(bits):
                word_carry = 3**bit * word_carry + bit * (1 << t)
                ones += bit
            residue = (-word_carry * pow(3**ones, -1, 1 << length)) % (1 << length)
            modulus = 1 << (length + 1)
            core = ((2 * residue + 1) * pow(coefficient, -1, modulus)) % modulus
            x = (1 << d) * core - 1
            z = (coefficient * core - 1) // 2
            valid = (
                core % 2 == 1
                and 0 < core < modulus
                and z > 0
                and z % (1 << length) == residue
                and iterate(z, length)[3] == bits
            )
            count += 1
            value = x
            for s in range(length + 1):
                horizon = 20 * (s + 1) + 13 * (length + 1)
                remaining = d - s
                # This exact inequality controls ALL times after horizon.
                # The certified initial odd run controls the preceding times.
                certified = (
                    value + 1 == (1 << remaining) * 3**s * core
                    and depth(value) == remaining
                    and remaining >= horizon + 1
                    and 32**horizon > (3**s * core) ** 3 * 27**horizon
                )
                valid = valid and certified
                pd_count += 1
                value = step(value)
            if not valid:
                errors.append((length, encoded, d, core))
    expected_pd = sum((length + 1) * (1 << length) for length in range(1, 9))
    checker.check('geometric cutoff constants', 32**20 > 27**21 and 32**13 > 8 * 27**13)
    checker.check(
        'all 510 output words, with certified source pd prefixes',
        count == 510 and pd_count == expected_pd and not errors,
        str(errors[:1]),
    )


def check_couplings(checker: Checker) -> None:
    """Check the actual affine state and its two degenerate comparisons."""
    errors = []
    for r in range(25):
        big_time = 5 + 2 * r
        small_time = r + 2
        d = phase13_at_least(21 * (big_time + 1))
        _, carry, _ = controller(d)
        x = (1 << d) - 1
        z = (1 << (d - 1)) + 3
        alpha = Fraction((1 << d) + carry, 1 << (d + 1))
        beta = Fraction(1, 2)
        source, target = x, z
        reference = 3
        reference_ones = 0
        valid = carry == 7
        for t in range(big_time + 1):
            valid = (
                valid and target == (1 << (d - 1 - t)) * 3**reference_ones + reference
            )
            valid = valid and target + 1 == alpha * (source + 1) + beta
            source_bit, target_bit = source % 2, target % 2
            next_alpha = alpha * Fraction(3**target_bit, 3**source_bit)
            beta = (
                3**target_bit * beta + 1 - target_bit - next_alpha * (1 - source_bit)
            ) / 2
            alpha = next_alpha
            reference_ones += reference % 2
            source, target, reference = step(source), step(target), step(reference)
        source_small, p, _, _ = iterate(x, small_time)
        source_big = iterate(x, big_time)[0]
        target_big, q, _, _ = iterate(z, big_time)
        initial_alpha = Fraction((1 << d) + carry, 1 << (d + 1))
        offset = 2 - Fraction(7 * 3 ** (r + 2), 1 << (2 * r + 6))
        valid = (
            valid
            and p == q == small_time
            and target_big + 1
            == initial_alpha * Fraction(1, 3 ** (r + 3)) * (source_big + 1) + offset
            and target_big + 1
            == initial_alpha * Fraction(1, 1 << (r + 3)) * (source_small + 1) + offset
            and Fraction(65, 64) <= offset < 2
            and offset.denominator == 1 << (2 * r + 6)
        )
        if not valid:
            errors.append(r)
    checker.check(
        '25 actual synchronous and equal-one-count degenerations',
        not errors,
        str(errors[:1]),
    )


def closed_path_valid(path: list[int]) -> bool:
    """Verify every transition of a retained finite path."""
    return len(path) >= 2 and all(step(a) == b for a, b in pairwise(path))


def repeated_orbit(seed: int, bound: int) -> tuple[list[int], int] | None:
    """Return an exact repeated orbit, or None on exhaustion."""
    positions: dict[int, int] = {}
    path = []
    value = seed
    while value not in positions and len(path) < bound:
        positions[value] = len(path)
        path.append(value)
        value = step(value)
    if value not in positions:
        return None
    return path, positions[value]


def pd_inventory(path: list[int], cycle_start: int) -> dict[int, int]:
    """Exact all-future scores: one further period bounds all later periods."""
    depths = [depth(value) for value in path]
    future = max(
        3 * depths[j] - 2 * (len(path) + j - cycle_start)
        for j in range(cycle_start, len(path))
    )
    answer = {}
    for t in range(len(path) - 1, -1, -1):
        score = 3 * depths[t] - 2 * t
        if score >= future:
            answer[t] = depths[t]
        future = max(future, score)
    return answer


def check_controls(checker: Checker, controls: dict) -> None:
    """Verify the retained signed tails, positive pd times and meeting."""
    witness = controls['negative_surgery']
    source_path = witness['source_closed_path']
    target_path = witness['target_closed_path']
    x, z = witness['x'], witness['z']
    d, core = witness['d'], witness['u']
    a, carry, multiplier = controller(d)
    target_start = witness['target_cycle_start']
    cycle = target_path[target_start:-1]
    modified = iterate(multiplier * x, d + 1)
    valid = (
        (d, core, x, z, a, carry, multiplier)
        == (12, -37, -151553, -113720, 11, 2051, 683)
        and x == (1 << d) * core - 1
        and z == (x + carry * core) // 2
        and modified == (z, 2, carry, tuple(int(t in (0, a)) for t in range(d + 1)))
        and source_path[0] == x
        and len(source_path) == 81
        and source_path[-2:] == [-1, -1]
        and closed_path_valid(source_path)
        and target_path[0] == z
        and target_start == 98
        and len(cycle) == 11
        and target_path[-1] == target_path[target_start]
        and -1 not in target_path
        and closed_path_valid(target_path)
        and max(map(depth, cycle)) == 4
        and cycle.count(-17) == 1
        and depth(-17) == 4
    )
    checker.check('same surgery changes H1 on the retained signed whole tails', valid)
    positive = controls['positive_pd_pair']
    d, core = positive['d'], positive['u']
    _, carry, _ = controller(d)
    x = (1 << d) * core - 1
    z = (x + carry * core) // 2
    source_orbit = repeated_orbit(x, positive['max_steps'])
    target_orbit = repeated_orbit(z, positive['max_steps'])
    valid = (
        (d, core) == (103, 1) and source_orbit is not None and target_orbit is not None
    )
    if valid and source_orbit is not None and target_orbit is not None:
        xp, xi = source_orbit
        yp, yi = target_orbit
        valid = (
            set(xp[xi:]) == set(yp[yi:]) == {1, 2}
            and pd_inventory(xp, xi).get(20) == 83
            and pd_inventory(yp, yi).get(41) == 1
            and iterate(x, 20)[1] == iterate(z, 41)[1] == 20
        )
    checker.check(
        'positive equal-one-count pd control, certified through final cycles', valid
    )
    meeting = controls['meeting']
    d, core, aa, bb = (meeting[key] for key in ('d', 'u', 'source_time', 'target_time'))
    _, carry, _ = controller(d)
    x = (1 << d) * core - 1
    z = (x + carry * core) // 2
    first, p, cv, _ = iterate(x, aa)
    second, q, cw, _ = iterate(z, bb)
    denominator = (1 << (d + bb + 1)) * 3**p - (1 << aa) * 3**q * ((1 << d) + carry)
    right = (1 << (bb + 1)) * (3**p - cv) - (1 << aa) * (3**q - 2 * cw)
    horizon = max(aa, bb)
    valid = (
        (d, core, aa, bb, x, z) == (12, 35, 63, 23, 143359, 107572)
        and first == second == meeting['endpoint'] == 29
        and denominator != 0
        and denominator * core == right
        and core <= 4 * 6**horizon
        and (1 << d) <= (carry + 4) * 6**horizon
    )
    checker.check('actual meeting, carry equation and necessary budgets', valid)


def main() -> int:
    """Execute every declared panel and propagate failed obligations."""
    evidence_parser(__doc__, quick=False).parse_args()
    checker = Checker()
    controls = json.loads(
        (Path(__file__).parent / 'assets' / 'controls.json').read_text()
    )
    checker.check(
        'all required control panels present',
        set(controls) == {'negative_surgery', 'positive_pd_pair', 'meeting'},
    )
    check_operations(checker)
    check_prescribed_shadows(checker)
    check_couplings(checker)
    check_controls(checker, controls)
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
