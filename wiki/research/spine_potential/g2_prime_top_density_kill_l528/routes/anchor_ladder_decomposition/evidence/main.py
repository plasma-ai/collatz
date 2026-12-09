#!/usr/bin/env python3
"""Exact bounded probe of the anchor-ladder block decomposition.

This is a lead probe, not a proof of SC_HIRC.  It checks the bookkeeping
increment registered on the anchor_ladder_decomposition route:

  S(N) = sum_B A(N)/3 * sum_{j in B, w_j=1, A(j)<A(N)} 1/A(j),

where B ranges over the consecutive-pd blocks (with the two endpoint
fragments included).  On positive integer orbits it also checks, block by
block, the L325(c) odd-clock telescope

  sum_{p=a}^{b-1} 1/R_p = 3*x_0*(P_b-P_a)

and attaches two exact packing prices: an L326 global-P envelope and its
depth>=D stratified variant.  The prices are diagnostics only; probe step
(ii), which asks whether they dominate in the required clock-coupled way,
is deliberately not asserted here.

All arithmetic on the mathematical path is int/Fraction.  Search ranges
are finite command-line parameters.  Exit 0 means every registered
identity passed on the bounded datasets.
"""

from __future__ import annotations

import argparse
import json
import random
import sys
from collections import defaultdict
from fractions import Fraction
from itertools import pairwise
from pathlib import Path
from typing import Any


def v2_int(n: int) -> int:
    """Return the 2-adic valuation of a nonzero integer n."""
    if n == 0:
        raise ValueError('v2(0) is infinite')
    n = abs(n)
    return (n & -n).bit_length() - 1


def v2_fraction(q: Fraction) -> int:
    """Return the 2-adic valuation of a nonzero rational q."""
    return v2_int(q.numerator) - v2_int(q.denominator)


def T_int(x: int) -> int:
    """Return one shortcut Collatz step on integer x."""
    return (3 * x + 1) // 2 if x & 1 else x // 2


def T_fraction(x: Fraction) -> Fraction:
    """Return one 2-adic shortcut Collatz step on an odd-denominator Fraction."""
    # All denominators used here are odd, so 2-adic parity is numerator parity.
    if x.denominator % 2 == 0:
        raise ValueError('expected odd denominator')
    return (3 * x + 1) / 2 if x.numerator & 1 else x / 2


def d3_exact_int(x: int) -> tuple[int, int]:
    """Return D3(x) using the same certified finite horizon as the filed reset probe."""
    if x < 1:
        raise AssertionError(f'expected x >= 1, got {x}')
    if not (3**75 < 2**119):
        raise AssertionError('certified horizon inequality 3^75 < 2^119 failed')
    horizon = 25 * (x + 1).bit_length() // 2 + 1
    best, y = 3 * v2_int(x + 1), x
    for k in range(1, horizon + 1):
        y = T_int(y)
        best = max(best, 3 * v2_int(y + 1) - 2 * k)
    return best, horizon


def classified_integer_prefix(seed: int, steps: int) -> dict[str, Any]:
    """Compute orbit values, exact depths, D3, and pd flags for an integer seed."""
    xs = [seed]
    for _ in range(steps):
        xs.append(T_int(xs[-1]))
    terminal, terminal_horizon = d3_exact_int(xs[-1])
    d3 = [0] * steps + [terminal]
    for k in range(steps - 1, -1, -1):
        d3[k] = max(3 * v2_int(xs[k] + 1), d3[k + 1] - 2)
    depth = [v2_int(x + 1) for x in xs]
    pd = [d3[k] == 3 * depth[k] for k in range(steps + 1)]
    return {
        'kind': 'integer',
        'seed': Fraction(seed),
        'xs': [Fraction(x) for x in xs],
        'depth': depth,
        'd3': d3,
        'pd': pd,
        'terminal_horizon': terminal_horizon,
    }


def classified_capped_prefix(steps: int) -> dict[str, Any]:
    """Build the exact 2-adic period point 1/5 with word (100)^infinity."""
    x = Fraction(1, 5)
    xs = [x]
    for _ in range(steps):
        xs.append(T_fraction(xs[-1]))
    # By phase, the future score maxima are:
    # phase 0: max(3, -2, -4, -3,...) = 3;
    # phase 1: max(0, -2, -1, -6,...) = 0;
    # phase 2: max(0, 1, -4, -6,...) = 1.
    d3_by_phase = (3, 0, 1)
    d3 = [d3_by_phase[k % 3] for k in range(steps + 1)]
    depth = [v2_fraction(q + 1) for q in xs]
    pd = [d3[k] == 3 * depth[k] for k in range(steps + 1)]
    return {
        'kind': 'capped-rational',
        'seed': Fraction(1, 5),
        'xs': xs,
        'depth': depth,
        'd3': d3,
        'pd': pd,
        'terminal_horizon': 'periodic proof',
    }


def A_sequence(xs: list[Fraction]) -> tuple[list[int], list[Fraction]]:
    """Return the parity word and prefix multipliers A_n = 3^odd / 2^n."""
    word = [int(q.numerator & 1) for q in xs[:-1]]
    A = [Fraction(1)]
    odd = 0
    for n, w in enumerate(word, 1):
        odd += w
        A.append(Fraction(3**odd, 2**n))
    return word, A


def frac_token(q: Fraction) -> str:
    """Format an exact Fraction canonically without redundant /1."""
    return str(q.numerator) if q.denominator == 1 else f'{q.numerator}/{q.denominator}'


def ceil_ninth_root(n: int) -> int:
    """Least r with r^9 >= n, integers only."""
    if n <= 1:
        return 1
    lo, hi = 1, 2
    while hi**9 < n:
        hi *= 2
    while lo + 1 < hi:
        mid = (lo + hi) // 2
        if mid**9 >= n:
            hi = mid
        else:
            lo = mid
    return hi


def l326_P_envelope(odd_count: int) -> Fraction:
    """A rational weakening of L326's P_k < 1.552*(3k-2)^(1/9)."""
    if odd_count <= 0:
        return Fraction(1)
    return Fraction(194, 125) * ceil_ninth_root(3 * odd_count - 2)


def first_repeat_cut(xs: list[Fraction]) -> int:
    """Largest time endpoint before the first repeated orbit value."""
    seen = set()
    for k, x in enumerate(xs):
        if x in seen:
            return k
        seen.add(x)
    return len(xs) - 1


def build_odd_clock(record: dict[str, Any], horizon: int) -> dict[str, Any]:
    """Build odd step times and cumulative odd-clock product P through horizon."""
    xs = record['xs']
    word = [int(q.numerator & 1) for q in xs[:horizon]]
    odd_times = [j for j, w in enumerate(word) if w]
    P = [Fraction(1)]
    for j in odd_times:
        P.append(P[-1] * (1 + 1 / (3 * xs[j])))
    return {'odd_times': odd_times, 'P': P}


def depth_stratified_value_bound(
    record: dict[str, Any], odd_times: list[int], depth_cut: int
) -> tuple[Fraction, bool]:
    """Bound sum 1/x: exact shallow part + packing cap for the deep part."""
    xs, depth = record['xs'], record['depth']
    shallow = Fraction(0)
    deep_shell_counts: dict[int, int] = defaultdict(int)
    for j in odd_times:
        x = xs[j]
        if x.denominator != 1:
            raise ValueError('integer packing requested on a rational orbit')
        if depth[j] < depth_cut:
            shallow += 1 / x
        else:
            shell = x.numerator.bit_length() - 1
            deep_shell_counts[shell] += 1
    deep_cap = Fraction(0)
    cap_ok = True
    for shell, count in deep_shell_counts.items():
        # L326-route instrument: at most 2^(shell-D)+1.  Keep it rational
        # when shell < D; integer count <= rational cap is the exact check.
        capacity = Fraction(2**shell, 2**depth_cut) + 1
        cap_ok &= count <= capacity
        deep_cap += capacity * Fraction(1, 2**shell)
    return shallow + deep_cap, cap_ok


def reset_row(record: dict[str, Any], lo: int, hi: int) -> dict[str, Any]:
    """Check the consecutive-pd reset law on block [lo, hi]."""
    genuine = record['pd'][lo] and record['pd'][hi]
    if not genuine:
        return {
            'consecutive_pd': False,
            'reset_seed': None,
            'reset_law_ok': None,
        }
    if any(record['pd'][k] for k in range(lo + 1, hi)):
        return {
            'consecutive_pd': False,
            'reset_seed': None,
            'reset_law_ok': False,
        }
    gap = hi - lo
    seed = record['d3'][lo + 1]
    lhs = 3 * record['depth'][hi]
    rhs = seed + 2 * (gap - 1)
    return {
        'consecutive_pd': True,
        'reset_seed': seed,
        'reset_law_lhs': lhs,
        'reset_law_rhs': rhs,
        'reset_law_ok': lhs == rhs,
    }


def endpoint_blocks(
    record: dict[str, Any],
    word: list[int],
    A: list[Fraction],
    clock: dict[str, Any],
    N: int,
    depth_cut: int,
) -> tuple[Fraction, Fraction, list[dict[str, Any]]]:
    """Decompose S(N) over consecutive-pd blocks and attach L325/L326 checks."""
    xs = record['xs']
    odd_times = clock['odd_times']
    P = clock['P']
    direct = Fraction(0)
    for j in range(N):
        if word[j] and A[j] < A[N]:
            direct += A[N] / (3 * A[j])

    boundaries = [0]
    boundaries += [k for k in range(1, N) if record['pd'][k]]
    boundaries += [N]
    boundaries = sorted(set(boundaries))
    rows = []
    rebuilt = Fraction(0)
    for lo, hi in pairwise(boundaries):
        block_odds = [j for j in odd_times if lo <= j < hi]
        a = sum(1 for j in odd_times if j < lo)
        b = a + len(block_odds)
        q_all = sum((1 / A[j] for j in block_odds), Fraction(0))
        q_sc = sum((1 / A[j] for j in block_odds if A[j] < A[N]), Fraction(0))
        contribution = A[N] * q_sc / 3
        rebuilt += contribution
        telescope = 3 * record['seed'] * (P[b] - P[a])
        row = {
            'lo': lo,
            'hi': hi,
            'gap': hi - lo,
            'odd_count': len(block_odds),
            'reciprocal_A_mass': frac_token(q_all),
            'l325_telescope': frac_token(telescope),
            'l325_ok': q_all == telescope,
            'supercritical_reciprocal_A_mass': frac_token(q_sc),
            'S_block': frac_token(contribution),
        }
        row.update(reset_row(record, lo, hi))
        if record['kind'] == 'integer' and block_odds:
            value_recip = sum((1 / xs[j] for j in block_odds), Fraction(0))
            P_cap = l326_P_envelope(b)
            plain_bound = record['seed'] * P_cap * value_recip
            depth_value_bound, cap_ok = depth_stratified_value_bound(
                record, block_odds, depth_cut
            )
            depth_bound = record['seed'] * P_cap * depth_value_bound
            row.update(
                {
                    'packing_scope': 'distinct integer prefix',
                    'value_reciprocal_mass': frac_token(value_recip),
                    'l326_P_envelope': frac_token(P_cap),
                    'l326_l259_Q_bound': frac_token(plain_bound),
                    'l326_l259_bound_ok': q_all <= plain_bound,
                    f'depth_ge_{depth_cut}_Q_bound': frac_token(depth_bound),
                    'depth_capacity_ok': cap_ok,
                    'depth_bound_ok': q_all <= depth_bound,
                }
            )
        else:
            row['packing_scope'] = (
                'not-applicable: periodic rational control has repeated '
                'noninteger values'
            )
        rows.append(row)
    return direct, rebuilt, rows


def analyze_record(
    label: str,
    record: dict[str, Any],
    requested_steps: int,
    tame_width: int,
    depth_cut: int,
) -> dict[str, Any]:
    """Analyze all tame endpoints of one orbit record and collect failures."""
    word_all, A_all = A_sequence(record['xs'])
    unique_cut = (
        first_repeat_cut(record['xs'])
        if record['kind'] == 'integer'
        else requested_steps
    )
    horizon = min(requested_steps, unique_cut)
    # A one-step fragment has no useful block test.
    if horizon < 2:
        return {
            'label': label,
            'kind': record['kind'],
            'horizon': horizon,
            'skipped': 'prefix repeats before two steps',
        }
    word, A = word_all[:horizon], A_all[: horizon + 1]
    clock = build_odd_clock(record, horizon)
    endpoints = [N for N in range(1, horizon + 1) if A[N] <= 2**tame_width]
    failures = []
    reset_checks = 0
    block_count = 0
    representative = None
    representative_key = None
    for N in endpoints:
        direct, rebuilt, rows = endpoint_blocks(record, word, A, clock, N, depth_cut)
        canonical_direct = frac_token(direct).encode('ascii')
        canonical_rebuilt = frac_token(rebuilt).encode('ascii')
        if canonical_direct != canonical_rebuilt:
            failures.append(
                {
                    'type': 'reassembly',
                    'N': N,
                    'direct': frac_token(direct),
                    'rebuilt': frac_token(rebuilt),
                }
            )
        for row in rows:
            block_count += 1
            if not row['l325_ok']:
                failures.append({'type': 'L325', 'N': N, 'block': row})
            if row['consecutive_pd']:
                reset_checks += 1
                if not row['reset_law_ok']:
                    failures.append({'type': 'reset', 'N': N, 'block': row})
            if row.get('packing_scope') == 'distinct integer prefix':
                if not (
                    row['l326_l259_bound_ok']
                    and row['depth_capacity_ok']
                    and row['depth_bound_ok']
                ):
                    failures.append({'type': 'packing', 'N': N, 'block': row})
        # Print the endpoint with the largest exact S; break ties by latest N.
        key = (direct, N)
        if representative_key is None or key > representative_key:
            representative_key = key
            representative = {
                'N': N,
                'A_N': frac_token(A[N]),
                'S_direct': frac_token(direct),
                'S_rebuilt': frac_token(rebuilt),
                'canonical_bytes_equal': canonical_direct == canonical_rebuilt,
                'blocks': rows,
            }
    return {
        'label': label,
        'kind': record['kind'],
        'seed': frac_token(record['seed']),
        'requested_steps': requested_steps,
        'unique_prefix_horizon': horizon,
        'tame_width': tame_width,
        'tame_endpoints_tested': len(endpoints),
        'blocks_tested': block_count,
        'reset_law_blocks_tested': reset_checks,
        'pd_times_in_horizon': sum(record['pd'][: horizon + 1]),
        'terminal_d3_horizon': record['terminal_horizon'],
        'failures': failures,
        'representative_max_S_endpoint': representative,
    }


def make_large_seeds(count: int, bits: int, rng_seed: int) -> list[int]:
    """Generate deterministic odd seeds around the given bit width."""
    rng = random.Random(rng_seed)
    out = []
    for i in range(count):
        b = bits + i % 17
        out.append((1 << b) | rng.getrandbits(b) | 1)
    return out


def main() -> int:
    """Parse CLI arguments, run the anchor-ladder probe, and report results."""
    ap = argparse.ArgumentParser()
    ap.add_argument('--small-seed-max', type=int, default=255)
    ap.add_argument('--small-steps', type=int, default=128)
    ap.add_argument('--large-seeds', type=int, default=6)
    ap.add_argument('--large-bits', type=int, default=96)
    ap.add_argument('--large-steps', type=int, default=384)
    ap.add_argument('--rng-seed', type=int, default=20260729)
    ap.add_argument('--capped-steps', type=int, default=384)
    ap.add_argument('--tame-width', type=int, default=3)
    ap.add_argument('--depth-cut', type=int, default=3)
    ap.add_argument('--block-table-out', default=None)
    args = ap.parse_args()
    if (
        min(
            args.small_seed_max,
            args.small_steps,
            args.large_seeds,
            args.large_steps,
            args.capped_steps,
        )
        <= 0
    ):
        ap.error('all search bounds must be positive')

    config = vars(args)
    print('CONFIG', json.dumps(config, sort_keys=True))
    print(
        'DATASET NOTE: odd seeds <= small-seed-max are a bounded subset of '
        "L581's least-realizer census; the large seeds reuse the filed reset "
        'probe RNG and scale.'
    )
    summaries = []
    aggregate = {
        'records': 0,
        'tame_endpoints': 0,
        'blocks': 0,
        'reset_blocks': 0,
        'failures': 0,
    }

    small_seeds = list(range(1, args.small_seed_max + 1, 2))
    explicit = [703, 26623]
    all_integer_specs = [
        (f'l581-small-{seed}', seed, args.small_steps) for seed in small_seeds
    ] + [(f'reference-{seed}', seed, args.large_steps) for seed in explicit]
    all_integer_specs += [
        (f'reset-rng-{i:02d}', seed, args.large_steps)
        for i, seed in enumerate(
            make_large_seeds(args.large_seeds, args.large_bits, args.rng_seed)
        )
    ]

    for label, seed, steps in all_integer_specs:
        record = classified_integer_prefix(seed, steps)
        summary = analyze_record(label, record, steps, args.tame_width, args.depth_cut)
        summaries.append(summary)
        aggregate['records'] += 1
        aggregate['tame_endpoints'] += summary.get('tame_endpoints_tested', 0)
        aggregate['blocks'] += summary.get('blocks_tested', 0)
        aggregate['reset_blocks'] += summary.get('reset_law_blocks_tested', 0)
        aggregate['failures'] += len(summary.get('failures', []))

    capped = analyze_record(
        'capped-(100)^inf',
        classified_capped_prefix(args.capped_steps),
        args.capped_steps,
        args.tame_width,
        args.depth_cut,
    )
    summaries.append(capped)
    aggregate['records'] += 1
    aggregate['tame_endpoints'] += capped.get('tame_endpoints_tested', 0)
    aggregate['blocks'] += capped.get('blocks_tested', 0)
    aggregate['reset_blocks'] += capped.get('reset_law_blocks_tested', 0)
    aggregate['failures'] += len(capped.get('failures', []))

    print('AGGREGATE', json.dumps(aggregate, sort_keys=True))
    # Keep the deterministic log reviewable: print all failing records, then
    # one representative small orbit, one large orbit, and the capped control.
    for summary in summaries:
        if summary.get('failures'):
            print('FAILING_RECORD', json.dumps(summary, sort_keys=True))
    representative_labels = {
        'l581-small-27',
        'reference-26623',
        'reset-rng-00',
        'capped-(100)^inf',
    }
    for summary in summaries:
        if summary['label'] in representative_labels:
            print('REPRESENTATIVE', json.dumps(summary, sort_keys=True))

    if args.block_table_out is not None:
        table_path = Path(args.block_table_out)
        table_path.parent.mkdir(parents=True, exist_ok=True)
        table_rows = 0
        with table_path.open('w') as fh:
            for summary in summaries:
                rep = summary.get('representative_max_S_endpoint')
                if not rep:
                    continue
                for block_index, block in enumerate(rep['blocks']):
                    row = {
                        'record': summary['label'],
                        'seed': summary.get('seed'),
                        'endpoint_N': rep['N'],
                        'endpoint_A': rep['A_N'],
                        'endpoint_S': rep['S_direct'],
                        'block_index': block_index,
                        **block,
                    }
                    fh.write(json.dumps(row, sort_keys=True) + '\n')
                    table_rows += 1
        print(
            'BLOCK_TABLE',
            json.dumps({'path': str(table_path), 'rows': table_rows}, sort_keys=True),
        )

    if aggregate['tame_endpoints'] == 0 or aggregate['reset_blocks'] == 0:
        print('OVERALL FAIL: empty decisive test class')
        return 1
    if aggregate['failures']:
        print('OVERALL FAIL')
        return 1
    print(
        'OVERALL PASS: exact block reassembly, L325 telescope, reset law, '
        'and registered packing envelopes all held on the bounded domain'
    )
    return 0


if __name__ == '__main__':
    sys.exit(main())
