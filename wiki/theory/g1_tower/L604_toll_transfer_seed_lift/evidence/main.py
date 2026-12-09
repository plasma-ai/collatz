#!/usr/bin/env python3
"""Evidence for L604 (the toll-transfer seed-lift law).

Exact Python integers only; no floating point. Two legs:

* SCHEDULE LEG -- four explicit parity words (the adjacent-gap
  toll-selected schedules ATS0 and ATS2 with 16 runs from d_0 = 24, a
  rent-style comparison schedule w_R, and a rebuilt tower prefix w*),
  each realized by its least parity-cylinder representative; on every
  complete run pair 1^d 0^g 1^d' the leg checks the positive-term hit
  recurrence 2^(g+d') H' = 3^d H + 2^g - 1, the least-toll-residue
  identity H == r (mod 2^(g+d')), the binary-block repeat equivalence
  (r < 2^g iff bits [g, g+d') of 3^-d repeat its bits [0, d')), the
  exact whole-prefix seed lift
  3^(O_t) M = 2^(t+d) (r + k 2^A) - C_t - 2^t with k >= 0, and the
  seed floor 3^(O_t) M >= 2^(t+d) r - C_t - 2^t.

* RAW-ORBIT LEG -- independent of the schedule leg's closed block
  formulas, brute small-modulus residues: the shortcut-T orbit of
  every odd seed M <= 2001 through a 28-step parity prefix. The leg
  checks the cylinder identity 2^N T^N(M) = 3^(O_N) M + C_N at every
  step, and on every complete run pair the hit recurrence, the
  residue identity (brute residue cross-checked against the closed
  form), the exact seed lift, and the lift dichotomy (H < 2^g iff
  r < 2^g and k = 0; k > 0 forces H > 2^(g+d')) with all four of its
  faces populated; plus the generalized boundary-word form (the odd
  zero carry K0(v), A = h + d') across two-hop windows
  v = 0^g 1^d'' 0^g''.

Mutation contract (--mutation): drop_sign_site deletes the map's +1
(the even-step carry 2^g - 1 disappears), inverse_direction replaces
3^-d by 3^d, modulus_plus_one demands one excess modulus bit. Each
corrupts the claimed residue law and must make the run exit nonzero.

Output (a JSON report) is written only under output/ beside this
script. Expected runtime: about a minute. Exit 0 = green.
"""

from __future__ import annotations

import argparse
import itertools
import json
import os
import sys
import traceback
from collections.abc import Sequence
from dataclasses import dataclass
from functools import cache
from pathlib import Path

MUTATIONS = ('drop_sign_site', 'inverse_direction', 'modulus_plus_one')

OUTPUT_DIR = Path(os.path.dirname(os.path.abspath(__file__))) / 'output'


def ceil_div(a: int, b: int) -> int:
    """Compute ceil div."""
    return -(-a // b)


@cache
def inv3pow_mod2(d: int, exponent: int) -> int:
    """Compute inv3pow mod2."""
    modulus = 1 << exponent
    return pow(pow(3, d, modulus), -1, modulus)


@cache
def toll_residue(d: int, g: int, d_next: int) -> int:
    """Least residue of 3^-d (1-2^g) modulo 2^(g+d_next)."""

    exponent = g + d_next
    modulus = 1 << exponent
    return ((1 - (1 << g)) * inv3pow_mod2(d, exponent)) % modulus


def claimed_toll_residue(
    d: int, g: int, d_next: int, mutation: str | None
) -> tuple[int, int]:
    """Return (claimed residue, claimed exponent), possibly corrupted."""

    exponent = g + d_next
    if mutation == 'modulus_plus_one':
        exponent += 1
    modulus = 1 << exponent
    factor = 1 - (1 << g)
    if mutation == 'drop_sign_site':
        # Delete the +1 which turns the even-step numerator into 2^g-1.
        factor = -(1 << g)
    if mutation == 'inverse_direction':
        inverse = pow(3, d, modulus)
    else:
        inverse = inv3pow_mod2(d, exponent)
    return (factor * inverse) % modulus, exponent


@cache
def shifted_block_repeats(d: int, g: int, d_next: int) -> bool:
    """Whether bits [g,g+d_next) of 3^-d repeat its initial d_next bits."""

    exponent = g + d_next
    u = inv3pow_mod2(d, exponent)
    mask = (1 << d_next) - 1
    return ((u >> g) & mask) == (u & mask)


@dataclass(frozen=True)
class RunSchedule:
    """Define RunSchedule."""

    name: str
    depths: tuple[int, ...]
    gaps: tuple[int, ...]

    def __post_init__(self) -> None:
        """Implement __post_init__."""
        if not (len(self.depths) == len(self.gaps) + 1):
            raise AssertionError('check failed: len(self.depths) == len(self.gaps) + 1')
        if not (all(d >= 1 for d in self.depths)):
            raise AssertionError('check failed: all(d >= 1 for d in self.depths)')
        if not (all(g >= 1 for g in self.gaps)):
            raise AssertionError('check failed: all(g >= 1 for g in self.gaps)')


def build_ats(c: int, d0: int = 24, runs: int = 16) -> RunSchedule:
    """Adjacent-gap toll selector, with base gap ceil(d/4)+c."""

    depths = [d0]
    for _ in range(runs - 1):
        depths.append(ceil_div(4 * depths[-1], 3))
    gaps: list[int] = []
    for d, d_next in itertools.pairwise(depths):
        base = ceil_div(d, 4) + c
        c0 = toll_residue(d, base, d_next) < (1 << base)
        c1 = toll_residue(d, base + 1, d_next) < (1 << (base + 1))
        # Exact adjacent-gap lemma.  Both failures would force
        # 3^d == -1 (mod 8), impossible.
        if c0 and c1:
            raise AssertionError(('adjacent activity lemma failed', d, base))
        gaps.append(base + int(c0))
    return RunSchedule(f'ATS{c}', tuple(depths), tuple(gaps))


def build_wr(runs: int = 16) -> RunSchedule:
    """Compute build wr."""
    depths = [8]
    for _ in range(runs - 1):
        depths.append(ceil_div(6 * depths[-1], 5))
    gaps = [ceil_div(3 * d, 10) for d in depths[:-1]]
    return RunSchedule('w_R', tuple(depths), tuple(gaps))


def wstar_window(L: int, kappa: int) -> list[int]:
    """Compute wstar window."""
    if not (kappa >= 8 and kappa < 3 * L):
        raise AssertionError('check failed: kappa >= 8 and 3 * L > kappa')
    u = 3 * L
    depths: list[int] = []
    while u > kappa:
        D = (u - 3) // 5
        if not (D >= 1):
            raise AssertionError('check failed: D >= 1')
        depths.append(D)
        u = u - 2 * D - 2
    out = [0]
    for D in reversed(depths):
        out.extend([1] * D)
        out.append(0)
    return out


def build_wstar(blocks: int = 5) -> list[int]:
    """Compute build wstar."""
    out: list[int] = []
    for i in range(1, blocks + 1):
        L = 1 << (i + 4)
        kappa = 25 * (i + 1)
        out.extend(wstar_window(L, kappa))
        out.extend([1] * L)
    return out


def cylinder_data(bits: Sequence[int]) -> tuple[int, int]:
    """Compute cylinder data."""
    C = 0
    odd_cnt = 0
    for n, bit in enumerate(bits):
        if bit:
            C = 3 * C + (1 << n)
            odd_cnt += 1
    return C, odd_cnt


def least_prefix_representative(bits: Sequence[int]) -> int:
    """Compute least prefix representative."""
    N = len(bits)
    if not (N >= 1):
        raise AssertionError('check failed: N >= 1')
    C, odd_cnt = cylinder_data(bits)
    modulus = 1 << N
    return (-C * pow(pow(3, odd_cnt, modulus), -1, modulus)) % modulus


def replay_prefix(seed: int, bits: Sequence[int]) -> None:
    """Compute replay prefix."""
    x = seed
    for n, bit in enumerate(bits):
        if not ((x & 1) == bit):
            raise AssertionError(('parity mismatch', n, bit, x & 1))
        x = (3 * x + 1) // 2 if bit else x // 2


def parse_runs(bits: Sequence[int]) -> list[tuple[int, int, int]]:
    """Return (start, one-run length, following zero-run length)."""

    runs: list[tuple[int, int, int]] = []
    n = 0
    N = len(bits)
    while n < N:
        if bits[n] == 0:
            n += 1
            continue
        start = n
        while n < N and bits[n] == 1:
            n += 1
        d = n - start
        z = n
        while n < N and bits[n] == 0:
            n += 1
        g = n - z
        runs.append((start, d, g))
    return runs


def check_pair(
    name: str,
    t: int,
    d: int,
    g: int,
    d_next: int,
    H: int,
    H_next: int,
    seed: int,
    O_t: int,
    C_t: int,
    mutation: str | None,
) -> bool:
    """One run pair: hit recurrence, residue, seed lift, floor.

    Returns whether the pair is toll-active (r >= 2^g).
    """

    if not (H & 1):
        raise AssertionError('check failed: H & 1')
    numerator = pow(3, d) * H + (1 << g) - 1
    # H_next can be even only for the final run, whose following zero is
    # outside the finite prefix; the positive-term identity still holds.
    if not (numerator == (1 << (g + d_next)) * H_next):
        raise AssertionError('check failed: numerator == (1 << (g + d_next)) * H_next')
    claimed_r, exponent = claimed_toll_residue(d, g, d_next, mutation)
    if not (H % (1 << exponent) == claimed_r):
        raise AssertionError(
            (
                'toll residue mismatch',
                name,
                t,
                mutation,
            )
        )
    baseline_r = toll_residue(d, g, d_next)
    modulus = 1 << (g + d_next)
    if not ((H - baseline_r) % modulus == 0):
        raise AssertionError('check failed: (H - baseline_r) % modulus == 0')
    k = (H - baseline_r) // modulus
    if not (k >= 0):
        raise AssertionError('check failed: k >= 0')
    if not (
        pow(3, O_t) * seed
        == (1 << (t + d)) * (baseline_r + k * modulus) - C_t - (1 << t)
    ):
        raise AssertionError(
            'check failed: pow(3, O_t) * seed == (1 << (t + d)) * (baseline_r + k * modulus) - C_t - (1 << t)'
        )
    # The seed floor of the statement, without division.
    if not (pow(3, O_t) * seed >= (1 << (t + d)) * baseline_r - C_t - (1 << t)):
        raise AssertionError(
            'check failed: pow(3, O_t) * seed >= (1 << (t + d)) * baseline_r - C_t - (1 << t)'
        )
    if not ((baseline_r < (1 << g)) == shifted_block_repeats(d, g, d_next)):
        raise AssertionError(
            'check failed: (baseline_r < (1 << g)) == shifted_block_repeats(d, g, d_next)'
        )
    return baseline_r >= (1 << g)


def verify_generic_word(
    name: str, bits: Sequence[int], mutation: str | None
) -> dict[str, int | str]:
    """Check toll and hit identities on every complete consecutive run pair."""

    seed = least_prefix_representative(bits)
    if not (seed > 0):
        raise AssertionError('check failed: seed > 0')
    replay_prefix(seed, bits)
    parsed = parse_runs(bits)
    x = seed
    states: dict[int, int] = {}
    cylinder_states: dict[int, tuple[int, int]] = {}
    C = 0
    odd_cnt = 0
    P3 = 1
    for n, bit in enumerate(bits):
        if bit and (n == 0 or bits[n - 1] == 0):
            states[n] = x
            cylinder_states[n] = (odd_cnt, C)
        if not ((1 << n) * x == P3 * seed + C):
            raise AssertionError('check failed: (1 << n) * x == P3 * seed + C')
        x = (3 * x + 1) // 2 if bit else x // 2
        if bit:
            C = 3 * C + (1 << n)
            odd_cnt += 1
            P3 *= 3

    checked = 0
    active = 0
    for (t, d, g), (t_next, d_next, _) in itertools.pairwise(parsed):
        if g == 0 or t_next != t + d + g:
            continue
        H = (states[t] + 1) >> d
        H_next = (states[t_next] + 1) >> d_next
        O_t, C_t = cylinder_states[t]
        active += int(
            check_pair(name, t, d, g, d_next, H, H_next, seed, O_t, C_t, mutation)
        )
        checked += 1
    if not (checked > 0):
        raise AssertionError('check failed: checked > 0')
    return {
        'name': name,
        'word_length': len(bits),
        'least_seed_bits': seed.bit_length(),
        'run_pairs_checked': checked,
        'toll_active_pairs': active,
    }


def run_start_states(schedule: RunSchedule) -> list[tuple[int, int, int]]:
    """Return (t_i,O_i,C_i) using closed exact block updates."""

    states: list[tuple[int, int, int]] = []
    t = 0
    odd_cnt = 0
    C = 0
    for i, d in enumerate(schedule.depths):
        states.append((t, odd_cnt, C))
        p3 = pow(3, d)
        C = p3 * C + (1 << t) * (p3 - (1 << d))
        odd_cnt += d
        t += d
        if i < len(schedule.gaps):
            t += schedule.gaps[i]
    return states


def representative_from_cylinder(N: int, C: int, odd_cnt: int) -> int:
    """Compute representative from cylinder."""
    modulus = 1 << N
    return (-C * pow(pow(3, odd_cnt, modulus), -1, modulus)) % modulus


def cylinder_after_run(t: int, odd_cnt: int, C: int, d: int) -> tuple[int, int, int]:
    """Compute cylinder after run."""
    p3 = pow(3, d)
    return (
        t + d,
        odd_cnt + d,
        p3 * C + (1 << t) * (p3 - (1 << d)),
    )


def verify_schedule_word(
    schedule: RunSchedule, mutation: str | None
) -> dict[str, int | str]:
    """Closed-block version of verify_generic_word for long schedules."""

    states = run_start_states(schedule)
    t_last, O_last, C_last = states[-1]
    N, O_end, C_end = cylinder_after_run(t_last, O_last, C_last, schedule.depths[-1])
    seed = representative_from_cylinder(N, C_end, O_end)
    if not (seed > 0):
        raise AssertionError('check failed: seed > 0')

    checked = 0
    active = 0
    for i, (d, g, d_next) in enumerate(
        zip(schedule.depths, schedule.gaps, schedule.depths[1:])
    ):
        t, odd_cnt, C = states[i]
        t_next, O_next, C_next = states[i + 1]
        numerator = pow(3, odd_cnt) * seed + C
        if not (numerator % (1 << t) == 0):
            raise AssertionError('check failed: numerator % (1 << t) == 0')
        x = numerator >> t
        if not ((x + 1) % (1 << d) == 0):
            raise AssertionError('check failed: (x + 1) % (1 << d) == 0')
        H = (x + 1) >> d
        numerator_next = pow(3, O_next) * seed + C_next
        if not (numerator_next % (1 << t_next) == 0):
            raise AssertionError('check failed: numerator_next % (1 << t_next) == 0')
        x_next = numerator_next >> t_next
        if not ((x_next + 1) % (1 << d_next) == 0):
            raise AssertionError('check failed: (x_next + 1) % (1 << d_next) == 0')
        H_next = (x_next + 1) >> d_next
        active += int(
            check_pair(
                schedule.name, t, d, g, d_next, H, H_next, seed, odd_cnt, C, mutation
            )
        )
        checked += 1
    if not (checked == len(schedule.gaps)):
        raise AssertionError('check failed: checked == len(schedule.gaps)')
    return {
        'name': schedule.name,
        'word_length': N,
        'least_seed_bits': seed.bit_length(),
        'run_pairs_checked': checked,
        'toll_active_pairs': active,
    }


@cache
def brute_residue(d: int, g: int, d_next: int) -> int:
    """Least odd residue found by brute search, independent of inverses."""

    modulus = 1 << (g + d_next)
    carry = (1 << g) - 1
    p3 = pow(3, d)
    for h in range(1, modulus, 2):
        if (p3 * h + carry) % modulus == 0:
            return h
    raise AssertionError('odd residue not found')


def parity_prefix(seed: int, length: int) -> tuple[list[int], list[int]]:
    """Compute parity prefix."""
    bits: list[int] = []
    values = [seed]
    x = seed
    for _ in range(length):
        bit = x & 1
        bits.append(bit)
        x = (3 * x + 1) // 2 if bit else x // 2
        values.append(x)
    return bits, values


def zero_carry(v: Sequence[int]) -> tuple[int, int]:
    """Return (K0(v), number of ones) for a boundary word v (v[0] = 0)."""

    if not (v and v[0] == 0):
        raise AssertionError('check failed: v and v[0] == 0')
    C = 0
    b = 0
    for n, bit in enumerate(v):
        if bit:
            C = 3 * C + (1 << n)
            b += 1
    return C + (1 << len(v)) - pow(3, b), b


def raw_orbit_audit(max_seed: int = 2001, prefix: int = 28) -> dict[str, object]:
    """Real-orbit leg: cylinder identity, hit, residue, lift, dichotomy."""

    orbit_pairs = 0
    two_hop_pairs = 0
    lift_strata = {
        'inactive_k0': 0,
        'active_k0': 0,
        'inactive_kpos': 0,
        'active_kpos': 0,
    }
    for seed in range(1, max_seed + 1, 2):
        bits, values = parity_prefix(seed, prefix)
        # Build cylinder data at every time directly, independently of the
        # schedule leg's closed block formulas.
        C = 0
        odd_cnt = 0
        cylinder = [(0, 0)]
        for n, bit in enumerate(bits):
            if not ((1 << n) * values[n] == pow(3, odd_cnt) * seed + C):
                raise AssertionError(
                    'check failed: (1 << n) * values[n] == pow(3, O) * seed + C'
                )
            if bit:
                C = 3 * C + (1 << n)
                odd_cnt += 1
            cylinder.append((odd_cnt, C))
        runs = parse_runs(bits)
        complete = [
            (t, d, g, dn)
            for (t, d, g), (tn, dn, gn) in itertools.pairwise(runs)
            # The following zero makes the next depth exact and avoids
            # horizon ambiguity in this leg.
            if g >= 1 and gn >= 1 and tn == t + d + g
        ]
        for t, d, g, d_next in complete:
            if g + d_next > 16:
                continue
            H = (values[t] + 1) >> d
            if not (values[t] + 1 == (1 << d) * H and H & 1):
                raise AssertionError(
                    'check failed: values[t] + 1 == (1 << d) * H and H & 1'
                )
            H_next = (values[t + d + g] + 1) >> d_next
            r = brute_residue(d, g, d_next)
            if not (r == toll_residue(d, g, d_next)):
                raise AssertionError('check failed: r == toll_residue(d, g, d_next)')
            modulus = 1 << (g + d_next)
            if not (pow(3, d) * H + (1 << g) - 1 == modulus * H_next):
                raise AssertionError(
                    'check failed: pow(3, d) * H + (1 << g) - 1 == modulus * H_next'
                )
            if not (H % modulus == r):
                raise AssertionError('check failed: H % modulus == r')
            k = (H - r) // modulus
            if not (k >= 0):
                raise AssertionError('check failed: k >= 0')
            activity = 'active' if r >= (1 << g) else 'inactive'
            lift = 'kpos' if k > 0 else 'k0'
            lift_strata[f'{activity}_{lift}'] += 1
            # Exact orbit-state/word-toll dichotomy: a failure of the
            # g-bit floor is precisely an inactive least lift.  Positive
            # quotient lifts jump by the full modulus.
            if not (((1 << g) > H) == (r < (1 << g) and k == 0)):
                raise AssertionError(
                    'check failed: (H < (1 << g)) == (r < (1 << g) and k == 0)'
                )
            if k > 0:
                if not (modulus < H and r + modulus <= H):
                    raise AssertionError(
                        'check failed: H > modulus and H >= r + modulus'
                    )
            O_t, C_t = cylinder[t]
            if not (
                pow(3, O_t) * seed
                == (1 << (t + d)) * (r + k * modulus) - C_t - (1 << t)
            ):
                raise AssertionError(
                    'check failed: pow(3, O_t) * seed == (1 << (t + d)) * (r + k * modulus) - C_t - (1 << t)'
                )
            orbit_pairs += 1
        # Generalized boundary-word form across two-hop windows: the
        # boundary word v = 0^g 1^d'' 0^g'' with its odd zero carry K0(v).
        for (t, d, g), (t1, d1, g1), (t2, d2, _) in zip(runs, runs[1:], runs[2:]):
            if g == 0 or g1 == 0 or t1 != t + d + g or t2 != t1 + d1 + g1:
                continue
            v = [0] * g + [1] * d1 + [0] * g1
            h = len(v)
            A = h + d2
            if A > 22:
                continue
            K0, b = zero_carry(v)
            if not (K0 & 1):
                raise AssertionError('check failed: K0 & 1')
            H = (values[t] + 1) >> d
            H2 = (values[t2] + 1) >> d2
            if not (pow(3, d + b) * H + K0 == (1 << A) * H2):
                raise AssertionError(
                    'check failed: pow(3, d + b) * H + K0 == (1 << A) * H2'
                )
            modulus = 1 << A
            r_v = (-K0 * pow(pow(3, d + b, modulus), -1, modulus)) % modulus
            if not (H % modulus == r_v):
                raise AssertionError('check failed: H % modulus == r_v')
            k = (H - r_v) // modulus
            if not (k >= 0):
                raise AssertionError('check failed: k >= 0')
            O_t, C_t = cylinder[t]
            if not (
                pow(3, O_t) * seed
                == (1 << (t + d)) * (r_v + k * modulus) - C_t - (1 << t)
            ):
                raise AssertionError(
                    'check failed: pow(3, O_t) * seed == (1 << (t + d)) * (r_v + k * modulus) - C_t - (1 << t)'
                )
            two_hop_pairs += 1

    if not (orbit_pairs > 500):
        raise AssertionError('check failed: orbit_pairs > 500')
    if not (two_hop_pairs > 100):
        raise AssertionError('check failed: two_hop_pairs > 100')
    if not (all(count > 0 for count in lift_strata.values())):
        raise AssertionError(
            'check failed: all(count > 0 for count in lift_strata.values())'
        )
    return {
        'odd_seeds': (max_seed + 1) // 2,
        'prefix_length': prefix,
        'raw_orbit_pairs': orbit_pairs,
        'two_hop_boundary_pairs': two_hop_pairs,
        'lift_strata': lift_strata,
    }


def run(mutation: str | None) -> dict[str, object]:
    """Compute run."""
    result: dict[str, object] = {
        'arithmetic': 'exact Python integers; no floating point',
        'mutation': mutation,
        'schedule_words': [
            verify_schedule_word(build_ats(0), mutation),
            verify_schedule_word(build_ats(2), mutation),
            verify_schedule_word(build_wr(), mutation),
            verify_generic_word('w*', build_wstar(), mutation),
        ],
    }
    result['raw_orbit_audit'] = raw_orbit_audit()
    return result


def write_json(path: Path, payload: dict[str, object]) -> None:
    """Compute write json."""
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(payload, indent=2, sort_keys=True) + '\n')


def main(argv: Sequence[str] | None = None) -> int:
    """Run the evidence verification suite."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        '--output',
        type=Path,
        default=OUTPUT_DIR,
        help='output directory (default: output/ beside this script)',
    )
    parser.add_argument('--mutation', choices=MUTATIONS)
    args = parser.parse_args(argv)
    name = f'mutation_{args.mutation}.json' if args.mutation else 'report.json'
    try:
        payload = run(args.mutation)
    except Exception as exc:  # mutation artifacts must record why they fired
        payload = {
            'status': 'mutation_fired' if args.mutation else 'failure',
            'mutation': args.mutation,
            'exception_type': type(exc).__name__,
            'message': str(exc),
            'traceback': traceback.format_exc(),
        }
        write_json(args.output / name, payload)
        print(json.dumps(payload, sort_keys=True), file=sys.stderr)
        return 1
    payload['status'] = 'baseline_passed'
    write_json(args.output / name, payload)
    audit = payload['raw_orbit_audit']
    print(
        'PASS: L604 toll-transfer seed-lift evidence green '
        f'(4 schedule words, {audit["raw_orbit_pairs"]} raw orbit pairs, '
        f'{audit["two_hop_boundary_pairs"]} two-hop boundary pairs)'
    )
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
