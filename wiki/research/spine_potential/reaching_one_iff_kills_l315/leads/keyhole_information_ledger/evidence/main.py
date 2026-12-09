#!/usr/bin/env python3
"""Exact evidence for the 61.3 keyhole-information-ledger attack.

The driver is stdlib-only.  It verifies the surviving counting/coherence laws,
records exact counterexamples to the posed L1/L2/L3/L5 overclaims, classifies
the all-threshold and one-threshold fibers exhaustively at (8,5) and (19,12),
samples the algebraic laws at (65,41) and (84,53), and runs the finite
Zone-II anchor-membership certificate through (149,94).

Default output is the ``output`` directory beside this file.  Pass
``--output-dir`` to keep a verifier's rerun separate.
"""

from __future__ import annotations

import argparse
import json
import math
import sys
from collections import Counter
from collections.abc import Callable
from pathlib import Path
from typing import Any

STANDARD_RUNGS = ((8, 5), (19, 12), (65, 41), (84, 53))
TRANSPORT_SPINE = (
    (3, 2),
    (5, 3),
    (8, 5),
    (19, 12),
    (27, 17),
    (46, 29),
    (65, 41),
    (84, 53),
    (149, 94),
)

# Exact order pins are checked from scratch by a^P=1 and prime-divisor
# minimality.  No floating-point logarithm is used.
ORDER_PINS = {
    (8, 5): (12, {2: 2, 3: 1}),
    (19, 12): (1_705, {5: 1, 11: 1, 31: 1}),
    (65, 41): (
        3_433_941_554_912_820,
        {2: 2, 3: 2, 5: 1, 7: 3, 23: 1, 37: 1, 953: 1, 68_581: 1},
    ),
    (84, 53): (
        1_146_192_361_748_037_144_810,
        {2: 1, 3: 2, 5: 1, 137: 1, 233: 1, 379: 1, 439: 1, 2_397_920_509: 1},
    ),
}

CONDUCTOR_FACTORS = {
    (8, 5): {13: 1},
    (19, 12): {23: 1, 311: 1},
    (65, 41): {19: 1, 29: 1, 17_021: 1, 44_835_377_399: 1},
    (84, 53): {11: 1, 467: 1, 11_979_433: 1, 657_030_219_467: 1},
}

EXPECTED_LABELS_8 = 2
EXPECTED_LABELS_19 = 9
EXPECTED_CROSS_MAX = 115_461
EXPECTED_CROSS_MIN = 20
EXPECTED_AMBIGUOUS_STREAMS_8 = 13
EXPECTED_AMBIGUOUS_STREAMS_19 = 2_020
EXPECTED_SINGLE_SIGNATURES_19 = 67
EXPECTED_LIFT_R1_8 = 198
EXPECTED_MINUS_ONE = {
    (8, 5): True,
    (19, 12): False,
    (65, 41): False,
    (84, 53): False,
}
DEEP_WITNESS = {5: 7, 6: 7, 7: 7, 8: 11}

CHECK_RESULTS: list[dict[str, Any]] = []


class CheckFailure(AssertionError):
    """Named verification failure raised by ``require``."""


def require(name: str, condition: bool, detail: Any) -> None:
    """Assert ``condition`` and record the check result."""
    if not condition:
        print(f'{name}: FAIL: {detail}')
        raise CheckFailure(name)
    CHECK_RESULTS.append({'check': name, 'detail': detail})
    print(f'{name}: PASS')


def conductor(a: int, k: int) -> int:
    """Return the exact rung conductor ``|2^a - 3^k|``."""
    return abs((1 << a) - 3**k)


def epsilon(a: int, k: int) -> int:
    """Return the sign of ``2^a - 3^k``."""
    return 1 if (1 << a) > 3**k else -1


def ceil_log2(n: int) -> int:
    """Return ``ceil(log2(n))`` for positive integer ``n``."""
    if n < 1:
        raise AssertionError(f'ceil_log2 requires n >= 1, got {n}')
    return (n - 1).bit_length()


def inv(a: int, m: int) -> int:
    """Return the modular inverse of ``a`` modulo ``m``."""
    return pow(a, -1, m)


def word_from_residue(residue: int, length: int) -> tuple[int, ...]:
    """First ``length`` shortcut parities of a residue modulo 2^length."""
    x = residue
    out: list[int] = []
    for _ in range(length):
        bit = x & 1
        out.append(bit)
        x = (3 * x + 1) // 2 if bit else x // 2
    return tuple(out)


def cylinder(word: tuple[int, ...]) -> tuple[int, int]:
    """Return (O_N,C_N), retaining the +1 sign-site as +bit*2^N."""
    carry = 0
    ones = 0
    for n, bit in enumerate(word):
        carry = (3**bit) * carry + bit * (1 << n)
        ones += bit
    return ones, carry


def cylinder_residue(word: tuple[int, ...]) -> int:
    """Return the realizing residue modulo ``2^len(word)``."""
    a = len(word)
    ones, carry = cylinder(word)
    return (-carry * pow(3, -ones, 1 << a)) % (1 << a)


def canonical_x(residue: int, a: int, d: int) -> int:
    """Return ``residue * d mod 2^a``."""
    return (residue * d) % (1 << a)


def x_to_residue(x: int, a: int, d: int) -> int:
    """Invert ``canonical_x`` modulo ``2^a``."""
    return (x * inv(d, 1 << a)) % (1 << a)


def lift_weight(r: int, a: int, d: int) -> int:
    """Return the number of lifts in ``[0, 2^a)`` congruent to ``r mod d``."""
    q, s = divmod(1 << a, d)
    return q + int(r < s)


def orbit_from(r: int, d: int) -> tuple[int, ...]:
    """Return the ``<2>``-orbit of ``r`` modulo ``d``."""
    vals: list[int] = []
    seen: set[int] = set()
    x = r % d
    while x not in seen:
        seen.add(x)
        vals.append(x)
        x = 2 * x % d
    if x != r % d:
        raise AssertionError(f'orbit did not close at start residue {r % d}')
    return tuple(vals)


def label_partition(
    d: int,
) -> tuple[
    dict[int, tuple[int, int]], dict[int, int], dict[tuple[int, int], dict[str, Any]]
]:
    """Partition Z/D into <2>-orbits.

    A label is ``(g,key)``, where g=gcd(r,D) and key is the least canonical
    representative of the orbit.  Position is the exponent from key.
    """
    label_of: dict[int, tuple[int, int]] = {}
    position_of: dict[int, int] = {}
    info: dict[tuple[int, int], dict[str, Any]] = {}
    for r in range(d):
        if r in label_of:
            continue
        raw = orbit_from(r, d)
        key = min(raw)
        ordered = orbit_from(key, d)
        g = math.gcd(key, d)
        label = (g, key)
        for pos, y in enumerate(ordered):
            label_of[y] = label
            position_of[y] = pos
        q = d // g
        info[label] = {
            'gcd': g,
            'quotient': q,
            'key': key,
            'orbit_size': len(ordered),
            'residues': list(ordered),
        }
    if len(label_of) != d:
        raise AssertionError(f'label partition covered {len(label_of)} of {d}')
    return label_of, position_of, info


def label_name(label: tuple[int, int]) -> str:
    """Format a ``(gcd, key)`` orbit label as ``g<gcd>:k<key>``."""
    return f'g{label[0]}:k{label[1]}'


def state_stream(x: int, d: int, lo: int, hi: int) -> tuple[int, ...]:
    """Return modular states ``-x * 2^-t mod d`` for ``t in [lo, hi)``."""
    y = (-x * pow(2, -lo, d)) % d
    half = inv(2, d)
    out: list[int] = []
    for _ in range(lo, hi):
        out.append(y)
        y = y * half % d
    return tuple(out)


def digit_window_from_x(
    x: int,
    a: int,
    d: int,
    lo: int,
    hi: int,
) -> tuple[int, ...]:
    """Return bits ``[lo, hi)`` of the residue corresponding to ``x``."""
    r = x_to_residue(x, a, d)
    return tuple((r >> t) & 1 for t in range(lo, hi))


def serialize_bits(bits: tuple[int, ...]) -> str:
    """Serialize a bit tuple as a binary string."""
    return ''.join(str(x) for x in bits)


def is_prime_64(n: int) -> bool:
    """Return whether ``n < 2^64`` is prime via deterministic Miller-Rabin."""
    if n < 2:
        return False
    small = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37)
    for p in small:
        if n % p == 0:
            return n == p
    d = n - 1
    s = 0
    while d % 2 == 0:
        d //= 2
        s += 1
    # Deterministic for n < 2^64.
    for a in (2, 325, 9_375, 28_178, 450_775, 9_780_504, 1_795_265_022):
        if a % n == 0:
            continue
        x = pow(a, d, n)
        if x in (1, n - 1):
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def check_prefix_bijection(data: dict[str, Any]) -> None:
    """Verify the exhaustive prefix-to-cylinder bijection at A=8 and A=19."""
    rows = {}
    for a in (8, 19):
        mismatches = 0
        image: set[int] = set()
        for r in range(1 << a):
            word = word_from_residue(r, a)
            rr = cylinder_residue(word)
            image.add(rr)
            mismatches += rr != r
        rows[str(a)] = {
            'domain': 1 << a,
            'image': len(image),
            'mismatches': mismatches,
        }
    require(
        'CHK-PREFIX-BIJECTION',
        all(
            row['image'] == row['domain'] and row['mismatches'] == 0
            for row in rows.values()
        ),
        rows,
    )
    data['prefix_bijection'] = rows


def bare_label_table(a: int, k: int) -> dict[str, Any]:
    """Compute and cross-check the bare ``<2>``-orbit label table for ``(a, k)``."""
    d = conductor(a, k)
    label_of, _, info = label_partition(d)
    q, s = divmod(1 << a, d)
    residue_formula = {r: lift_weight(r, a, d) for r in range(d)}
    residue_enumerated = Counter(x % d for x in range(1 << a))
    if not all(residue_formula[r] == residue_enumerated[r] for r in range(d)):
        raise AssertionError(f'lift weight formula mismatch at ({a}, {k})')
    label_counts_formula: Counter[tuple[int, int]] = Counter()
    for r, weight in residue_formula.items():
        label_counts_formula[label_of[r]] += weight
    label_counts_enum = Counter(label_of[x % d] for x in range(1 << a))
    if label_counts_formula != label_counts_enum:
        raise AssertionError(f'label count mismatch at ({a}, {k})')
    labels = []
    for label in sorted(info):
        item = dict(info[label])
        item.pop('residues')
        item['label'] = label_name(label)
        item['prefix_count'] = label_counts_formula[label]
        item['residue_weight_correction'] = sum(
            1 for r in info[label]['residues'] if r < s
        )
        labels.append(item)
    return {
        'A': a,
        'K': k,
        'D': d,
        'division': {'Q': q, 'S': s},
        'residue_count_law': 'Q+1 for 0<=r<S; Q for S<=r<D',
        'label_count': len(labels),
        'labels': labels,
    }


def divisors_from_factors(factors: dict[int, int]) -> list[int]:
    """Return all positive divisors generated by ``factors``."""
    values = [1]
    for p, e in factors.items():
        values = [d * p**j for d in values for j in range(e + 1)]
    return sorted(values)


def phi_from_known_factors(q: int, conductor_factors: dict[int, int]) -> int:
    """Compute ``phi(q)`` using the known prime support ``conductor_factors``."""
    phi = q
    for p in conductor_factors:
        if q % p == 0:
            phi = phi // p * (p - 1)
    return phi


def label_number_from_divisors(a: int, k: int) -> dict[str, Any]:
    """Compute sum_{q|D} phi(q)/ord_q(2) from certified factor/order pins."""
    rung = (a, k)
    d = conductor(a, k)
    factors = CONDUCTOR_FACTORS[rung]
    global_order, global_order_factors = ORDER_PINS[rung]
    if factor_product(factors) != d:
        raise AssertionError(f'conductor factorization mismatch at {rung}')
    if not all(is_prime_64(p) for p in factors):
        raise AssertionError(f'non-prime conductor factor at {rung}')
    rows = []
    total = 0
    for q in divisors_from_factors(factors):
        phi = phi_from_known_factors(q, factors)
        if q == 1:
            order = 1
        else:
            order = global_order
            for p, e in global_order_factors.items():
                for _ in range(e):
                    if order % p == 0 and pow(2, order // p, q) == 1:
                        order //= p
                    else:
                        break
            if pow(2, order, q) != 1:
                raise AssertionError(f'2^{order} != 1 mod {q}')
            if not all(
                order % p != 0 or pow(2, order // p, q) != 1
                for p in global_order_factors
            ):
                raise AssertionError(f'order {order} not minimal mod {q}')
        index = phi // order
        if phi % order != 0:
            raise AssertionError(f'order {order} does not divide phi({q})={phi}')
        total += index
        rows.append(
            {
                'quotient_q': q,
                'phi_q': phi,
                'order_2_mod_q': order,
                'labels_in_gcd_stratum': index,
            }
        )
    return {'A': a, 'K': k, 'D': d, 'label_count': total, 'rows': rows}


def check_bare_counts(data: dict[str, Any]) -> None:
    """Verify bare label counts and sequence product bounds on the standard rungs."""
    tab8 = bare_label_table(8, 5)
    tab19 = bare_label_table(19, 12)
    ladder = [label_number_from_divisors(a, k) for a, k in STANDARD_RUNGS]
    ladder_counts = [row['label_count'] for row in ladder]
    products = []
    running = 1
    for (a, _), count in zip(STANDARD_RUNGS, ladder_counts):
        running *= count
        products.append(
            {
                'A': a,
                'product_label_bound': running,
                'max_fiber_pigeonhole_lower_bound': -(-(1 << a) // running),
            }
        )
    conditions = [
        tab8['division'] == {'Q': 19, 'S': 9},
        tab19['division'] == {'Q': 73, 'S': 2_119},
        tab8['label_count'] == EXPECTED_LABELS_8,
        tab19['label_count'] == EXPECTED_LABELS_19,
        sorted(x['prefix_count'] for x in tab8['labels']) == [20, 236],
        sorted(x['prefix_count'] for x in tab19['labels'])
        == [74, 804, 808, 11_350, 11_372, 124_957, 124_962, 124_979, 124_982],
        ladder_counts == [2, 9, 240, 126],
        products[-1]['product_label_bound'] == 544_320,
        products[-1]['max_fiber_pigeonhole_lower_bound'] == 35_535_738_377_855_060_985,
    ]
    require(
        'CHK-BARE-COUNT-LAW',
        all(conditions),
        {
            '8_5': {'labels': tab8['label_count'], 'division': tab8['division']},
            '19_12': {'labels': tab19['label_count'], 'division': tab19['division']},
            'ladder_label_counts': ladder_counts,
            'through_84_53': products[-1],
        },
    )
    data['bare_labels'] = {
        '8_5': tab8,
        '19_12': tab19,
        'certified_ladder_label_formula': ladder,
        'sequence_product_bounds': products,
        'formula': 'sum_{q|D} phi(q)/ord_q(2), q=1 term 1',
    }


def check_cross_fibers(data: dict[str, Any]) -> None:
    """Verify exhaustive cross-rung fiber sizes and pigeonhole scope."""
    d8 = conductor(8, 5)
    d19 = conductor(19, 12)
    l8, _, _ = label_partition(d8)
    l19, _, _ = label_partition(d19)
    fibers: Counter[tuple[str, str]] = Counter()
    for r19 in range(1 << 19):
        x8 = canonical_x(r19 % (1 << 8), 8, d8)
        x19 = canonical_x(r19, 19, d19)
        seq = (label_name(l8[x8 % d8]), label_name(l19[x19 % d19]))
        fibers[seq] += 1
    rows = [
        {'labels': list(seq), 'prefix_count': count}
        for seq, count in sorted(fibers.items())
    ]
    product_labels = EXPECTED_LABELS_8 * EXPECTED_LABELS_19
    pigeonhole = -(-(1 << 19) // product_labels)
    maximum = max(fibers.values())
    minimum = min(fibers.values())
    require(
        'CHK-CROSS-RUNG-FIBERS',
        len(fibers) == product_labels
        and sum(fibers.values()) == 1 << 19
        and maximum == EXPECTED_CROSS_MAX
        and minimum == EXPECTED_CROSS_MIN,
        {
            'observed_sequences': len(fibers),
            'product_labels': product_labels,
            'min': minimum,
            'max': maximum,
        },
    )
    require(
        'CHK-PIGEONHOLE-SCOPE',
        minimum < pigeonhole <= maximum and pigeonhole == 29_128,
        {
            'correct_statement': 'max_fiber >= ceil(domain/product_labels)',
            'ceil_average': pigeonhole,
            'min_fiber': minimum,
            'max_fiber': maximum,
            'universal_fiber_bound_refuted': True,
        },
    )
    data['cross_rung_fibers'] = {
        'domain': 1 << 19,
        'observed_sequences': len(fibers),
        'product_label_bound': product_labels,
        'pigeonhole_max_lower_bound': pigeonhole,
        'minimum_fiber': minimum,
        'maximum_fiber': maximum,
        'rows': rows,
    }


def check_lift_collision(data: dict[str, Any]) -> None:
    """Verify distinct residues sharing a conductor residue at (8,5) and (19,12)."""
    rows = []
    for a, k, x0 in ((8, 5, 1), (19, 12, 1)):
        d = conductor(a, k)
        x1 = x0 + d
        if x1 >= (1 << a):
            raise AssertionError(f'lift x1={x1} exceeds 2^{a}')
        r0 = x_to_residue(x0, a, d)
        r1 = x_to_residue(x1, a, d)
        rows.append(
            {
                'A': a,
                'K': k,
                'D': d,
                'X0': x0,
                'X1': x1,
                'same_D_residue': x0 % d,
                'R0': r0,
                'R1': r1,
            }
        )
    require(
        'CHK-LIFT-COLLISION',
        rows[0]['R0'] == 197
        and rows[0]['R1'] == EXPECTED_LIFT_R1_8
        and rows[1]['R0'] == 95_505
        and rows[1]['R1'] == 95_506
        and all(row['R0'] != row['R1'] for row in rows),
        rows,
    )
    data['lift_collision'] = rows


def deterministic_samples(bits: int) -> list[int]:
    """Generate deterministic sample residues in ``[0, 2^bits)``."""
    modulus = 1 << bits
    base = [0, 1, 2, 3, modulus - 1, 1 << (bits - 1), (1 << (bits - 1)) + 1]
    base.extend(
        (0x9E3779B97F4A7C15 * i + 0xD1B54A32D192ED03) % modulus for i in range(1, 258)
    )
    return sorted(set(base))


def check_coherence(data: dict[str, Any]) -> None:
    """Verify cross-rung multiplicative coherence and inverse identities."""
    pairs = (
        ((8, 5), (19, 12), range(1 << 19)),
        ((19, 12), (65, 41), deterministic_samples(65)),
        ((65, 41), (84, 53), deterministic_samples(84)),
    )
    records = []
    all_ok = True
    for (a0, k0), (a1, k1), samples in pairs:
        d0, d1 = conductor(a0, k0), conductor(a1, k1)
        coeff = (epsilon(a0, k0) * epsilon(a1, k1) * pow(3, k0 - k1, 1 << a0)) % (
            1 << a0
        )
        checked = 0
        for r in samples:
            x0 = canonical_x(r % (1 << a0), a0, d0)
            x1 = canonical_x(r % (1 << a1), a1, d1)
            ok = (x0 - coeff * x1) % (1 << a0) == 0
            all_ok &= ok
            checked += 1
        records.append(
            {
                'from': [a0, k0],
                'to': [a1, k1],
                'checked': checked,
                'coefficient_mod_2A': coeff,
                'alternating_sign': epsilon(a0, k0) * epsilon(a1, k1),
            }
        )
    # Mutual inverse at sampled deep rungs.
    inverse_ok = True
    for a, k in STANDARD_RUNGS:
        d = conductor(a, k)
        for r in deterministic_samples(a):
            inverse_ok &= x_to_residue(canonical_x(r, a, d), a, d) == r
    require(
        'CHK-CROSS-RUNG-COHERENCE',
        all_ok and inverse_ok and all(row['alternating_sign'] == -1 for row in records),
        records,
    )
    data['coherence'] = records


def all_threshold_table(
    a: int,
    k: int,
    lo: int,
) -> tuple[dict[str, Any], list[dict[str, Any]]]:
    """Classify all-threshold modular state fibers and tape collisions."""
    d = conductor(a, k)
    rows = []
    ambiguous = 0
    max_windows = 1
    first_collision = None
    for r in range(d):
        tapes: Counter[str] = Counter()
        lifts: list[int] = []
        x = r
        while x < (1 << a):
            lifts.append(x)
            tapes[serialize_bits(digit_window_from_x(x, a, d, lo, a))] += 1
            x += d
        states = state_stream(r, d, lo, a)
        if len(tapes) > 1:
            ambiguous += 1
            max_windows = max(max_windows, len(tapes))
            if first_collision is None:
                by_tape: dict[str, int] = {}
                for x in lifts:
                    tape = serialize_bits(digit_window_from_x(x, a, d, lo, a))
                    by_tape.setdefault(tape, x)
                selected = list(by_tape.items())[:2]
                first_collision = {
                    'residue_mod_D': r,
                    'X0': selected[0][1],
                    'X1': selected[1][1],
                    'tape0': selected[0][0],
                    'tape1': selected[1][0],
                    'states': list(states),
                }
        rows.append(
            {
                'residue_mod_D': r,
                'lift_count': len(lifts),
                'states': list(states),
                'tape_windows': dict(sorted(tapes.items())),
            }
        )
    summary = {
        'A': a,
        'K': k,
        'D': d,
        'window': [lo, a],
        'state_fibers': d,
        'ambiguous_state_fibers': ambiguous,
        'max_tape_windows_in_one_state_fiber': max_windows,
        'first_collision': first_collision,
    }
    return summary, rows


def check_all_threshold(data: dict[str, Any]) -> None:
    """Verify ambiguous state fibers at (8,5) and (19,12)."""
    summary8, rows8 = all_threshold_table(8, 5, 3)
    summary19, rows19 = all_threshold_table(19, 12, 8)
    explicit8 = {
        'X0': 3,
        'X1': 16,
        'same_states': state_stream(3, 13, 3, 8) == state_stream(16, 13, 3, 8),
        'distinct_tape': digit_window_from_x(3, 8, 13, 3, 8)
        != digit_window_from_x(16, 8, 13, 3, 8),
    }
    explicit19 = {
        'X0': 15,
        'X1': 7_168,
        'same_states': state_stream(15, 7_153, 8, 19)
        == state_stream(7_168, 7_153, 8, 19),
        'distinct_tape': digit_window_from_x(15, 19, 7_153, 8, 19)
        != digit_window_from_x(7_168, 19, 7_153, 8, 19),
    }
    require(
        'CHK-ALL-THRESHOLD-FIBERS',
        summary8['ambiguous_state_fibers'] == EXPECTED_AMBIGUOUS_STREAMS_8
        and summary19['ambiguous_state_fibers'] == EXPECTED_AMBIGUOUS_STREAMS_19
        and all(explicit8[key] for key in ('same_states', 'distinct_tape'))
        and all(explicit19[key] for key in ('same_states', 'distinct_tape')),
        {
            '8_5': summary8,
            '19_12': summary19,
            'explicit_8_5': explicit8,
            'explicit_19_12': explicit19,
        },
    )
    data['all_threshold'] = {
        '8_5': {'summary': summary8, 'rows': rows8},
        '19_12': {'summary': summary19, 'rows': rows19},
    }


def single_threshold_table(
    a: int, k: int, lo: int, numerator: int = 1, denominator: int = 64
) -> dict[str, Any]:
    """Equivalence classes for y_t < (numerator/denominator) D."""
    d = conductor(a, k)
    classes: dict[str, dict[str, Any]] = {}
    for r in range(d):
        states = state_stream(r, d, lo, a)
        signature = tuple(int(denominator * y < numerator * d) for y in states)
        key = serialize_bits(signature)
        row = classes.setdefault(
            key, {'signature': key, 'residues': [], 'prefix_count': 0}
        )
        row['residues'].append(r)
        row['prefix_count'] += lift_weight(r, a, d)
    rows = [classes[key] for key in sorted(classes)]
    counts = [row['prefix_count'] for row in rows]
    return {
        'A': a,
        'K': k,
        'D': d,
        'window': [lo, a],
        'threshold': {
            'numerator': numerator,
            'denominator': denominator,
            'meaning': 'denominator*y < numerator*D',
        },
        'class_count': len(rows),
        'minimum_prefix_fiber': min(counts),
        'maximum_prefix_fiber': max(counts),
        'rows': rows,
    }


def check_single_threshold(data: dict[str, Any]) -> None:
    """Verify single-threshold signature classes at (8,5) and (19,12)."""
    tab8 = single_threshold_table(8, 5, 3)
    tab19 = single_threshold_table(19, 12, 8)
    require(
        'CHK-SINGLE-THRESHOLD-CLASSES',
        tab8['class_count'] == 2
        and sorted(row['prefix_count'] for row in tab8['rows']) == [20, 236]
        and tab19['class_count'] == EXPECTED_SINGLE_SIGNATURES_19
        and tab19['minimum_prefix_fiber'] == 73
        and tab19['maximum_prefix_fiber'] == 475_842
        and sum(row['prefix_count'] for row in tab19['rows']) == 1 << 19,
        {
            '8_5': {
                k: tab8[k]
                for k in ('class_count', 'minimum_prefix_fiber', 'maximum_prefix_fiber')
            },
            '19_12': {
                k: tab19[k]
                for k in ('class_count', 'minimum_prefix_fiber', 'maximum_prefix_fiber')
            },
        },
    )
    data['single_threshold'] = {'8_5': tab8, '19_12': tab19}


def check_preperiod(data: dict[str, Any]) -> None:
    """Verify preperiod fence witnesses on the four standard rungs."""
    rows = []
    ok = True
    for a, k in STANDARD_RUNGS:
        d = conductor(a, k)
        x = 1 << (a - 1)
        n = x
        for _ in range(a - 1):
            if n % 2 != 0:
                raise AssertionError(f'expected even n, got {n}')
            n //= 2
        digit = n & 1
        y = (-x * pow(2, -(a - 1), d)) % d
        ok &= n == 1 and digit == 1 and y == d - 1 and y % 2 == 0
        rows.append(
            {
                'A': a,
                'K': k,
                'D': d,
                'canonical_X': x,
                'offset': a - 1,
                'signed_numerator': n,
                'actual_digit': digit,
                'modular_state': y,
                'periodic_state_parity': y % 2,
            }
        )
    require(
        'CHK-PREPERIOD-FENCE',
        ok,
        {
            'universal_periodic-part_reading_refuted': True,
            'witnesses': rows,
        },
    )
    data['preperiod'] = rows


def factor_product(factors: dict[int, int]) -> int:
    """Return ``prod p**e`` for a prime-exponent dictionary."""
    result = 1
    for p, e in factors.items():
        result *= p**e
    return result


def check_sheet(data: dict[str, Any]) -> None:
    """Verify order pins, the -1 in <2> sheet criterion, and positioned counterexample."""
    table = []
    ok = True
    for rung in STANDARD_RUNGS:
        a, k = rung
        d = conductor(a, k)
        order, factors = ORDER_PINS[rung]
        primes_valid = all(is_prime_64(p) for p in factors)
        product_valid = factor_product(factors) == order
        order_valid = pow(2, order, d) == 1 and all(
            pow(2, order // p, d) != 1 for p in factors
        )
        minus_one = order % 2 == 0 and pow(2, order // 2, d) == d - 1
        expected = EXPECTED_MINUS_ONE[rung]
        ok &= primes_valid and product_valid and order_valid
        ok &= minus_one == expected
        table.append(
            {
                'A': a,
                'K': k,
                'D': d,
                'order': order,
                'order_factorization': factors,
                'minus_one_in_H': minus_one,
            }
        )

    # Correct nonunit criterion at both exhaustive conductors.
    strata = {}
    for a, k in ((8, 5), (19, 12)):
        d = conductor(a, k)
        _, _, info = label_partition(d)
        rows = []
        for label, item in sorted(info.items()):
            r = item['key']
            q = d // math.gcd(r, d)
            same_actual = set(orbit_from(r, d)) == set(orbit_from(-r, d))
            same_criterion = q == 1 or (q - 1) in set(orbit_from(1, q))
            ok &= same_actual == same_criterion
            rows.append(
                {
                    'label': label_name(label),
                    'quotient_D_over_g': q,
                    'same_as_negated_orbit': same_actual,
                }
            )
        strata[f'{a}_{k}'] = rows

    d13 = 13
    _, pos13, _ = label_partition(d13)
    # Bare labels coincide for 1 and -1, positioned/event readings do not.
    positioned_counterexample = {
        'D': d13,
        'r': 1,
        'minus_r': 12,
        'same_bare_label': True,
        'position_r': pos13[1],
        'position_minus_r': pos13[12],
        'state_at_offset_0_for_r': (-1) % d13,
        'state_at_offset_0_for_minus_r': 1,
    }
    ok &= pos13[1] != pos13[12]
    require(
        'CHK-SHEET-CRITERION',
        ok,
        {
            'unit_table': table,
            'nonunit_criterion': '-1 in <2> modulo D/g',
            'positioned_counterexample': positioned_counterexample,
        },
    )
    data['sheet'] = {
        'unit_table': table,
        'gcd_strata': strata,
        'positioned_counterexample': positioned_counterexample,
    }


def check_finite_reading_witness(data: dict[str, Any]) -> None:
    """Verify the shared-prefix finite-reading witness through A=19."""
    a = 19
    prefix = word_from_residue(1, a)
    ones, carry = cylinder(prefix)
    # Tail period "1": p=k=C_p=D_tail=1.
    numerator = (1 << a) + carry
    denominator = 3**ones
    extension = prefix + (1,) * 25
    same_prefix = extension[:a] == prefix
    prefix_residue = cylinder_residue(prefix)
    conditions = [
        prefix == tuple(1 if i % 2 == 0 else 0 for i in range(a)),
        ones == 10,
        carry == 989_527,
        numerator == 1_513_815,
        denominator == 59_049,
        same_prefix,
        prefix_residue == 1,
        (-numerator * inv(denominator, 1 << a)) % (1 << a) == 1,
        numerator > 0,
    ]
    require(
        'CHK-FINITE-READING-WITNESS',
        all(conditions),
        {
            'integer_word_seed': 1,
            'shared_prefix_length': a,
            'shared_prefix': serialize_bits(prefix),
            'eventually_all_one_seed': f'-{numerator}/{denominator}',
            'negative_rational_has_infinite_binary_support': 'proved in PROOF.md: finite support is a nonnegative integer',
            'scope': 'every reading through A=19, even canonical X itself',
        },
    )
    data['finite_reading_witness'] = {
        'integer_seed': 1,
        'prefix_length': a,
        'prefix': list(prefix),
        'extension_tail': '1^infinity',
        'extension_nu_numerator': -numerator,
        'extension_nu_denominator': denominator,
    }


def primitive_constants(index: int) -> list[int]:
    """Return the primitive conductor and step constants through ``index``."""
    q = {1}
    for i in range(1, index):
        d = conductor(*TRANSPORT_SPINE[i])
        if d > 1:
            q.add(d)
    for i in range(1, index + 1):
        da = TRANSPORT_SPINE[i][0] - TRANSPORT_SPINE[i - 1][0]
        dk = TRANSPORT_SPINE[i][1] - TRANSPORT_SPINE[i - 1][1]
        e = abs((1 << da) - 3**dk)
        if e > 1:
            q.add(e)
    return sorted(q)


def anchor_set(index: int) -> tuple[int, int, list[int], set[int], bool]:
    """Construct the Zone-II anchor residue set at spine ``index``."""
    a, k = TRANSPORT_SPINE[index]
    d = conductor(a, k)
    previous_d = conductor(*TRANSPORT_SPINE[index - 1])
    rho = ceil_log2(d * previous_d)
    q_all = primitive_constants(index)
    q_units = [q for q in q_all if math.gcd(q, d) == 1]
    anchors: set[int] = set()
    for q in q_units:
        for sign in (1, -1):
            for gamma in range(k):
                anchors.add(sign * q * pow(3, gamma, d) % d)
    step = (
        a - TRANSPORT_SPINE[index - 1][0],
        k - TRANSPORT_SPINE[index - 1][1],
    )
    translated = step in TRANSPORT_SPINE[:index]
    if translated:
        shift = pow(pow(2, TRANSPORT_SPINE[index - 1][0], d), -1, d)
        anchors |= {x * shift % d for x in tuple(anchors)}
    return d, rho, q_units, anchors, translated


def in_anchor_cover(y: int, d: int, rho: int, anchors: set[int]) -> bool:
    """Return whether ``y`` falls in the ``2*rho``-step ``<2>``-cover of ``anchors``."""
    cur = y * pow(2, -rho, d) % d
    for _ in range(2 * rho + 1):
        if cur in anchors:
            return True
        cur = 2 * cur % d
    return False


def check_deep_anchor(data: dict[str, Any]) -> None:
    """Verify Zone-II deep-anchor witnesses through (149, 94)."""
    rows = []
    ok = True
    for index in range(5, 9):
        a, k = TRANSPORT_SPINE[index]
        d, rho, qs, anchors, translated = anchor_set(index)
        x = DEEP_WITNESS[index]
        targets = [
            x * inv(2, d) % d,
            x % d,
            2 * x % d,
        ]
        covered = [in_anchor_cover(y, d, rho, anchors) for y in targets]
        one_covered = in_anchor_cover(1, d, rho, anchors)
        ok &= math.gcd(x, d) == 1 and x % 2 == 1
        ok &= not any(covered) and one_covered
        rows.append(
            {
                'spine_index': index,
                'A': a,
                'K': k,
                'D': d,
                'rho': rho,
                'unit_primitive_constants': qs,
                'anchor_residue_count': len(anchors),
                'mediant_translate': translated,
                'witness': x,
                'tested_residues': targets,
                'covered': covered,
                'control_residue_1_covered': one_covered,
            }
        )
    require(
        'CHK-DEEP-ANCHOR-CERTIFICATE',
        ok and rows[-1]['A'] == 149,
        rows,
    )
    data['deep_anchor_certificate'] = rows


def check_tif_witness(data: dict[str, Any]) -> None:
    """Run the cylinder-inhabitation witness driver as a named check.

    Runs ``tif_witness.py`` beside this file (section 4's TIF*-class clause);
    its nine checks are exit-determining, and a nonzero exit or truncated run
    fails this check so this driver's exit 0 covers the whole page.
    """
    import subprocess
    import tempfile

    driver = Path(__file__).with_name('tif_witness.py')
    with tempfile.TemporaryDirectory(prefix='tif_witness_') as tmp:
        proc = subprocess.run(  # noqa: S603 -- trusted local evidence helper invoked with sys.executable
            [sys.executable, str(driver), '--output-dir', tmp],
            text=True,
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            check=False,
        )
        artifact = Path(tmp) / 'tif_witness.json'
        payload = json.loads(artifact.read_text()) if artifact.exists() else None
    lines = proc.stdout.strip().splitlines()
    final = lines[-1] if lines else ''
    require(
        'CHK-TIF-WITNESS-DRIVER',
        proc.returncode == 0
        and final == 'ALL 9 EXECUTED CHECKS PASS'
        and payload is not None,
        {'returncode': proc.returncode, 'final_line': final},
    )
    data['tif_witness'] = payload


CHECKS: list[tuple[str, Callable[[dict[str, Any]], None]]] = [
    ('prefix', check_prefix_bijection),
    ('bare', check_bare_counts),
    ('cross', check_cross_fibers),
    ('lift', check_lift_collision),
    ('coherence', check_coherence),
    ('all_threshold', check_all_threshold),
    ('single_threshold', check_single_threshold),
    ('preperiod', check_preperiod),
    ('sheet', check_sheet),
    ('finite_witness', check_finite_reading_witness),
    ('deep_anchor', check_deep_anchor),
    ('tif_witness', check_tif_witness),
]


def write_artifacts(output_dir: Path, data: dict[str, Any]) -> None:
    """Write split JSON artifacts and ``report.json`` into ``output_dir``."""
    output_dir.mkdir(parents=True, exist_ok=True)
    split = {
        'bare_labels.json': data.get('bare_labels', {}),
        'cross_rung_fibers.json': data.get('cross_rung_fibers', {}),
        'all_threshold_8_5.json': data.get('all_threshold', {}).get('8_5', {}),
        'all_threshold_19_12.json': data.get('all_threshold', {}).get('19_12', {}),
        'single_threshold_8_5.json': data.get('single_threshold', {}).get('8_5', {}),
        'single_threshold_19_12.json': data.get('single_threshold', {}).get(
            '19_12', {}
        ),
        'deep_anchor.json': data.get('deep_anchor_certificate', {}),
    }
    report = {
        key: value
        for key, value in data.items()
        if key
        not in (
            'bare_labels',
            'cross_rung_fibers',
            'all_threshold',
            'single_threshold',
            'deep_anchor_certificate',
        )
    }
    report['checks'] = CHECK_RESULTS
    split['report.json'] = report
    for name, payload in split.items():
        (output_dir / name).write_text(
            json.dumps(payload, indent=2, sort_keys=True) + '\n'
        )


def parse_args() -> argparse.Namespace:
    """Parse command-line options for output directory and check filtering."""
    parser = argparse.ArgumentParser()
    parser.add_argument(
        '--output-dir',
        type=Path,
        default=Path(__file__).with_name('output'),
        help='artifact destination (default: output/ beside this script)',
    )
    parser.add_argument(
        '--only',
        choices=[name for name, _ in CHECKS],
        help='run one named check (used by the mutation audit)',
    )
    return parser.parse_args()


def main() -> int:
    """Execute the keyhole-information-ledger verification suite."""
    args = parse_args()
    data: dict[str, Any] = {
        'arithmetic': 'exact Python integers; no floating point',
        'scope': {
            'exhaustive': [[8, 5], [19, 12]],
            'law_based_sampled': [[65, 41], [84, 53]],
            'deep_anchor_through': [149, 94],
        },
    }
    try:
        for short_name, function in CHECKS:
            if args.only is None or args.only == short_name:
                function(data)
        write_artifacts(args.output_dir, data)
    except (AssertionError, ValueError) as exc:
        if not isinstance(exc, CheckFailure):
            print(f'UNNAMED-INTERNAL-CHECK: FAIL: {exc}')
        return 1
    print(f'WROTE {args.output_dir}')
    print(f'ALL {len(CHECK_RESULTS)} EXECUTED CHECKS PASS')
    return 0


if __name__ == '__main__':
    sys.exit(main())
