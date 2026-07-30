#!/usr/bin/env python3
"""Direct-definition exact census for L571 clauses (ii)--(iv).

The author driver checks closed forms through helper predicates.  This
independent leg materializes each family from its valuation/congruence
definition on complete periods, then compares the resulting sets and exact
Fractions.  No author module is imported.
"""

from __future__ import annotations

import argparse
import sys
from fractions import Fraction


def v2(n: int) -> int:
    """Return v_2(n), refusing zero."""
    if n == 0:
        raise ValueError('v2(0) is undefined')
    n = abs(n)
    answer = 0
    while n % 2 == 0:
        n //= 2
        answer += 1
    return answer


def families(K: int, T: int, period: int) -> tuple[set[int], ...]:
    """Materialize the four standard deep unions, plus compound at K=1."""
    climb = {x for x in range(period) if (x + 1) % (1 << T) == 0}
    desc = {x for x in range(period) if x % (1 << T) == 0}
    jump_x1 = {
        x
        for x in range(period)
        if x % (1 << K) == 0
        and ((x // (1 << K)) + 1) % (1 << T) == 0
    }
    jump_x = {
        x
        for x in range(period)
        if x % (1 << (K - 1)) == 0
        and (3 * (x // (1 << (K - 1))) + 1) % (1 << (T + 1)) == 0
    }
    result: tuple[set[int], ...] = (climb, desc, jump_x1, jump_x)
    if K == 1:
        compound = {
            x
            for x in range(period)
            if x % 2 == 0
            and (3 * (x // 2) + 1) % (1 << (T + 1)) == 0
        }
        result += (compound,)
    return result


def ensure_disjoint(sets: tuple[set[int], ...]) -> None:
    """Assert pairwise disjointness."""
    for i, left in enumerate(sets):
        for right in sets[i + 1 :]:
            if left & right:
                raise AssertionError('family census found an overlap')


def main() -> int:
    """Run all bounded direct censuses and mutation controls."""
    parser = argparse.ArgumentParser()
    parser.add_argument(
        '--representative',
        nargs=2,
        action='append',
        metavar=('K', 'T'),
        type=int,
        default=None,
        help='representative common-period census (repeatable)',
    )
    parser.add_argument('--max-layer-depth', type=int, default=12)
    args = parser.parse_args()
    representatives = args.representative or [[1, 7], [2, 8], [4, 10]]
    if args.max_layer_depth < 2:
        parser.error('--max-layer-depth must be at least 2')

    # Independent depth-layer scans.
    layer_checks = 0
    for t in range(1, args.max_layer_depth + 1):
        period = 1 << (t + 4)
        climb = {x for x in range(period) if v2(x + 1) == t}
        desc = {x for x in range(1, period) if v2(x) == t}
        params = {z for z in range(period) if v2(3 * z + 1) == t + 1}
        members = {
            x
            for x in range(period)
            if x % 2 == 0 and v2(3 * (x // 2) + 1) == t + 1
        }
        if len(climb) * (1 << (t + 1)) != period:
            raise AssertionError(f'CLIMB density failed at t={t}')
        if len(desc) * (1 << (t + 1)) != period:
            raise AssertionError(f'DESC density failed at t={t}')
        if len(params) * (1 << (t + 2)) != period:
            raise AssertionError(f'parameter density failed at t={t}')
        if len(members) * (1 << (t + 3)) != period:
            raise AssertionError(f'compound member density failed at t={t}')
        parameter_residues = {z % (1 << (t + 2)) for z in params}
        member_residues = {x % (1 << (t + 3)) for x in members}
        if len(parameter_residues) != 1 or len(member_residues) != 1:
            raise AssertionError(f'layer is not a single class at t={t}')
        if member_residues != {
            (2 * next(iter(parameter_residues))) % (1 << (t + 3))
        }:
            raise AssertionError(f'scaling parameter-to-member failed at t={t}')
        layer_checks += 4

    representative_rows: list[str] = []
    five_at_7: tuple[set[int], ...] | None = None
    five_period = 0
    for K, T in representatives:
        if K < 1 or T < 2:
            parser.error('representative K>=1 and T>=2 required')
        period = 1 << (K + T + 3)
        sets = families(K, T, period)
        ensure_disjoint(sets)
        four_density = Fraction(len(set().union(*sets[:4])), period)
        expected_four = Fraction(2, 1 << T) + Fraction(2, 1 << (K + T))
        if four_density != expected_four:
            raise AssertionError(f'four-family density failed at {(K, T)}')
        if K == 1:
            five_density = Fraction(len(set().union(*sets)), period)
            expected_five = Fraction(3, 1 << T) + Fraction(1, 1 << (T + 2))
            if five_density != expected_five:
                raise AssertionError(f'five-family density failed at {(K, T)}')
            if T == 7:
                if five_density != Fraction(13, 512):
                    raise AssertionError('13/512 boundary failed')
                compound_residues = {x % 512 for x in sets[4]}
                if compound_residues != {170}:
                    raise AssertionError(
                        f'compound boundary residue is {compound_residues}, not 170'
                    )
                five_at_7, five_period = sets, period
        representative_rows.append(f'K={K},T={T},period={period}')

    # Full 36-cell rational sheet, including a second deeper offset.
    rational_cells = 0
    for K in range(1, 13):
        for m in (0, 2, 4):
            t_min = K + m + 6
            for offset in (0, 7):
                T = t_min + offset
                total = Fraction(2, 1 << T) + Fraction(2, 1 << (K + T))
                displayed = Fraction(1, 1 << (T - 1)) + Fraction(
                    1, 1 << (K + T - 1)
                )
                if total != displayed or total <= 0:
                    raise AssertionError(f'closed-form total failed at {(K, m, T)}')
                rational_cells += 1
            d_total = Fraction(1, 1 << t_min) * (
                2 + Fraction(1, 1 << (K - 1))
            )
            if d_total != Fraction(2, 1 << t_min) + Fraction(
                2, 1 << (K + t_min)
            ):
                raise AssertionError(f'd_total failed at {(K, m)}')

    # CRT shares are checked from the actual class residue recovered by the
    # direct-definition census, not from a copied formula.
    crt_checks = 0
    base_sets = families(1, 7, 1 << 13)
    steps = (1 << 7, 1 << 7, 1 << 8, 1 << 8, 1 << 9)
    for member_set, step in zip(base_sets, steps, strict=True):
        base = min(member_set)
        for odd_modulus in (3, 5, 7, 9, 15):
            residues = {
                (base + step * w) % odd_modulus for w in range(odd_modulus)
            }
            if residues != set(range(odd_modulus)):
                raise AssertionError('CRT share failed')
            crt_checks += 1

    # Twin negation on exact compound layers.
    twin_checks = 0
    for t in range(1, args.max_layer_depth + 1):
        modulus = 1 << (t + 3)
        primary = {
            x % modulus
            for x in range(modulus)
            if x % 2 == 0 and v2(3 * (x // 2) + 1) == t + 1
        }
        twin = {
            x % modulus
            for x in range(modulus)
            if x % 2 == 0 and v2(3 * (x // 2) - 1) == t + 1
        }
        if {(-x) % modulus for x in primary} != twin:
            raise AssertionError(f'twin negation failed at t={t}')
        twin_checks += 1

    if five_at_7 is None:
        raise AssertionError('the required K=1,T=7 boundary was not enumerated')
    observed_compound = Fraction(len(five_at_7[4]), five_period)
    wrong_density_detected = observed_compound != Fraction(1, 1 << 8)
    wrong_residue_detected = {x % 512 for x in five_at_7[4]} != {171}
    dropped_family_detected = (
        Fraction(len(set().union(*five_at_7[:4])), five_period)
        != Fraction(13, 512)
    )
    if not (wrong_density_detected and wrong_residue_detected and dropped_family_detected):
        raise AssertionError('one or more ledger mutation controls did not fire')

    print(
        'PASS ledger_attack:',
        f'{layer_checks} direct exact-layer checks;',
        f'{rational_cells} full-grid deep-tail cells;',
        f'{crt_checks} CRT shares;',
        f'{twin_checks} twin layers',
    )
    print('PASS representative censuses:', '; '.join(representative_rows))
    print(
        'PASS boundary K=1,T=7:',
        'compound residue 170 mod 512, compound density 1/512,',
        'five-family density 13/512',
    )
    print(
        'PASS mutation controls:',
        'wrong 1/256 density, residue 171, and dropped compound all detected',
    )
    return 0


if __name__ == '__main__':
    sys.exit(main())
