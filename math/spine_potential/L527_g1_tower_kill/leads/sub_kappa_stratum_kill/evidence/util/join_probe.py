#!/usr/bin/env python3
"""Bounded exact checks for the sub-kappa tape/escape-time join.

This does not test an unknown divergent orbit.  It adversarially checks the
finite identities and cutoff lemma used by the written proof:
  * every length-N parity word has exactly one residue modulo 2^N;
  * the cylinder carry formula returns that residue;
  * factors before the escape cutoff are distinct on every checked
    pairwise-distinct prefix;
  * U_j*2^j <= U_0*3^j, the exact growth inequality behind kappa.
"""
from __future__ import annotations

import argparse
import itertools
import json
import sys
import time
from pathlib import Path


def parse_args():
    p = argparse.ArgumentParser()
    p.add_argument('--max-seed', type=int, required=True)
    p.add_argument('--max-word-length', type=int, required=True)
    p.add_argument('--max-N', type=int, required=True)
    p.add_argument('--max-steps', type=int, required=True)
    p.add_argument('--max-seconds', type=float, required=True)
    p.add_argument('--mutation', choices=('none', 'carry', 'cutoff'), default='none')
    p.add_argument('--output', type=Path, required=True)
    return p.parse_args()


def T(x: int) -> int:
    return (3*x + 1)//2 if x & 1 else x//2


def parity_factor(x: int, length: int) -> tuple[int, ...]:
    out = []
    for _ in range(length):
        out.append(x & 1)
        x = T(x)
    return tuple(out)


def residue_from_word(word: tuple[int, ...], carry_shift: int = 0) -> tuple[int, int, int]:
    C = 0
    O = 0
    for i, bit in enumerate(word):
        C = (3 if bit else 1)*C + (bit << (i + carry_shift))
        O += bit
    modulus = 1 << len(word)
    residue = (-C * pow(pow(3, O), -1, modulus)) % modulus
    return residue, C, O


def main() -> int:
    args = parse_args()
    if not (1 <= args.max_seed <= 1_000_000):
        raise SystemExit('invalid --max-seed')
    if not (1 <= args.max_word_length <= 22):
        raise SystemExit('invalid --max-word-length')
    if not (1 <= args.max_N <= 30):
        raise SystemExit('invalid --max-N')
    if args.max_steps <= 0 or args.max_seconds <= 0:
        raise SystemExit('invalid step/time bound')
    start = time.monotonic()

    def time_guard(stage: str):
        if time.monotonic() - start > args.max_seconds:
            payload = {'status': 'timeout', 'stage': stage, 'elapsed': time.monotonic()-start}
            args.output.write_text(json.dumps(payload, indent=2)+'\n')
            print(json.dumps(payload))
            raise SystemExit(124)

    # Independent finite parity-vector/cylinder check, exhaustive over words.
    word_rows = 0
    max_residue_level = 0
    carry_shift = 1 if args.mutation == 'carry' else 0
    for N in range(1, args.max_word_length + 1):
        seen = set()
        for word in itertools.product((0, 1), repeat=N):
            r, C, O = residue_from_word(word, carry_shift=carry_shift)
            got = parity_factor(r, N)
            if got != word:
                print(
                    f'CHECK_FAIL carry/residue N={N} word={word} residue={r} got={got}',
                    file=sys.stderr,
                )
                return 5 if args.mutation == 'carry' else 2
            # Exact affine cylinder identity at the representative itself.
            x = r
            for _ in range(N):
                x = T(x)
            if (1 << N)*x != pow(3, O)*r + C:
                print(f'CHECK_FAIL affine identity N={N} word={word}', file=sys.stderr)
                return 2
            seen.add(r)
            word_rows += 1
        if len(seen) != (1 << N):
            print(f'CHECK_FAIL bijection N={N} residues={len(seen)}', file=sys.stderr)
            return 2
        max_residue_level = N
        time_guard('word_bijection')

    # Escape-cutoff and exact U growth checks on bounded real orbit prefixes.
    checked_cutoffs = 0
    checked_factors = 0
    skipped_repetition = 0
    skipped_no_escape = 0
    sharp_witness = None
    growth_steps = 0
    for seed in range(1, args.max_seed + 1):
        # Exact growth inequality for a declared finite prefix.
        x = seed
        U0 = seed + 1
        for j in range(args.max_steps + 1):
            if (x + 1) * (1 << j) > U0 * pow(3, j):
                print(f'CHECK_FAIL growth seed={seed} j={j} x={x}', file=sys.stderr)
                return 2
            growth_steps += 1
            x = T(x)
            # Once a repeat occurs there is no reason to keep this growth sample long.
            if x == 1 and j > 20:
                break

        for N in range(1, args.max_N + 1):
            threshold = 1 << N
            x = seed
            values = []
            seen_values = set()
            repeated = False
            escaped = False
            for _ in range(args.max_steps):
                if x + 1 > threshold:
                    escaped = True
                    break
                if x in seen_values:
                    repeated = True
                    break
                seen_values.add(x)
                values.append(x)
                x = T(x)
            if repeated:
                skipped_repetition += 1
                continue
            if not escaped:
                skipped_no_escape += 1
                continue
            tau = len(values)
            positions = list(values)
            if args.mutation == 'cutoff':
                positions.append(x)  # false widening by exactly one position
            factors = [parity_factor(y, N) for y in positions]
            if len(set(factors)) != len(factors):
                witness = {
                    'seed': seed,
                    'N': N,
                    'tau': tau,
                    'positions_checked': len(positions),
                    'values': positions,
                }
                if args.mutation == 'cutoff':
                    print('CHECK_FAIL cutoff mutation detected '+json.dumps(witness), file=sys.stderr)
                    return 4
                print('CHECK_FAIL theorem-A collision '+json.dumps(witness), file=sys.stderr)
                return 2
            checked_cutoffs += 1
            checked_factors += len(factors)

            # In the normal run, separately look for the advertised sharpness
            # witness by adding position tau without asserting it is distinct.
            if args.mutation == 'none' and sharp_witness is None:
                widened = factors + [parity_factor(x, N)]
                if len(set(widened)) != len(widened):
                    sharp_witness = {'seed': seed, 'N': N, 'tau': tau, 'x_tau': x}
        if seed % 128 == 0:
            time_guard('orbit_cutoffs')

    if args.mutation == 'cutoff':
        print('MUTATION_UNDETECTED: no cutoff collision in declared range', file=sys.stderr)
        return 6

    payload = {
        'status': 'pass',
        'arithmetic': 'exact Python integers',
        'bounds': {
            'max_seed': args.max_seed,
            'max_word_length': args.max_word_length,
            'max_N': args.max_N,
            'max_steps': args.max_steps,
            'max_seconds': args.max_seconds,
        },
        'word_rows_checked': word_rows,
        'bijection_verified_through_N': max_residue_level,
        'escape_cutoffs_checked': checked_cutoffs,
        'factor_instances_checked': checked_factors,
        'growth_steps_checked': growth_steps,
        'skipped_after_repetition': skipped_repetition,
        'skipped_without_escape_in_bound': skipped_no_escape,
        'sharp_cutoff_collision_witness': sharp_witness,
        'elapsed_seconds': time.monotonic()-start,
    }
    args.output.write_text(json.dumps(payload, indent=2)+'\n')
    print(json.dumps(payload, indent=2))
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
