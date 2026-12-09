#!/usr/bin/env python3
"""Exact evidence for the integrality-floor sufficiency lead.

Checks, all with Python's standard library and exact integers/rationals:

* exhaustive cycle-carry census and cyclic-spread floor through p <= 18;
* repetition-invariant spread ratios and a primitive-necklace census through
  p <= 24, including the explicit attained upper bound 15/37;
* cylinder identity and 2-adic prefix convergence instances;
* the three known 3n-1 twin cycles as exact zero-residue controls;
* integer-power sign decisions, including a truncated-log control;
* planted-mutation audit (delegated to mutation_audit.py).

``--quick`` lowers the base census cap to 14 and the rigidity census cap to 16.
The optional positional OUTPUT_DIR defaults to ``output`` beside this file, so
a verifier can rerun into a temporary path.
"""

from __future__ import annotations

import argparse
import json
import subprocess
import sys
from collections import defaultdict
from collections.abc import Callable, Iterable, Iterator
from fractions import Fraction
from itertools import combinations
from math import comb, gcd
from pathlib import Path
from typing import Any

HERE = Path(__file__).resolve().parent
CHECKS = ('cycle', 'cylinder', 'twin', 'sign', 'rigidity')
TIGHT_RATIO = Fraction(15, 37)


class CheckFailure(AssertionError):
    """A mathematical check failed."""


def require(condition: bool, message: str) -> None:
    """Raise CheckFailure when condition is false."""
    if not condition:
        raise CheckFailure(message)


def bits_of(mask: int, p: int) -> tuple[int, ...]:
    """Return least-significant-bit-first length-p bit tuple of mask."""
    return tuple((mask >> i) & 1 for i in range(p))


def word_text(mask: int, p: int) -> str:
    """Return bitstring rendering of length-p mask."""
    return ''.join(str((mask >> i) & 1) for i in range(p))


def rotate_mask(mask: int, p: int, shift: int) -> int:
    """Left-rotate the time-ordered, least-significant-bit-first word."""
    shift %= p
    full = (1 << p) - 1
    return ((mask >> shift) | ((mask << (p - shift)) & full)) & full


def is_trivial_rotation_power(mask: int, p: int, mutation: str | None = None) -> bool:
    """Return whether mask is a power of the trivial alternating (01)/(10) word."""
    if p % 2:
        return False
    phase_zero = all(((mask >> i) & 1) == (i & 1) for i in range(p))
    phase_one = all(((mask >> i) & 1) == 1 - (i & 1) for i in range(p))
    if mutation == 'zero_one_phase':
        return phase_one
    return phase_zero or phase_one


def carry_direct(mask: int, p: int, mutation: str | None = None) -> tuple[int, int]:
    """L260 carry c_w = sum_{w_i=1} 3^{ones after i} 2^i."""
    bits = bits_of(mask, p)
    k = sum(bits)
    after = k
    c = 0
    last_one = max((i for i, bit in enumerate(bits) if bit), default=-1)
    for i, bit in enumerate(bits):
        if bit:
            after -= 1
            if mutation == 'cycle_drop_terminal' and i == last_one:
                continue
            c += pow(3, after) * pow(2, i)
    return k, c


def carry_recurrence(mask: int, p: int) -> tuple[int, int]:
    """Independent affine-composition recurrence for the same carry."""
    c = 0
    k = 0
    for i in range(p):
        bit = (mask >> i) & 1
        c = pow(3, bit) * c + bit * pow(2, i)
        k += bit
    return k, c


def check_cycle(p_cap: int, mutation: str | None = None) -> dict[str, object]:
    """Run exhaustive cycle-carry census and cyclic-spread floor through p_cap."""
    profile = defaultdict(
        lambda: {
            'words': 0,
            'nontrivial_words': 0,
            'min_nonzero_residue': None,
            'necklaces': 0,
            'min_spread': None,
        }
    )
    total_words = 0
    nontrivial_words = 0
    zero_words = 0
    necklaces = 0
    worst_floor: dict[str, object] | None = None
    carry_agreements = 0
    rotation_identity_checks = 0

    for p in range(1, p_cap + 1):
        carries = [0] * (1 << p)
        ones = [0] * (1 << p)
        eligible = [False] * (1 << p)

        for mask in range(1, 1 << p):
            k, c = carry_direct(mask, p, mutation)
            k2, c2 = carry_recurrence(mask, p)
            require(
                (k, c) == (k2, c2),
                f'carry formulas disagree at p={p}, word={word_text(mask, p)}',
            )
            carries[mask] = c
            ones[mask] = k
            delta = pow(2, p) - pow(3, k)
            if delta <= 0:
                continue
            eligible[mask] = True
            carry_agreements += 1
            total_words += 1
            cell = profile[(p, k)]
            cell['words'] += 1
            residue = c % delta
            trivial = is_trivial_rotation_power(mask, p, mutation)
            require(
                (residue == 0) == trivial,
                'cycle zero classification failed at '
                f'p={p}, k={k}, word={word_text(mask, p)}, delta={delta}, c={c}, r={residue}',
            )
            if residue == 0:
                zero_words += 1
            else:
                nontrivial_words += 1
                cell['nontrivial_words'] += 1
                old = cell['min_nonzero_residue']
                cell['min_nonzero_residue'] = (
                    residue if old is None else min(old, residue)
                )

        for mask in range(1, 1 << p):
            if not eligible[mask]:
                continue
            shifted = rotate_mask(mask, p, 1)
            bit = mask & 1
            k = ones[mask]
            delta = pow(2, p) - pow(3, k)
            rotation_term = (
                -bit * delta if mutation == 'rotation_wrong_sign' else bit * delta
            )
            require(
                2 * carries[shifted] == pow(3, bit) * carries[mask] + rotation_term,
                f'carry rotation identity failed at p={p}, word={word_text(mask, p)}',
            )
            rotation_identity_checks += 1

        seen: set[int] = set()
        for mask in range(1, 1 << p):
            if not eligible[mask] or mask in seen:
                continue
            rotations = {rotate_mask(mask, p, j) for j in range(p)}
            seen.update(rotations)
            # Every rotation has the same profile and criticality.
            k = ones[mask]
            delta = pow(2, p) - pow(3, k)
            residues = [carries[r] % delta for r in rotations]
            trivial = is_trivial_rotation_power(mask, p, mutation)
            require(
                all(r == 0 for r in residues) == trivial,
                f'rotation-invariant zero test failed at p={p}, word={word_text(mask, p)}',
            )
            if trivial:
                continue
            necklaces += 1
            cell = profile[(p, k)]
            cell['necklaces'] += 1
            spread = max(residues) - min(residues)
            rhs = 2 * delta + (2 if mutation == 'floor_raised' else 0)
            margin = 5 * spread - rhs
            require(
                margin >= 0,
                'cyclic-spread floor failed at '
                f'p={p}, k={k}, word={word_text(mask, p)}, delta={delta}, '
                f'min={min(residues)}, max={max(residues)}, spread={spread}, margin={margin}',
            )
            old_spread = cell['min_spread']
            cell['min_spread'] = (
                spread if old_spread is None else min(old_spread, spread)
            )
            item = {
                'p': p,
                'k': k,
                'word': word_text(mask, p),
                'delta': delta,
                'min_residue': min(residues),
                'max_residue': max(residues),
                'spread': spread,
                'floor_margin': margin,
            }
            if worst_floor is None or int(item['floor_margin']) < int(
                worst_floor['floor_margin']
            ):
                worst_floor = item

    rows = []
    for (p, k), cell in sorted(profile.items()):
        rows.append({'p': p, 'k': k, 'delta': pow(2, p) - pow(3, k), **cell})

    require(worst_floor is not None, 'cycle census produced no nontrivial necklace')
    return {
        'period_cap': p_cap,
        'subcritical_nonzero_words': total_words,
        'nontrivial_subcritical_words': nontrivial_words,
        'trivial_rotation_power_words': zero_words,
        'nontrivial_necklaces': necklaces,
        'carry_formula_agreements': carry_agreements,
        'rotation_identity_checks': rotation_identity_checks,
        'floor': '5*(max_rotation_residue-min_rotation_residue) >= 2*delta',
        'worst_floor_cell': worst_floor,
        'profiles': rows,
    }


def rigidity_carry(bits: tuple[int, ...]) -> int:
    """Carry in tuple form, kept independent of the bit-mask census engine."""
    c = 0
    after = 0
    for i in range(len(bits) - 1, -1, -1):
        if bits[i]:
            c += pow(3, after) * pow(2, i)
            after += 1
    return c


def rigidity_residues(bits: tuple[int, ...]) -> tuple[int, list[int]]:
    """Return (delta, rotation carries mod delta) for subcritical word bits."""
    delta = pow(2, len(bits)) - pow(3, sum(bits))
    require(delta > 0, f'rigidity profile is not subcritical: {bits}')
    return delta, [
        rigidity_carry(bits[j:] + bits[:j]) % delta for j in range(len(bits))
    ]


def binary_necklaces(n: int) -> Iterator[tuple[int, ...]]:
    """Generate one lexicographically least representative of each necklace."""
    a = [0] * (n + 1)

    def generate(t: int, period: int) -> Iterator[tuple[int, ...]]:
        if t > n:
            if n % period == 0:
                yield tuple(a[1 : n + 1])
            return
        a[t] = a[t - period]
        yield from generate(t + 1, period)
        for digit in range(a[t - period] + 1, 2):
            a[t] = digit
            yield from generate(t + 1, t)

    yield from generate(1, 1)


def tuple_is_primitive(bits: tuple[int, ...]) -> bool:
    """Return whether bits is not a proper repetition of a shorter block."""
    p = len(bits)
    return not any(p % q == 0 and bits == bits[:q] * (p // q) for q in range(1, p))


def tuple_is_trivial(bits: tuple[int, ...]) -> bool:
    """Return whether bits is a power of (0, 1) or (1, 0)."""
    p = len(bits)
    if p % 2:
        return False
    return all(bit == (i & 1) for i, bit in enumerate(bits)) or all(
        bit == 1 - (i & 1) for i, bit in enumerate(bits)
    )


def mobius(n: int) -> int:
    """The integer Möbius function, by exact trial division."""
    value = 1
    prime = 2
    while prime * prime <= n:
        if n % prime:
            prime += 1
            continue
        n //= prime
        if n % prime == 0:
            return 0
        value = -value
        while n % prime == 0:
            n //= prime
        prime += 1
    return -value if n > 1 else value


def primitive_binary_necklaces_of_weight(p: int, k: int) -> int:
    """Exact aperiodic-necklace count (1/p) sum_{d|gcd(p,k)} mu(d) C(p/d,k/d)."""
    total = 0
    common = gcd(p, k)
    for divisor in range(1, common + 1):
        if common % divisor == 0:
            total += mobius(divisor) * comb(p // divisor, k // divisor)
    require(total % p == 0, f'primitive necklace formula not integral at ({p},{k})')
    return total // p


def check_rigidity(p_cap: int, mutation: str | None = None) -> dict[str, object]:
    """Four exact subchecks: ratio, hunt, k=1 stratum, and circle law."""
    blocks = ('001101', '0011', '001', '0011010101', '00010111011')
    ratio_rows = []
    repetition_checks = 0
    for text in blocks:
        base = tuple(int(ch) for ch in text)
        delta_1, residues_1 = rigidity_residues(base)
        rho_1 = Fraction(max(residues_1) - min(residues_1), delta_1)
        for m in range(1, 7):
            repeated = base * m
            delta_m, residues_m = rigidity_residues(repeated)
            scale_q = Fraction(delta_m, delta_1)
            require(
                scale_q.denominator == 1,
                f'Delta_1 does not divide Delta_m for {text}^{m}',
            )
            scale = int(scale_q)
            if mutation == 'ratio_scale_off_by_one':
                scale += 1
            expected = [scale * residues_1[j % len(base)] for j in range(len(repeated))]
            require(
                residues_m == expected,
                f'repetition residue scaling failed at {text}^{m}',
            )
            require(
                Fraction(max(residues_m) - min(residues_m), delta_m) == rho_1,
                f'spread ratio changed at {text}^{m}',
            )
            repetition_checks += len(repeated)
        ratio_rows.append(
            {'block': text, 'profile': [len(base), sum(base)], 'rho': str(rho_1)}
        )

    tight_row = next(row for row in ratio_rows if row['block'] == '001101')
    require(Fraction(tight_row['rho']) == TIGHT_RATIO, 'tight ratio is not 15/37')
    require(Fraction(2, 5) < TIGHT_RATIO, '2/5 must be below 15/37')
    tight_margins = []
    tight_block = tuple(int(ch) for ch in '001101')
    for m in range(1, 7):
        delta, residues = rigidity_residues(tight_block * m)
        tight_margins.append(5 * (max(residues) - min(residues)) - 2 * delta)
    require(
        tight_margins == [1, 91, 6553, 439075, 28632241, 1846812331],
        f'tight-family margins changed: {tight_margins}',
    )

    exhaustive_repetition_bases = 0
    exhaustive_repetition_coordinates = 0
    for q in range(1, 11):
        for mask in range(1, 1 << q):
            base = bits_of(mask, q)
            if pow(2, q) <= pow(3, sum(base)):
                continue
            delta_1, residues_1 = rigidity_residues(base)
            for m in (2, 3):
                delta_m, residues_m = rigidity_residues(base * m)
                scale_q = Fraction(delta_m, delta_1)
                require(
                    scale_q.denominator == 1,
                    f'exhaustive repetition scale is not integral at p={q}, m={m}',
                )
                scale = int(scale_q)
                require(
                    residues_m == [scale * residues_1[j % q] for j in range(q * m)],
                    f'exhaustive repetition failure at p={q}, word={word_text(mask, q)}, m={m}',
                )
                exhaustive_repetition_coordinates += q * m
            exhaustive_repetition_bases += 1

    primitive_counts: dict[str, int] = {}
    formula_counts: dict[str, int] = {}
    primitive_scanned = 0
    finite_infimum: tuple[Fraction, int, int, str] | None = None
    for p in range(1, p_cap + 1):
        count_p = 0
        seen_p: set[tuple[int, ...]] = set()
        for bits in binary_necklaces(p):
            k = sum(bits)
            if (
                k == 0
                or pow(2, p) <= pow(3, k)
                or tuple_is_trivial(bits)
                or not tuple_is_primitive(bits)
            ):
                continue
            require(
                bits not in seen_p, f'duplicate primitive necklace at p={p}: {bits}'
            )
            require(
                bits == min(bits[j:] + bits[:j] for j in range(p)),
                f'necklace representative is not canonical at p={p}: {bits}',
            )
            seen_p.add(bits)
            delta, residues = rigidity_residues(bits)
            spread = max(residues) - min(residues)
            require(
                5 * spread >= 2 * delta,
                f'KH1 finite-census failure at p={p}, word={"".join(map(str, bits))}',
            )
            require(
                37 * spread >= 15 * delta,
                f'KH1-sharp finite-census failure at p={p}, word={"".join(map(str, bits))}',
            )
            rho = Fraction(spread, delta)
            cell = (rho, p, k, ''.join(map(str, bits)))
            if finite_infimum is None or cell < finite_infimum:
                finite_infimum = cell
            primitive_scanned += 1
            count_p += 1
        expected_p = sum(
            primitive_binary_necklaces_of_weight(p, k)
            for k in range(1, p + 1)
            if pow(2, p) > pow(3, k)
        )
        if p == 2:
            # The unique weight-one primitive necklace is the excluded (10) cycle.
            expected_p -= 1
        require(
            count_p == expected_p,
            f'primitive necklace census incomplete at p={p}: {count_p} != {expected_p}',
        )
        primitive_counts[str(p)] = count_p
        formula_counts[str(p)] = expected_p
    require(finite_infimum is not None, 'rigidity census produced no eligible word')
    require(
        finite_infimum[0] == TIGHT_RATIO,
        f'finite-census infimum is not 15/37: {finite_infimum}',
    )
    if p_cap >= 22:
        require(
            primitive_counts['22'] == 163293,
            f'p=22 primitive count changed: {primitive_counts["22"]}',
        )

    recurrence_checks = 0
    recurrence_cap = min(p_cap, 14)
    for p in range(1, recurrence_cap + 1):
        for mask in range(1, 1 << p):
            bits = bits_of(mask, p)
            k = sum(bits)
            if pow(2, p) <= pow(3, k):
                continue
            delta, direct = rigidity_residues(bits)
            inv_two = pow(2, -1, delta)
            recurrent = [direct[0]]
            for j in range(p - 1):
                recurrent.append(pow(3, bits[j]) * recurrent[-1] * inv_two % delta)
            require(
                recurrent == direct,
                f'two residue engines disagree at p={p}, word={"".join(map(str, bits))}',
            )
            recurrence_checks += p

    stratum_cap = max(p_cap, 24)
    for p in range(3, stratum_cap + 1):
        bits = (1,) + (0,) * (p - 1)
        delta, residues = rigidity_residues(bits)
        require(
            sorted(residues) == [1 << j for j in range(p)],
            f'k=1 residue ladder failed at p={p}',
        )
        spread = max(residues) - min(residues)
        predicted = (1 << (p - 1)) - 1
        if mutation == 'stratum_wrong_spread':
            predicted += 1
        require(spread == predicted, f'k=1 spread identity failed at p={p}')
        require(
            5 * spread - 2 * delta == (1 << (p - 1)) + 1,
            f'k=1 KH1 margin identity failed at p={p}',
        )
        require(
            37 * spread - 15 * delta == 7 * (1 << (p - 1)) + 8,
            f'k=1 KH1-sharp margin identity failed at p={p}',
        )

    circle_cap = min(p_cap, 12)
    metric_delta, metric_residues = rigidity_residues((1, 0, 0))
    metric_points = [Fraction(residue, metric_delta) for residue in metric_residues]
    metric_coordinate_range = max(metric_points) - min(metric_points)
    metric_intrinsic_diameter = max(
        min(abs(x - y), 1 - abs(x - y)) for x in metric_points for y in metric_points
    )
    require(
        metric_delta == 5 and sorted(metric_residues) == [1, 2, 4],
        'circle metric control residues changed',
    )
    require(
        metric_coordinate_range == Fraction(3, 5), 'circle metric control range changed'
    )
    require(
        metric_intrinsic_diameter == Fraction(2, 5),
        'circle metric control diameter changed',
    )
    require(
        metric_intrinsic_diameter < TIGHT_RATIO < metric_coordinate_range,
        'circle metric control no longer separates intrinsic diameter from KH1-sharp',
    )
    circle_words = 0
    circle_congruences = 0
    for p in range(3, circle_cap + 1):
        for mask in range(1, 1 << p):
            bits = bits_of(mask, p)
            k = sum(bits)
            if pow(2, p) <= pow(3, k):
                continue
            delta, residues = rigidity_residues(bits)
            normalized = [Fraction(residue, delta) for residue in residues]
            for j, bit in enumerate(bits):
                factor = 1 if mutation == 'circle_drop_three' else pow(3, bit)
                gap = 2 * normalized[(j + 1) % p] - factor * normalized[j]
                require(
                    gap.denominator == 1,
                    f'circle congruence failed at p={p}, '
                    f'word={"".join(map(str, bits))}, j={j}',
                )
                circle_congruences += 1
            circle_words += 1

    k2_extension = check_k2_extension(mutation, p_cap < 24)

    return {
        'k2_extension': k2_extension,
        'ratio': {
            'blocks': ratio_rows,
            'repetition_residue_checks': repetition_checks,
            'exhaustive_base_period_cap': 10,
            'exhaustive_subcritical_bases': exhaustive_repetition_bases,
            'exhaustive_repetition_coordinates': exhaustive_repetition_coordinates,
            'tight_ratio': str(TIGHT_RATIO),
            'staged_floor': '2/5',
            'gap_to_obstruction_value': str(TIGHT_RATIO - Fraction(2, 5)),
            'tight_family_margins': tight_margins,
            'logical_scope': '15/37 is an attained upper bound; universal KH1-sharp remains open',
        },
        'hunt': {
            'period_cap': p_cap,
            'primitive_nontrivial_subcritical_necklaces': primitive_scanned,
            'primitive_counts_by_period': primitive_counts,
            'formula_counts_by_period': formula_counts,
            'finite_census_infimum': str(finite_infimum[0]),
            'finite_census_infimum_cell': {
                'p': finite_infimum[1],
                'k': finite_infimum[2],
                'word': finite_infimum[3],
            },
            'residue_engine_crosscheck_cap': recurrence_cap,
            'residue_engine_coordinate_checks': recurrence_checks,
        },
        'stratum': {
            'profile': 'k=1',
            'checked_through_p': stratum_cap,
            'KH1_margin': '2^{p-1}+1',
            'KH1_sharp_margin': '7*2^{p-1}+8',
        },
        'circle': {
            'period_cap': circle_cap,
            'words_checked': circle_words,
            'congruences_checked': circle_congruences,
            'law': '2*t_{j+1} = 3^{w_j}*t_j (mod 1)',
            'reading': 'KH1 is a canonical-[0,1) coordinate-range floor, not intrinsic circle diameter',
            'metric_control': {
                'word': '100',
                'delta': metric_delta,
                'residues': sorted(metric_residues),
                'coordinate_range': str(metric_coordinate_range),
                'intrinsic_diameter': str(metric_intrinsic_diameter),
            },
        },
    }


def k2_word_with_gap(p: int, d: int) -> tuple[int, ...]:
    """Return length-p weight-2 word with ones at positions 0 and d."""
    return tuple(1 if i in (0, d) else 0 for i in range(p))


def k2_closed_form_residues(p: int, d: int, mutation: str | None) -> list[int]:
    """Return closed-form sorted residues for the k=2 stratum cell (p, d)."""
    delta = 2**p - 9
    e = p - d
    scale = 2 if mutation == 'closed_form_wrong_scale' else 1
    if d == 1:
        out = [scale * 5 * 2**a for a in range(p - 2)]
        out += [2 ** (p - 2) + 9, 2 ** (p - 1) + 3]
    else:
        out = [2**a * (3 + 2**d) for a in range(e)]
        out += [2**a * (3 + 2**e) for a in range(d)]
    return sorted(x % delta for x in out)


def k2_predicted_spread(p: int, d: int, mutation: str | None) -> int:
    """Return closed-form spread for k=2 stratum cell (p, d)."""
    if d == 1:
        return 5 * 2 ** (p - 3) - 5
    e = p - d
    constant = 0 if mutation == 'case2_spread_drop_three' else 3
    return 2 ** (p - 1) + 3 * 2 ** (e - 1) - 2**d - constant


def k2_predicted_margins(p: int, d: int, mutation: str | None) -> tuple[int, int]:
    """Return closed-form (KH1, KH1-sharp) margins for k=2 cell (p, d)."""
    e = p - d
    if d == 1:
        constant = 6 if mutation == 'case1_margin_off_by_one' else 7
        return 9 * 2 ** (p - 3) - constant, 65 * 2 ** (p - 3) - 50
    return (
        2 ** (p - 1) + 15 * 2 ** (e - 1) - 5 * 2**d + 3,
        7 * 2 ** (p - 1) + 111 * 2 ** (e - 1) - 37 * 2**d + 24,
    )


def check_k2_stratum(pmax: int, mutation: str | None) -> dict[str, object]:
    """Verify the k=2 stratum closed forms and floors through pmax."""
    closed = finite = 0
    worst_kh1 = worst_sharp = None
    worst_rho = None
    for p in range(4, pmax + 1):
        for d in range(1, p // 2 + 1):
            bits = k2_word_with_gap(p, d)
            if tuple_is_trivial(bits):
                continue
            delta, rs = rigidity_residues(bits)
            spr = max(rs) - min(rs)
            kh1, sharp = 5 * spr - 2 * delta, 37 * spr - 15 * delta
            require(kh1 > 0 and sharp > 0, f'k=2 floor failed at p={p}, d={d}')
            rho = Fraction(spr, delta)
            worst_rho = rho if worst_rho is None else min(worst_rho, rho)
            cell1, cell2 = (kh1, p, d), (sharp, p, d)
            worst_kh1 = cell1 if worst_kh1 is None else min(worst_kh1, cell1)
            worst_sharp = cell2 if worst_sharp is None else min(worst_sharp, cell2)
            e = p - d
            covered = (d == 1 and p >= 5) or (d >= 2 and e >= 5)
            if covered:
                closed += 1
                require(
                    sorted(rs) == k2_closed_form_residues(p, d, mutation),
                    f'k=2 residue form failed at p={p}, d={d}',
                )
                require(
                    spr == k2_predicted_spread(p, d, mutation),
                    f'k=2 spread form failed at p={p}, d={d}',
                )
                require(
                    (kh1, sharp) == k2_predicted_margins(p, d, mutation),
                    f'k=2 margins failed at p={p}, d={d}',
                )
            else:
                finite += 1
    require(worst_rho == Fraction(3, 7), f'k=2 minimum changed: {worst_rho}')
    return {
        'period_cap': pmax,
        'closed_form_cells': closed,
        'finite_exception_cells': finite,
        'min_KH1_margin': worst_kh1,
        'min_KH1_sharp_margin': worst_sharp,
        'min_rho': str(worst_rho),
    }


def check_k2_finite_complement() -> dict[str, object]:
    """Verify the six finite exception cells outside the k=2 closed-form regime."""
    cells = [
        (p, d)
        for p in range(4, 40)
        for d in range(1, p // 2 + 1)
        if not tuple_is_trivial(k2_word_with_gap(p, d))
        and not ((d == 1 and p >= 5) or (d >= 2 and p - d >= 5))
    ]
    require(
        cells == [(4, 1), (5, 2), (6, 2), (6, 3), (7, 3), (8, 4)],
        f'k=2 finite complement changed: {cells}',
    )
    return {'cells': cells, 'max_period': 8}


def check_k2_window_dichotomy(pmax: int, mutation: str | None) -> dict[str, object]:
    """Verify the zero-step window dichotomy exhaustively through pmax."""
    checked = branch_a = branch_b = 0
    least = None
    for p in range(2, pmax + 1):
        for k in range(1, p):
            if 2**p <= 3**k:
                continue
            for ones in combinations(range(p), k):
                bits = tuple(1 if i in ones else 0 for i in range(p))
                if tuple_is_trivial(bits):
                    continue
                delta, rs = rigidity_residues(bits)
                m, spread = min(rs), max(rs) - min(rs)
                bound = min(Fraction(m), Fraction(delta - m, 2))
                require(spread >= bound, f'window dichotomy failed at {bits}')
                checked += 1
                for j, bit in enumerate(bits):
                    if bit:
                        continue
                    if rs[j] == 2 * rs[(j + 1) % p]:
                        branch_a += 1
                    elif (
                        rs[j] == 2 * rs[(j + 1) % p] - delta
                        and mutation != 'dichotomy_drop_branch_b'
                    ):
                        branch_b += 1
                    else:
                        raise CheckFailure(
                            f'zero-step dichotomy failed at {bits}, j={j}'
                        )
                slack = Fraction(spread, delta) - Fraction(bound, delta)
                least = slack if least is None else min(least, slack)
    return {
        'period_cap': pmax,
        'words': checked,
        'branch_A': branch_a,
        'branch_B': branch_b,
        'least_normalized_slack': str(least),
    }


def k2_extremal_word(k: int) -> tuple[int, ...]:
    """Return the length-2k extremal word 11(01)^(k-2)00."""
    return (1, 1, *([0, 1] * (k - 2)), 0, 0)


def check_k2_extremal_family(kmax: int, mutation: str | None) -> dict[str, object]:
    """Verify closed-form residues and sharpness for the extremal family."""
    rows = []
    for k in range(2, kmax + 1):
        bits = k2_extremal_word(k)
        delta, rs = rigidity_residues(bits)
        predicted = [2 ** (2 * k - 1) - 3 ** (k - 1), 2 ** (2 * k - 2)]
        for t in range(k - 2):
            predicted += [
                2 ** (2 * k - 3 - 2 * t) * 3 ** (t + 1),
                2 ** (2 * k - 4 - 2 * t) * 3 ** (t + 1),
            ]
        predicted += [2 * 3 ** (k - 1), 3 ** (k - 1)]
        if mutation == 'family_min_wrong_power':
            predicted[-1] = 3**k
        require(sorted(rs) == sorted(predicted), f'extremal residues failed at k={k}')
        spr = max(rs) - min(rs)
        sharp = 37 * spr - 15 * delta
        require(
            sharp >= 0 and ((sharp == 0) == (k == 3)),
            f'extremal sharpness failed at k={k}',
        )
        rows.append((k, str(Fraction(spr, delta)), sharp))
    return {
        'kmax': kmax,
        'equality_cell': 'k=3 only',
        'first': rows[:4],
        'last': rows[-1],
    }


def check_k2_stratified_probe(quick: bool) -> dict[str, object]:
    """Verify stratified anchored one-position sets for k=3,4,5."""
    specs = (
        (3, 20 if quick else 60, 1135 if quick else 34215, Fraction(15, 37), '110100'),
        (
            4,
            16 if quick else 40,
            1804 if quick else 91374,
            Fraction(74, 175),
            '11010100',
        ),
        (
            5,
            14 if quick else 30,
            1980 if quick else 142484,
            Fraction(350, 781),
            '1101010100',
        ),
    )
    rows = []
    for k, pmax, expected_count, expected_rho, expected_word in specs:
        count = 0
        best = None
        for p in range(k + 1, pmax + 1):
            if 2**p <= 3**k:
                continue
            for rest in combinations(range(1, p), k - 1):
                ones = (0, *rest)
                bits = tuple(1 if i in ones else 0 for i in range(p))
                if tuple_is_trivial(bits):
                    continue
                delta, rs = rigidity_residues(bits)
                spr = max(rs) - min(rs)
                require(
                    5 * spr >= 2 * delta and 37 * spr >= 15 * delta,
                    f'stratified floor failed at k={k}, p={p}, positions={rest}',
                )
                cell = (Fraction(spr, delta), p, ''.join(map(str, bits)))
                best = cell if best is None else min(best, cell)
                count += 1
        require(count == expected_count, f'stratified count changed at k={k}: {count}')
        expected_bits = tuple(map(int, expected_word))
        expected_delta, expected_rs = rigidity_residues(expected_bits)
        expected_value = Fraction(max(expected_rs) - min(expected_rs), expected_delta)
        require(
            best is not None and best[0] == expected_rho and best[1] == 2 * k,
            f'stratified minimum changed at k={k}: {best}',
        )
        require(
            expected_value == expected_rho,
            f'named stratified minimizer changed at k={k}: {expected_value}',
        )
        rows.append(
            {
                'k': k,
                'period_cap': pmax,
                'anchored_sets': count,
                'least_rho': str(best[0]),
                'named_minimizer': expected_word,
                'lexicographically_first_minimizer': best[2],
            }
        )
    return {
        'rows': rows,
        'scope': 'finite anchored one-position sets, not quotient classes',
    }


def check_k2_extension(mutation: str | None, quick: bool) -> dict[str, object]:
    """Run all five k=2 extension subchecks."""
    return {
        'stratum': check_k2_stratum(24 if quick else 60, mutation),
        'finite_complement': check_k2_finite_complement(),
        'window_dichotomy': check_k2_window_dichotomy(12 if quick else 14, mutation),
        'extremal_family': check_k2_extremal_family(10 if quick else 40, mutation),
        'stratified_probe': check_k2_stratified_probe(quick),
    }


def cylinder_carry(bits: Iterable[int], mutation: str | None = None) -> tuple[int, int]:
    """Return (ones_count, carry) for a binary parity word."""
    c = 0
    o = 0
    for i, bit in enumerate(bits):
        require(bit in (0, 1), f'nonbinary letter {bit}')
        add_power = i + 1 if mutation == 'cylinder_shift_carry' else i
        c = pow(3, bit) * c + bit * pow(2, add_power)
        o += bit
    return o, c


def shortcut_step(n: int, sign: int = 1) -> int:
    """Return one signed shortcut Collatz step (3n + sign)/2 or n/2."""
    return n // 2 if n % 2 == 0 else (3 * n + sign) // 2


def prefix_residue(bits: tuple[int, ...], mutation: str | None = None) -> int:
    """Return the unique 2-adic cylinder residue mod 2^len(bits)."""
    n = len(bits)
    if n == 0:
        return 0
    o, c = cylinder_carry(bits, mutation)
    modulus = pow(2, n)
    inv = pow(pow(3, o), -1, modulus)
    sign = 1 if mutation == 'nu_wrong_sign' else -1
    return (sign * c * inv) % modulus


def simulate_prefix(
    seed: int, length: int, sign: int = 1
) -> tuple[tuple[int, ...], int]:
    """Simulate length signed shortcut steps from seed and return (bits, end)."""
    x = seed
    bits = []
    for _ in range(length):
        bits.append(x & 1)
        x = shortcut_step(x, sign)
    return tuple(bits), x


def check_cylinder(mutation: str | None = None) -> dict[str, object]:
    """Verify cylinder identity, 2-adic prefix compatibility, and DIV* squeeze."""
    seeds = (1, 2, 3, 5, 7, 27, 97, pow(2, 40) + 12345)
    actual_prefix_checks = 0
    compatibility_checks = 0
    inequality_checks = 0
    terminals = []

    for seed in seeds:
        bits, terminal = simulate_prefix(seed, 64)
        x = seed
        prior_r = 0
        for n in range(1, 65):
            x = shortcut_step(x)
            prefix = bits[:n]
            o, c = cylinder_carry(prefix, mutation)
            rhs = pow(3, o) * seed
            if mutation != 'cylinder_drop_identity_carry':
                rhs += c
            require(
                pow(2, n) * x == rhs, f'cylinder identity failed for seed={seed}, N={n}'
            )
            r = prefix_residue(prefix, mutation)
            require(
                r == seed % pow(2, n), f'nu prefix failed for seed={seed}, N={n}: {r}'
            )
            if n > 1:
                require(
                    r % pow(2, n - 1) == prior_r,
                    f'nu compatibility failed at seed={seed}, N={n}',
                )
                compatibility_checks += 1
            prior_r = r
            s = Fraction(c, pow(3, o))
            p_scale = Fraction(pow(3, o), pow(2, n))
            require(
                Fraction(x, 1) == p_scale * (seed + s),
                f'P,S identity failed at seed={seed}, N={n}',
            )
            lower = p_scale * (1 + s)
            upper = seed * lower
            require(lower <= x <= upper, f'DIV* squeeze failed at seed={seed}, N={n}')
            actual_prefix_checks += 1
            inequality_checks += 1
        terminals.append({'seed': seed, 'x_64': terminal, 'ones_64': sum(bits)})

    # Arbitrary cylinder words: construct a positive representative of the
    # exact prefix residue, then verify that it realizes the word.
    words = [
        tuple((i % 2) for i in range(48)),
        tuple(1 if i % 3 in (0, 1) else 0 for i in range(51)),
        tuple(((17 * i + 11) ^ (i * i + 3)) & 1 for i in range(53)),
    ]
    arbitrary_checks = 0
    for word in words:
        for n in range(1, len(word) + 1):
            prefix = word[:n]
            r = prefix_residue(prefix, mutation)
            seed = r + pow(2, n)
            realized, x = simulate_prefix(seed, n)
            require(realized == prefix, f'constructed cylinder misses word at N={n}')
            o, c = cylinder_carry(prefix, mutation)
            require(
                pow(2, n) * x == pow(3, o) * seed + c,
                f'constructed cylinder identity failed at N={n}',
            )
            if n > 1:
                r_prev = prefix_residue(prefix[:-1], mutation)
                require(
                    r % pow(2, n - 1) == r_prev,
                    f'arbitrary nu compatibility failed at N={n}',
                )
                compatibility_checks += 1
            arbitrary_checks += 1

    return {
        'actual_seed_prefix_checks': actual_prefix_checks,
        'arbitrary_word_prefix_checks': arbitrary_checks,
        'nu_compatibility_checks': compatibility_checks,
        'divstar_squeeze_checks': inequality_checks,
        'terminal_samples': terminals,
        'identity': '2^N*x_N = 3^O_N*n + C_N',
        'nu_prefix': '-C_N*(3^O_N)^(-1) mod 2^N',
    }


def check_twin(mutation: str | None = None) -> dict[str, object]:
    """Verify the three known 3n-1 twin cycles as exact zero-residue controls."""
    cycles = (
        (1,),
        (5, 7, 10),
        (17, 25, 37, 55, 82, 41, 61, 91, 136, 68, 34),
    )
    rows = []
    rotation_checks = 0
    for cycle in cycles:
        p = len(cycle)
        for j in range(p):
            states = cycle[j:] + cycle[:j]
            bits = tuple(x & 1 for x in states)
            k = sum(bits)
            o, c = cylinder_carry(bits)
            require(o == k, 'twin ones count mismatch')
            delta = (
                pow(2, p) - pow(3, k)
                if mutation == 'twin_wrong_denominator'
                else pow(3, k) - pow(2, p)
            )
            require(delta > 0, f'twin conductor not positive for cycle {cycle}')
            require(
                c == delta * states[0], f'twin residue not zero for start {states[0]}'
            )
            sign = 1 if mutation == 'twin_plus_map' else -1
            x = states[0]
            seen = []
            for _ in range(p):
                seen.append(x)
                x = shortcut_step(x, sign)
            require(
                tuple(seen) == states and x == states[0],
                f'signed twin simulation failed at {states[0]}',
            )
            rotation_checks += 1
        first_bits = tuple(x & 1 for x in cycle)
        _, first_c = cylinder_carry(first_bits)
        d = pow(3, sum(first_bits)) - pow(2, p)
        rows.append(
            {
                'cycle': list(cycle),
                'p': p,
                'k': sum(first_bits),
                'conductor': d,
                'carry_at_first': first_c,
                'residue': first_c % d,
            }
        )
    return {'cycles': rows, 'rotation_checks': rotation_checks}


def exact_supercritical(p: int, k: int, mutation: str | None = None) -> bool:
    """Decide 3^k > 2^p by exact integer power comparison."""
    if mutation == 'sign_truncated_decider':
        # Deliberately invalid: log2(3) truncated down to 1.5849.
        return 15849 * k > 10000 * p
    return pow(3, k) > pow(2, p)


def check_sign(mutation: str | None = None) -> dict[str, object]:
    """Verify integer-power sign decisions and truncated-log separation control."""
    expected = (
        (2, 1, False),
        (3, 2, True),
        (8, 5, False),
        (19, 12, True),
        (84, 53, True),
        (485, 306, False),
        (1054, 665, True),
    )
    rows = []
    for p, k, want_super in expected:
        got = exact_supercritical(p, k, mutation)
        require(got == want_super, f'corner sign wrong at (p,k)=({p},{k})')
        denominator = pow(2, p) - pow(3, k)
        require(denominator != 0, f'critical equality at ({p},{k})')
        # Any word of this profile has c_w > 0.  Hence the two signed fixed
        # point numerators have signs + and -, and the denominator decides.
        plus_sign = 1 if denominator > 0 else -1
        minus_sign = -plus_sign
        require(
            (plus_sign > 0) == (not want_super),
            'plus-sign fixed point routed to wrong side',
        )
        require(
            (minus_sign > 0) == want_super,
            'minus-sign fixed point routed to wrong side',
        )
        rows.append(
            {
                'p': p,
                'k': k,
                'relation': '3^k > 2^p' if want_super else '3^k < 2^p',
                'plus_fixed_point_sign': plus_sign,
                'minus_fixed_point_sign': minus_sign,
            }
        )

    # Required control: this truncated constant gives the wrong answer at a
    # certified corner.  Both comparisons are exact integer comparisons.
    exact = pow(3, 665) > pow(2, 1054)
    truncated = 15849 * 665 > 10000 * 1054
    require(
        exact and not truncated, 'truncated-log control did not separate at (1054,665)'
    )
    return {
        'corner_rows': rows,
        'truncated_constant_control': {
            'constant': '15849/10000 (display/control only)',
            'cell': [1054, 665],
            'exact_integer_power_decision': '3^665 > 2^1054',
            'truncated_rational_decision': '15849*665 < 10000*1054',
            'decisions_disagree': True,
        },
    }


def render_report(results: dict[str, Any]) -> str:
    """Render the Markdown summary report from computed check results."""
    lines = [
        '# Exact evidence report',
        '',
        'All decisions below were recomputed by `main.py`; stored output has no evidentiary weight.',
        '',
    ]
    for name in CHECKS:
        if name not in results:
            continue
        lines.append(f'## {name}')
        lines.append('')
        r = results[name]
        if not isinstance(r, dict):
            raise TypeError(
                f'expected dict for section {name!r}, got {type(r).__name__}'
            )
        if name == 'cycle':
            lines.extend(
                [
                    f'- period cap: `{r["period_cap"]}`',
                    f'- subcritical nonzero words: `{r["subcritical_nonzero_words"]}`',
                    f'- nontrivial subcritical words: `{r["nontrivial_subcritical_words"]}`',
                    f'- trivial rotation-power words: `{r["trivial_rotation_power_words"]}`',
                    f'- nontrivial necklaces: `{r["nontrivial_necklaces"]}`',
                    f'- floor: `{r["floor"]}`',
                    f'- worst floor cell: `{json.dumps(r["worst_floor_cell"], sort_keys=True)}`',
                ]
            )
            lines.append(
                f'- carry rotation identity checks: {r["rotation_identity_checks"]}'
            )
        elif name == 'cylinder':
            lines.extend(
                [
                    f'- actual-seed prefix checks: `{r["actual_seed_prefix_checks"]}`',
                    f'- arbitrary-word prefix checks: `{r["arbitrary_word_prefix_checks"]}`',
                    f'- prefix compatibility checks: `{r["nu_compatibility_checks"]}`',
                    f'- DIV* squeeze checks: `{r["divstar_squeeze_checks"]}`',
                ]
            )
        elif name == 'twin':
            lines.append(f'- signed-cycle rotation checks: `{r["rotation_checks"]}`')
            for row in r['cycles']:
                lines.append(f'- `{json.dumps(row, sort_keys=True)}`')
        elif name == 'sign':
            lines.append(f'- exact corner cells: `{len(r["corner_rows"])}`')
            lines.append(
                f'- truncated control: '
                f'`{json.dumps(r["truncated_constant_control"], sort_keys=True)}`'
            )
        elif name == 'rigidity':
            ratio = r['ratio']
            hunt = r['hunt']
            stratum = r['stratum']
            circle = r['circle']
            lines.extend(
                [
                    f'- repetition residue checks: `{ratio["repetition_residue_checks"]}`',
                    f'- exhaustive repetition bases through p=10: `{ratio["exhaustive_subcritical_bases"]}`',
                    f'- exhaustive repetition coordinates: `{ratio["exhaustive_repetition_coordinates"]}`',
                    f'- attained upper bound: `{ratio["tight_ratio"]}`; gap above staged floor: `{ratio["gap_to_obstruction_value"]}`',
                    f'- logical scope: `{ratio["logical_scope"]}`',
                    f'- primitive census cap: `{hunt["period_cap"]}`',
                    f'- primitive necklaces scanned: `{hunt["primitive_nontrivial_subcritical_necklaces"]}`',
                    '- enumeration completeness: canonical unique representatives; per-period counts match the exact Mobius/binomial formula',
                    f'- finite-census infimum: `{hunt["finite_census_infimum"]}` at `{json.dumps(hunt["finite_census_infimum_cell"], sort_keys=True)}`',
                    f'- residue-engine crosscheck cap: `{hunt["residue_engine_crosscheck_cap"]}`',
                    f'- k=1 stratum checked through p: `{stratum["checked_through_p"]}`',
                    f'- circle-coordinate words checked: `{circle["words_checked"]}`',
                    f'- circle law: `{circle["law"]}`',
                    f'- circle metric control: `{json.dumps(circle["metric_control"], sort_keys=True)}`',
                ]
            )
        lines.append('')
    return '\n'.join(lines)


def parse_args() -> argparse.Namespace:
    """Parse CLI arguments for the integrality-floor sufficiency driver."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('output_dir', nargs='?', type=Path, default=HERE / 'output')
    parser.add_argument(
        '--quick', action='store_true', help='use period cap 14 instead of 18'
    )
    parser.add_argument('--only', choices=CHECKS)
    parser.add_argument(
        '--mutation',
        choices=(
            'cycle_drop_terminal',
            'zero_one_phase',
            'rotation_wrong_sign',
            'floor_raised',
            'cylinder_shift_carry',
            'cylinder_drop_identity_carry',
            'nu_wrong_sign',
            'twin_plus_map',
            'twin_wrong_denominator',
            'sign_truncated_decider',
            'ratio_scale_off_by_one',
            'stratum_wrong_spread',
            'circle_drop_three',
            'case1_margin_off_by_one',
            'case2_spread_drop_three',
            'closed_form_wrong_scale',
            'dichotomy_drop_branch_b',
            'family_min_wrong_power',
        ),
    )
    parser.add_argument('--skip-mutations', action='store_true', help=argparse.SUPPRESS)
    return parser.parse_args()


def main() -> int:
    """Run all selected integrality-floor sufficiency checks and mutation audit."""
    args = parse_args()
    args.output_dir.mkdir(parents=True, exist_ok=True)
    selected = (args.only,) if args.only else CHECKS
    p_cap = 14 if args.quick else 18
    rigidity_p_cap = 16 if args.quick else 24
    runners: dict[str, Callable[[], dict[str, object]]] = {
        'cycle': lambda: check_cycle(p_cap, args.mutation),
        'cylinder': lambda: check_cylinder(args.mutation),
        'twin': lambda: check_twin(args.mutation),
        'sign': lambda: check_sign(args.mutation),
        'rigidity': lambda: check_rigidity(rigidity_p_cap, args.mutation),
    }
    results: dict[str, object] = {
        'arithmetic': 'exact Python integers and fractions; no floating-point decisions',
        'scope': {
            'quick': args.quick,
            'base_cycle_period_cap': p_cap,
            'rigidity_period_cap': rigidity_p_cap,
        },
    }
    try:
        for name in selected:
            results[name] = runners[name]()
            print(f'PASS {name}')
    except CheckFailure as exc:
        print(f'FAIL {selected}: {exc}')
        return 1

    (args.output_dir / 'results.json').write_text(
        json.dumps(results, indent=2, sort_keys=True) + '\n', encoding='utf-8'
    )
    (args.output_dir / 'report.md').write_text(render_report(results), encoding='utf-8')

    if args.mutation is None and not args.only and not args.skip_mutations:
        audit_cmd = [
            sys.executable,
            str(HERE / 'mutation_audit.py'),
            str(args.output_dir / 'mutation_audit.json'),
        ]
        if args.quick:
            audit_cmd.append('--quick')
        proc = subprocess.run(  # noqa: S603 -- local mutation audit script, no shell
            audit_cmd, text=True, capture_output=True, check=False
        )
        if proc.returncode != 0:
            print(proc.stdout, end='')
            print(proc.stderr, end='', file=sys.stderr)
            print('FAIL mutation_audit')
            return proc.returncode
        print(proc.stdout, end='')
        print('PASS mutation_audit')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
