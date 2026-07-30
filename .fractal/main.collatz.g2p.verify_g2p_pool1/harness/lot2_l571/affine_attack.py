#!/usr/bin/env python3
"""Independent exact-arithmetic attacks on L571 clauses (i) and (iv).

This leg does not import the frozen author driver.  It evolves odd Syracuse
terms directly, and constructs parity-word classes by incremental 2-adic
lifting rather than by the author's full-residue forward scan.
"""

from __future__ import annotations

import argparse
import sys
from collections.abc import Iterable

QC = tuple((q, c) for q in (3, 5, 9) for c in (-1, 1))
MODULI = (3, 5, 7, 9, 15)


def v2(n: int) -> int:
    """Return v_2(n), refusing the undefined zero case."""
    if n == 0:
        raise ValueError('v2(0) is undefined')
    n = abs(n)
    answer = 0
    while n % 2 == 0:
        answer += 1
        n //= 2
    return answer


def odd_trajectory(
    n0: int,
    depth: int,
    q: int,
    c: int,
    *,
    mutate_carry: bool = False,
) -> tuple[tuple[int, ...], tuple[int, ...], tuple[int, ...]]:
    """Return odd terms, valuations, and independently accumulated carries."""
    terms = [n0]
    valuations: list[int] = []
    carries = [0]
    n = n0
    for step in range(depth):
        numerator = q * n + c
        a = v2(numerator)
        valuations.append(a)
        n = numerator // (1 << a)
        if n % 2 == 0:
            raise AssertionError('aggregated endpoint is not odd')
        terms.append(n)
        next_carry = q * carries[-1] + c * (1 << sum(valuations[:-1]))
        if mutate_carry and step == 0:
            next_carry += 1
        carries.append(next_carry)
    return tuple(terms), tuple(valuations), tuple(carries)


def shortcut_word(x: int, length: int, q: int, c: int) -> tuple[int, ...]:
    """Compute the parity word under the shortcut map."""
    bits: list[int] = []
    for _ in range(length):
        bit = x % 2
        bits.append(bit)
        x = (q * x + c) // 2 if bit else x // 2
    return tuple(bits)


def lift_word(word: tuple[int, ...], q: int, c: int) -> int:
    """Construct its unique class incrementally, one 2-adic digit at a time."""
    if not word:
        return 0
    residue = word[0]
    for length in range(1, len(word)):
        modulus = 1 << length
        candidates = (residue, residue + modulus)
        matches = [
            x
            for x in candidates
            if shortcut_word(x, length + 1, q, c) == word[: length + 1]
        ]
        if len(matches) != 1:
            raise AssertionError(
                f'word lift has {len(matches)} candidates at length {length + 1}'
            )
        residue = matches[0]
    return residue


def odd_starts(radius: int) -> Iterable[int]:
    """All nonzero odd starts in the symmetric bounded window."""
    return (n for n in range(-radius, radius + 1) if n and n % 2)


def main() -> int:
    """Run the bounded exhaustive attacks."""
    parser = argparse.ArgumentParser()
    parser.add_argument('--depth', type=int, default=24)
    parser.add_argument('--radius', type=int, default=4095)
    parser.add_argument('--lift-depth', type=int, default=12)
    args = parser.parse_args()
    if args.depth < 1 or args.radius < 3 or args.lift_depth < 1:
        parser.error('positive nondegenerate bounds required')

    identity_checks = 0
    key_table: dict[
        tuple[int, int, int, int, tuple[int, ...]], tuple[int, ...]
    ] = {}
    key_collisions = 0
    for q, c in QC:
        for n0 in odd_starts(args.radius):
            terms, vals, carries = odd_trajectory(n0, args.depth, q, c)
            a_sum = 0
            for i, n_i in enumerate(terms):
                if n_i * (1 << a_sum) != q**i * n0 + carries[i]:
                    raise AssertionError(
                        f'affine identity failed at {(q, c, n0, i)}'
                    )
                for modulus in MODULI:
                    transported = (
                        (q**i * (n0 % modulus) + carries[i])
                        * pow(1 << a_sum, -1, modulus)
                    ) % modulus
                    if transported != n_i % modulus:
                        raise AssertionError(
                            f'label transport failed at {(q, c, n0, i, modulus)}'
                        )
                    identity_checks += 1
                if i < len(vals):
                    a_sum += vals[i]

            for modulus in MODULI:
                key = (q, c, modulus, n0 % modulus, vals)
                joint = tuple(n % modulus for n in terms)
                previous = key_table.setdefault(key, joint)
                if previous != joint:
                    raise AssertionError(f'joint reconstruction collision at {key}')
                if previous is joint:
                    # setdefault returns the inserted object on first sight.
                    continue
                key_collisions += 1

    # Explicit k=0 boundary and negative-side coverage.
    for q, c in QC:
        for n0 in (-101, -3, -1, 1, 3, 101):
            terms, vals, carries = odd_trajectory(n0, 0, q, c)
            if terms != (n0,) or vals or carries != (0,):
                raise AssertionError('k=0 boundary failed')

    word_checks = 0
    maps: dict[tuple[int, int], tuple[int, ...]] = {}
    all_ones = (1,) * args.lift_depth
    for q, c in QC:
        residues: list[int] = []
        for mask in range(1 << args.lift_depth):
            word = tuple((mask >> i) & 1 for i in range(args.lift_depth))
            residue = lift_word(word, q, c)
            if shortcut_word(residue, args.lift_depth, q, c) != word:
                raise AssertionError(f'lifted class realizes wrong word: {(q, c, word)}')
            residues.append(residue)
            word_checks += 1
        if len(set(residues)) != 1 << args.lift_depth:
            raise AssertionError(f'word-to-class lift not bijective for {(q, c)}')
        maps[(q, c)] = tuple(residues)
        anchor = lift_word(all_ones, q, c)
        expected = (
            -c * pow(q - 2, -1, 1 << args.lift_depth)
        ) % (1 << args.lift_depth)
        if anchor != expected:
            raise AssertionError(f'all-ones anchor failed for {(q, c)}')
    if len(set(maps.values())) != len(QC):
        raise AssertionError('the six lifted maps are not pairwise distinct')

    # Mutation controls: a corrupt carry and the wrong fixed-point denominator
    # must both be detected.
    corrupted_terms, corrupted_vals, corrupted_carries = odd_trajectory(
        -101, 3, 3, 1, mutate_carry=True
    )
    corrupted_a = 0
    carry_mutation_fired = False
    for i, n_i in enumerate(corrupted_terms):
        if n_i * (1 << corrupted_a) != 3**i * (-101) + corrupted_carries[i]:
            carry_mutation_fired = True
            break
        if i < len(corrupted_vals):
            corrupted_a += corrupted_vals[i]
    if not carry_mutation_fired:
        raise AssertionError('carry mutation was not detected')

    wrong_anchor_detected = any(
        lift_word(all_ones, q, c)
        != (-c * pow(q + 2, -1, 1 << args.lift_depth))
        % (1 << args.lift_depth)
        for q, c in QC
    )
    if not wrong_anchor_detected:
        raise AssertionError('wrong-anchor mutation was not detected')

    print(
        'PASS affine_attack:',
        f'{identity_checks} exact identity/label checks;',
        f'{len(key_table)} reconstruction keys;',
        f'{word_checks} incrementally lifted words;',
        'positive and negative starts plus k=0 covered',
    )
    print(
        'PASS mutation controls:',
        'corrupt carry and q+2 anchor denominator both detected',
    )
    return 0


if __name__ == '__main__':
    sys.exit(main())
