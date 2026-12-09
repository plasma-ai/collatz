#!/usr/bin/env python3
"""Exact bounded tabulation of the proposed anchor-pair elimination coupling.

The raw proposed form is

  E = (3^o - 2^ell) x_s + 2^ell Gamma_{s->s'}
    = 2^ell (x_{s'} - x_s).

For consecutive shallow-pd anchors this script tabulates:

  * the local supercritical bank b and global delta-nu;
  * v2(E), and the normalized excess v2(E)-ell;
  * the S-unit conductor |3^o-2^ell|;
  * an exact integral tame defect.

It runs on bounded genuine integer orbits and on both registered word
surrogates.  Mathematical arithmetic is int/Fraction only.  The output table
is deterministic TSV.  Exit 0 means the identities and the probe's internal
controls worked; the printed ROUTE_PROBE verdict may still be a falsification.
"""

from __future__ import annotations

import argparse
import csv
import itertools
import json
import random
import sys
from collections import Counter, defaultdict
from fractions import Fraction
from pathlib import Path

INF = None


def v2_int(n: int) -> int:
    """Return the 2-adic valuation of nonzero integer ``n``."""
    if n == 0:
        raise ValueError('v2(0)')
    n = abs(n)
    return (n & -n).bit_length() - 1


def v2_fraction(q: Fraction) -> int | None:
    """Return the 2-adic valuation of ``q``, or ``INF`` when ``q == 0``."""
    if q == 0:
        return INF
    return v2_int(q.numerator) - v2_int(q.denominator)


def vtoken(v: int | None) -> str:
    """Format a 2-adic valuation token as decimal or ``'inf'``."""
    return 'inf' if v is INF else str(v)


def vge(v: int | None, n: int) -> bool:
    """Return whether valuation ``v`` (possibly infinite) is at least ``n``."""
    return True if v is INF else v >= n


def T_int(x: int) -> int:
    """Return one shortcut Collatz step on integer ``x``."""
    return (3 * x + 1) // 2 if x & 1 else x // 2


def T_fraction(x: Fraction) -> Fraction:
    """Return one shortcut Collatz step on an odd-denominator Fraction."""
    if x.denominator % 2 == 0:
        raise ValueError('expected odd denominator')
    return (3 * x + 1) / 2 if x.numerator & 1 else x / 2


def d3_exact_int(x: int) -> tuple[int, int]:
    """Return exact ``(D3(x), horizon)`` via the certified horizon bound."""
    if 3**75 >= 2**119:
        raise AssertionError('3**75 < 2**119 failed')
    horizon = 25 * (x + 1).bit_length() // 2 + 1
    best, y = 3 * v2_int(x + 1), x
    for k in range(1, horizon + 1):
        y = T_int(y)
        best = max(best, 3 * v2_int(y + 1) - 2 * k)
    return best, horizon


def classify_integer(seed: int, steps: int) -> dict:
    """Trace an integer orbit and classify exact depth and pd positions."""
    xs = [seed]
    for _ in range(steps):
        xs.append(T_int(xs[-1]))
    terminal, terminal_horizon = d3_exact_int(xs[-1])
    d3 = [0] * steps + [terminal]
    for k in range(steps - 1, -1, -1):
        d3[k] = max(3 * v2_int(xs[k] + 1), d3[k + 1] - 2)
    depth = [v2_int(x + 1) for x in xs]
    return {
        'xs': [Fraction(x) for x in xs],
        'word': [x & 1 for x in xs[:-1]],
        'depth': depth,
        'pd': [d3[k] == 3 * depth[k] for k in range(steps + 1)],
        'terminal_horizon': terminal_horizon,
    }


def exact_mechanical_word(length: int) -> tuple[list[int], int]:
    """L581 schedule, generated with integer power comparisons only."""
    # Generate enough from n=0 to locate the first 11 and retain `length`.
    e = []
    j, p3 = 0, 1
    for n in range(length + 128):
        p2 = 1 << n
        while p3 * 3 <= p2:
            p3 *= 3
            j += 1
        e.append(j)
    raw = [e[n + 1] - e[n] for n in range(len(e) - 1)]
    shift = next(k for k in range(len(raw) - 1) if raw[k : k + 2] == [1, 1])
    return raw[shift : shift + length], shift


def least_realizer_from_word(word: list[int]) -> int:
    """Least positive representative of the exact parity class mod 2^N."""
    N = len(word)
    modulus = 1 << N
    total = 0
    inv3 = pow(3, -1, modulus)
    inv3_power = inv3
    for a, bit in enumerate(word):
        if bit:
            total = (total + (1 << a) * inv3_power) % modulus
            inv3_power = (inv3_power * inv3) % modulus
    residue = (-total) % modulus
    return modulus if residue == 0 else residue


def word_depth_pd(word: list[int], analysis_steps: int) -> tuple[list[int], list[bool]]:
    """Exact on the analysis prefix when the supplied tail margin is adequate."""
    depth = [0] * len(word)
    run = 0
    for k in range(len(word) - 1, -1, -1):
        run = run + 1 if word[k] else 0
        depth[k] = run
    # Include the terminal point with depth zero; the caller supplies a margin
    # longer than 3*max_depth/2, so omitted later scores cannot propagate back
    # to any analyzed position.
    d3 = [0] * (len(word) + 1)
    for k in range(len(word) - 1, -1, -1):
        d3[k] = max(3 * depth[k], d3[k + 1] - 2)
    if len(word) - analysis_steps <= 3 * max(depth, default=0) // 2 + 2:
        raise ValueError('word-classification tail margin is not certified')
    return depth[: analysis_steps + 1], [
        d3[k] == 3 * (depth[k] if k < len(depth) else 0)
        for k in range(analysis_steps + 1)
    ]


def classify_mechanical(steps: int, margin: int) -> tuple[dict, dict]:
    """Build and classify the mechanical L581 word surrogate and its least realizer."""
    word_full, shift = exact_mechanical_word(steps + margin)
    x0 = least_realizer_from_word(word_full)
    xs = [x0]
    for _ in range(steps):
        xs.append(T_int(xs[-1]))
    if [x & 1 for x in xs[:-1]] != word_full[:steps]:
        raise AssertionError('mechanical realizer mismatch')
    depth, pd = word_depth_pd(word_full, steps)
    return (
        {
            'xs': [Fraction(x) for x in xs],
            'word': word_full[:steps],
            'depth': depth,
            'pd': pd,
            'terminal_horizon': f'word proof, margin={margin}',
        },
        {'shift': shift, 'realizer_bits': x0.bit_length(), 'precision': steps + margin},
    )


def classify_capped(steps: int, margin: int) -> dict:
    """Build and classify the periodic ``(100)^inf`` capped surrogate."""
    word_full = ([1, 0, 0] * ((steps + margin + 2) // 3))[: steps + margin]
    xs = [Fraction(1, 5)]
    for _ in range(steps):
        xs.append(T_fraction(xs[-1]))
    depth, pd = word_depth_pd(word_full, steps)
    return {
        'xs': xs,
        'word': word_full[:steps],
        'depth': depth,
        'pd': pd,
        'terminal_horizon': 'exact periodic word proof',
    }


def first_repeat_cut(xs: list[Fraction]) -> int:
    """Return the index of the first repeated state, or ``len(xs) - 1``."""
    seen = set()
    for k, x in enumerate(xs):
        if x in seen:
            return k
        seen.add(x)
    return len(xs) - 1


def A_sequence(word: list[int]) -> list[Fraction]:
    """Return the exact prefix ratio sequence ``3^(O_n) / 2^n``."""
    out = [Fraction(1)]
    odd = 0
    for n, w in enumerate(word, 1):
        odd += w
        out.append(Fraction(3**odd, 2**n))
    return out


def nu_at(word: list[int], A: list[Fraction], N: int) -> int:
    """Return the global bank count ``nu(N)`` at position ``N``."""
    return sum(1 for j in range(N) if word[j] and A[j] < A[N])


def ceil_log2_ratio(num: int, den: int) -> int:
    """Least integer z (possibly negative) such that num <= den*2^z."""
    if num <= 0 or den <= 0:
        raise ValueError
    z = num.bit_length() - den.bit_length()

    def holds(k: int) -> bool:
        return num <= den * (1 << k) if k >= 0 else num * (1 << (-k)) <= den

    while not holds(z):
        z += 1
    while holds(z - 1):
        z -= 1
    return z


def pair_rows(
    source: str,
    record: dict,
    steps: int,
    V: int,
    endpoint_width: int,
    truncate_repeat: bool,
) -> tuple[list[dict], dict]:
    """Tabulate consecutive shallow-pd anchor pairs for one trajectory record."""
    horizon = min(steps, first_repeat_cut(record['xs'])) if truncate_repeat else steps
    word = record['word'][:horizon]
    xs = record['xs'][: horizon + 1]
    A = A_sequence(word)
    nu = [nu_at(word, A, n) for n in range(horizon + 1)]
    anchors = [
        k for k in range(horizon + 1) if record['pd'][k] and record['depth'][k] <= V
    ]
    rows = []
    wrong_form_control_fired = False
    for s, sp in itertools.pairwise(anchors):
        ell = sp - s
        o = sum(word[s:sp])
        gamma = xs[sp] - Fraction(3**o, 2**ell) * xs[s]
        E = (3**o - 2**ell) * xs[s] + 2**ell * gamma
        rhs = 2**ell * (xs[sp] - xs[s])
        identity_ok = rhs == E
        excess = v2_fraction(xs[sp] - xs[s])
        raw_v = v2_fraction(E)
        if raw_v is not INF and excess is not INF and raw_v != ell + excess:
            identity_ok = False
        local_bank = sum(1 for j in range(s, sp) if word[j] and A[j] < A[sp])
        delta_nu = nu[sp] - nu[s]
        conductor = abs(3**o - 2**ell)
        signed_defect = ceil_log2_ratio(3**o, 2**ell)
        tame_defect = max(0, signed_defect - endpoint_width)
        wrong_E = (3**o - 2**ell) * xs[s] + gamma
        if wrong_E != rhs:
            wrong_form_control_fired = True
        rows.append(
            {
                'source': source,
                's': s,
                'sp': sp,
                'ell': ell,
                'odd_steps': o,
                'depth_s': record['depth'][s],
                'depth_sp': record['depth'][sp],
                'local_bank': local_bank,
                'delta_nu': delta_nu,
                'v2_E': raw_v,
                'v2_excess': excess,
                'conductor': conductor,
                'signed_tame_defect': signed_defect,
                'tame_defect_over_width': tame_defect,
                'pair_multiplier_tame': tame_defect == 0,
                'identity_ok': identity_ok,
                # This is the literal raw growth test.  Since local_bank <= ell
                # and v2(E) >= ell for integral/odd-denominator endpoints, it
                # is expected to expose a word-level tautology.
                'raw_floor_v2E_ge_bank': vge(raw_v, local_bank),
                'normalized_floor_excess_ge_bank': vge(excess, local_bank),
            }
        )
    return rows, {
        'source': source,
        'horizon': horizon,
        'anchors': len(anchors),
        'pairs': len(rows),
        'wrong_form_control_fired': wrong_form_control_fired,
        'terminal_horizon': record['terminal_horizon'],
    }


def ordered_value(v: int | None) -> tuple[int, int]:
    """Return a total-order key placing ``INF`` above all finite integers."""
    return (1, 0) if v is INF else (0, v)


def conditional_table(rows: list[dict]) -> list[dict]:
    """Summarize normalized excess statistics conditioned on ``local_bank >= m``."""
    if not rows:
        return []
    max_bank = max(r['local_bank'] for r in rows)
    out = []
    for m in range(max_bank + 1):
        eligible = [r for r in rows if r['local_bank'] >= m]
        if not eligible:
            continue
        excess_values = [r['v2_excess'] for r in eligible]
        finite = [v for v in excess_values if v is not INF]
        out.append(
            {
                'bank_at_least': m,
                'count': len(eligible),
                'min_excess': 'inf' if not finite else min(finite),
                'max_excess': (
                    'inf' if any(v is INF for v in excess_values) else max(finite)
                ),
                'normalized_ge_bank_count': sum(
                    r['normalized_floor_excess_ge_bank'] for r in eligible
                ),
            }
        )
    return out


def kendall_counts(rows: list[dict]) -> dict:
    """Compute exact Kendall concordance counts between bank and excess."""
    cells = Counter((r['local_bank'], ordered_value(r['v2_excess'])) for r in rows)
    items = list(cells.items())
    concordant = discordant = tied = 0
    for i, ((b1, e1), c1) in enumerate(items):
        tied += c1 * (c1 - 1) // 2
        for (b2, e2), c2 in items[i + 1 :]:
            if b1 == b2 or e1 == e2:
                tied += c1 * c2
            elif (b1 < b2) == (e1 < e2):
                concordant += c1 * c2
            else:
                discordant += c1 * c2
    return {
        'concordant': concordant,
        'discordant': discordant,
        'ties': tied,
        'tau_numerator': concordant - discordant,
    }


def row_for_tsv(row: dict) -> dict:
    """Format one anchor-pair row for deterministic TSV output."""
    out = dict(row)
    out['v2_E'] = vtoken(out['v2_E'])
    out['v2_excess'] = vtoken(out['v2_excess'])
    for k, v in list(out.items()):
        if isinstance(v, bool):
            out[k] = int(v)
    return out


def make_large_seeds(count: int, bits: int, rng_seed: int) -> list[int]:
    """Generate deterministic odd large integer test seeds."""
    rng = random.Random(rng_seed)
    out = []
    for i in range(count):
        b = bits + i % 17
        out.append((1 << b) | rng.getrandbits(b) | 1)
    return out


def main() -> int:
    """Run the anchor-pair elimination coupling tabulation and controls."""
    ap = argparse.ArgumentParser()
    ap.add_argument('--small-seed-max', type=int, default=1023)
    ap.add_argument('--small-steps', type=int, default=256)
    ap.add_argument('--large-seeds', type=int, default=8)
    ap.add_argument('--large-bits', type=int, default=96)
    ap.add_argument('--large-steps', type=int, default=512)
    ap.add_argument('--rng-seed', type=int, default=20260729)
    ap.add_argument('--word-horizons', default='256,512')
    ap.add_argument('--word-margin', type=int, default=24)
    ap.add_argument('--capped-steps', type=int, default=1024)
    ap.add_argument('--V', type=int, default=2)
    ap.add_argument('--W', type=int, default=2)
    ap.add_argument('--table-out', default=None)
    args = ap.parse_args()
    horizons = [int(x) for x in args.word_horizons.split(',') if x]
    if (
        min(
            args.small_seed_max,
            args.small_steps,
            args.large_seeds,
            args.large_steps,
            args.word_margin,
            args.capped_steps,
        )
        <= 0
        or not horizons
    ):
        ap.error('all search bounds must be positive and horizons nonempty')
    endpoint_width = args.W + 1
    print('CONFIG', json.dumps(vars(args), sort_keys=True))
    print(
        'OPERATIONALIZATION: anchors are successive exact pd times of depth<=V '
        '(word-pd for the two surrogates); bank is the number of odd j in '
        "[s,s') with A(j)<A(s'); tame defect is max(0,ceil(log2(3^o/2^ell))"
        '-(W+1)), computed by integer comparisons.'
    )

    rows: list[dict] = []
    source_summaries = []
    for seed in range(1, args.small_seed_max + 1, 2):
        rec = classify_integer(seed, args.small_steps)
        r, s = pair_rows(
            'integer-small',
            rec,
            args.small_steps,
            args.V,
            endpoint_width,
            truncate_repeat=True,
        )
        rows.extend(r)
        source_summaries.append(s)
    for seed in make_large_seeds(args.large_seeds, args.large_bits, args.rng_seed):
        rec = classify_integer(seed, args.large_steps)
        r, s = pair_rows(
            'integer-large',
            rec,
            args.large_steps,
            args.V,
            endpoint_width,
            truncate_repeat=True,
        )
        rows.extend(r)
        source_summaries.append(s)
    mechanical_meta = []
    for H in horizons:
        rec, meta = classify_mechanical(H, args.word_margin)
        source = f'word-mechanical-H{H}'
        r, s = pair_rows(source, rec, H, args.V, endpoint_width, truncate_repeat=False)
        rows.extend(r)
        source_summaries.append(s)
        mechanical_meta.append({'source': source, **meta})
    capped = classify_capped(args.capped_steps, args.word_margin)
    r, s = pair_rows(
        'word-capped-(100)^inf',
        capped,
        args.capped_steps,
        args.V,
        endpoint_width,
        truncate_repeat=False,
    )
    rows.extend(r)
    source_summaries.append(s)

    if not rows:
        print('OVERALL FAIL: no anchor pairs')
        return 1
    if args.table_out is not None:
        fields = list(row_for_tsv(rows[0]).keys())
        table_path = Path(args.table_out)
        table_path.parent.mkdir(parents=True, exist_ok=True)
        with table_path.open('w', newline='') as fh:
            writer = csv.DictWriter(fh, fieldnames=fields, delimiter='\t')
            writer.writeheader()
            for row in rows:
                writer.writerow(row_for_tsv(row))

    integer_rows = [r for r in rows if r['source'].startswith('integer')]
    word_rows = [r for r in rows if r['source'].startswith('word-')]
    tame_integer = [r for r in integer_rows if r['pair_multiplier_tame']]
    tame_word = [r for r in word_rows if r['pair_multiplier_tame']]
    identity_ok = all(r['identity_ok'] for r in rows)
    controls_ok = all(
        s['wrong_form_control_fired'] for s in source_summaries if s['pairs']
    )
    raw_integer = bool(integer_rows) and all(
        r['raw_floor_v2E_ge_bank'] for r in integer_rows
    )
    raw_word = bool(word_rows) and all(r['raw_floor_v2E_ge_bank'] for r in word_rows)
    normalized_integer = bool(integer_rows) and all(
        r['normalized_floor_excess_ge_bank'] for r in integer_rows
    )
    normalized_word = bool(word_rows) and all(
        r['normalized_floor_excess_ge_bank'] for r in word_rows
    )
    earliest_word_raw = next(
        (
            row_for_tsv(r)
            for r in word_rows
            if r['local_bank'] > 0 and r['raw_floor_v2E_ge_bank']
        ),
        None,
    )
    integer_norm_break = next(
        (
            row_for_tsv(r)
            for r in integer_rows
            if not r['normalized_floor_excess_ge_bank']
        ),
        None,
    )
    word_norm_break = next(
        (row_for_tsv(r) for r in word_rows if not r['normalized_floor_excess_ge_bank']),
        None,
    )

    aggregate = {
        'rows': len(rows),
        'integer_rows': len(integer_rows),
        'word_rows': len(word_rows),
        'tame_integer_rows': len(tame_integer),
        'tame_word_rows': len(tame_word),
        'identity_ok': identity_ok,
        'wrong_form_controls_ok': controls_ok,
        'raw_floor_integer': raw_integer,
        'raw_floor_word': raw_word,
        'normalized_floor_integer': normalized_integer,
        'normalized_floor_word': normalized_word,
        'max_bank_integer': max(r['local_bank'] for r in integer_rows),
        'max_bank_word': max(r['local_bank'] for r in word_rows),
    }
    print('MECHANICAL_META', json.dumps(mechanical_meta, sort_keys=True))
    print('AGGREGATE', json.dumps(aggregate, sort_keys=True))
    print('EARLIEST_WORD_RAW_WITNESS', json.dumps(earliest_word_raw, sort_keys=True))
    print('INTEGER_NORMALIZED_BREAK', json.dumps(integer_norm_break, sort_keys=True))
    print('WORD_NORMALIZED_BREAK', json.dumps(word_norm_break, sort_keys=True))
    print(
        'INTEGER_CONDITIONAL',
        json.dumps(conditional_table(integer_rows), sort_keys=True),
    )
    print('WORD_CONDITIONAL', json.dumps(conditional_table(word_rows), sort_keys=True))
    print('INTEGER_KENDALL', json.dumps(kendall_counts(integer_rows), sort_keys=True))
    print('WORD_KENDALL', json.dumps(kendall_counts(word_rows), sort_keys=True))
    # Compact source rollup rather than thousands of per-seed summaries.
    rollup = defaultdict(lambda: {'records': 0, 'pairs': 0, 'anchors': 0})
    for s in source_summaries:
        key = s['source']
        rollup[key]['records'] += 1
        rollup[key]['pairs'] += s['pairs']
        rollup[key]['anchors'] += s['anchors']
    print('SOURCE_ROLLUP', json.dumps(rollup, sort_keys=True))

    if not identity_ok or not controls_ok:
        print('OVERALL FAIL: identity/control defect')
        return 1
    if not integer_rows or not word_rows or not tame_integer or not tame_word:
        print('OVERALL FAIL: empty registered comparison class')
        return 1
    if raw_word:
        print(
            'ROUTE_PROBE FALSIFIED-AS-PROBED: the literal v2(E)-versus-bank '
            'coupling is present on the word surrogates.  Algebraically this '
            "is forced by E=2^ell(x_s'-x_s) and bank<=ell; after subtracting "
            'ell, the tested normalized floor is false on integer and word data.'
        )
    else:
        print('ROUTE_PROBE SURVIVED: raw coupling absent on word controls')
    print('OVERALL PASS: deterministic exact tabulation completed')
    return 0


if __name__ == '__main__':
    sys.exit(main())
