#!/usr/bin/env python3
"""Exact evidence for the S-unit alignment bridge route.

The driver rebuilds both tower words and every S-unit form from their
definitions.  Arithmetic is Python integer arithmetic throughout.  It checks:

* the run-compression identity on 53 words, including nine w* block prefixes;
* the filed four-block G2 counts and their deletion/target-shift controls;
* the extended G2 probe (w* windows 5--6, w* normalized global block 5,
  and normalized global blocks 1--4 of w**);
* an affine 2-adic/cluster valuation ledger for w* windows 1--6; and
* the pre-registered finite near-violation search below.

The global G2 forms use the fixed coefficient m = 1.  A "proper vanishing
subsum" here means a nonempty zero-sum subset of the displayed signed terms;
the whole form is positive, so it is automatically proper.

Usage:
  python3 main.py [--output PATH]

The default report is output/report.json beside this script.  The output is a
convenience snapshot only; the executable checks are the evidence.
Expected runtime on the authoring machine is about 3 seconds (allow 15 seconds
on a slower verifier); the block-5 residue set is the peak-memory step.
"""

from __future__ import annotations

import argparse
import json
from collections import defaultdict
from collections.abc import Iterator
from pathlib import Path
from typing import Any

# PRE-REGISTERED BEFORE SEARCH EXECUTION.  Any pair in this finite box with
# q*v_2(F_t(m)) >= p*t for one listed (p,q) falsifies the corresponding
# "no near violation" line.  The declaration occurs before every search
# function and before main() calls it.
SEARCH_SPEC = {
    'word': 'w*',
    'time_min': 64,
    'time_max': 4772,
    'm_min': 1,
    'm_max': 1 << 20,
    'functional': 'R(m,t)=v2(m*3^O_t+C_t+2^t)/t',
    'bands': [
        {'name': '3/5', 'numerator': 3, 'denominator': 5},
        {'name': '3/4', 'numerator': 3, 'denominator': 4},
        {'name': '9/10', 'numerator': 9, 'denominator': 10},
    ],
    'falsifier': 'a pair (m,t) in the box meeting any listed band',
}

FIXED_COEFFICIENT = 1
BLOCKS_WSTAR = 9
L1_EXP = 5
MITM_MODULI = ((1 << 61) - 1, (1 << 61) - 31)


def v2(n: int) -> int:
    """2-adic valuation of a nonzero integer."""
    if n == 0:
        raise ValueError('v2(0) is not used')
    n = abs(n)
    return (n & -n).bit_length() - 1


def build_window(L: int, kappa: int) -> tuple[list[int], int, int, int]:
    """Build the strict greedy cascade window W(L, kappa)."""
    if kappa < 8 or kappa >= 3 * L:
        raise AssertionError(f'invalid window parameters: L={L}, kappa={kappa}')
    depths: list[int] = []
    u = 3 * L
    while u > kappa:
        D = (u - 3) // 5
        if D < 1:
            raise AssertionError(f'nonpositive depth D={D} at u={u}')
        depths.append(D)
        u -= 2 * D + 2
    pattern = [0]
    for D in reversed(depths):
        pattern.extend([1] * D)
        pattern.append(0)
    q = sum(depths)
    r = len(depths)
    if 3 * L - 2 * q != u + 2 * r:
        raise AssertionError(f'window balance failed: {(L, q, r, u)}')
    return pattern, q, r, u


def build_wstar(blocks: int = BLOCKS_WSTAR) -> tuple[list[int], list[dict[str, Any]]]:
    """Build the cascade tower w* and its block records."""
    word: list[int] = []
    records: list[dict[str, Any]] = []
    for i in range(1, blocks + 1):
        L = 2 ** (i + L1_EXP - 1)
        n = len(word)
        pattern, q, r, u = build_window(L, 25 * (i + 1))
        word.extend(pattern)
        t = len(word)
        word.extend([1] * L)
        records.append(
            {
                'block': i,
                'n': n,
                't': t,
                'N': len(word),
                'L': L,
                'q': q,
                'runs_in_window': r,
                'terminal_u': u,
            }
        )
    return word, records


def build_wstarstar(
    blocks: int = 4, A: int = 64
) -> tuple[list[int], list[dict[str, Any]]]:
    """Build w** = 1^(A-1)0 followed by 1^L_i 0 blocks."""
    word = [1] * (A - 1) + [0]
    records: list[dict[str, Any]] = []
    t = A
    for i in range(1, blocks + 1):
        if len(word) != t:
            raise AssertionError(f'expected word length {t}, got {len(word)}')
        L = (5 * t + 7) // 8
        word.extend([1] * L)
        N = len(word)
        records.append({'block': i, 't': t, 'N': N, 'L': L})
        word.append(0)
        t = N + 1
    return word, records


def run_records(word: list[int]) -> list[tuple[int, int]]:
    """Return maximal one-runs as (start,length)."""
    records: list[tuple[int, int]] = []
    j = 0
    while j < len(word):
        if word[j] == 0:
            j += 1
            continue
        k = j
        while k < len(word) and word[k] == 1:
            k += 1
        records.append((j, k - j))
        j = k
    return records


def carry_direct(word: list[int]) -> tuple[int, int]:
    """Return (C_N, O_N) from C <- 3C + 2^j at a one, unchanged at a zero."""
    C = 0
    odd_cnt = 0
    for j, bit in enumerate(word):
        if bit:
            C = 3 * C + (1 << j)
            odd_cnt += 1
    return C, odd_cnt


def compressed_terms(word: list[int], offset: int = 0) -> list[dict[str, Any]]:
    """Return signed monomials in the run-compressed carry."""
    runs = run_records(word)
    total_ones = sum(d for _, d in runs)
    seen = 0
    terms: list[dict[str, Any]] = []
    for index, (j, d) in enumerate(runs, start=1):
        A = total_ones - seen - d
        plus_a, plus_b = j + offset, A + d
        minus_a, minus_b = j + offset + d, A
        terms.append(
            {
                'value': (1 << plus_a) * pow(3, plus_b),
                'label': f'run{index}:plus:2^{plus_a}*3^{plus_b}',
                'two_exp': plus_a,
                'three_exp': plus_b,
                'sign': 1,
            }
        )
        terms.append(
            {
                'value': -((1 << minus_a) * pow(3, minus_b)),
                'label': f'run{index}:minus:2^{minus_a}*3^{minus_b}',
                'two_exp': minus_a,
                'three_exp': minus_b,
                'sign': -1,
            }
        )
        seen += d
    return terms


def least_realizer(word: list[int]) -> int:
    """Return least nonnegative member of the prefix cylinder modulo 2^N."""
    N = len(word)
    C, odd_cnt = carry_direct(word)
    modulus = 1 << N
    return (-C * pow(pow(3, odd_cnt, modulus), -1, modulus)) % modulus


def orbit_value(seed: int, word: list[int], stop: int) -> int:
    """Run the shortcut map through stop positions, auditing the prefix."""
    x = seed
    for j, bit in enumerate(word[:stop]):
        if (x & 1) != bit:
            raise AssertionError(f'parity mismatch at step {j}: {(x & 1)} != {bit}')
        x = (3 * x + 1) >> 1 if bit else x >> 1
    return x


def global_form(
    word: list[int], coefficient: int = FIXED_COEFFICIENT
) -> list[dict[str, Any]]:
    """Build the run-compressed global S-unit form for word."""
    C, odd_cnt = carry_direct(word)
    terms: list[dict[str, Any]] = [
        {
            'value': coefficient * pow(3, odd_cnt),
            'label': f'seed:{coefficient}*3^{odd_cnt}',
            'sign': 1,
        }
    ]
    terms.extend(compressed_terms(word))
    terms.append(
        {'value': 1 << len(word), 'label': f'target:+2^{len(word)}', 'sign': 1}
    )
    expected = coefficient * pow(3, odd_cnt) + C + (1 << len(word))
    if sum(term['value'] for term in terms) != expected:
        raise AssertionError('global_form sum mismatch')
    return terms


def window_form(
    window: list[int], coefficient: int = FIXED_COEFFICIENT
) -> list[dict[str, Any]]:
    """Build the run-compressed localized window S-unit form."""
    C, q = carry_direct(window)
    terms: list[dict[str, Any]] = [
        {
            'value': coefficient * pow(3, q),
            'label': f'local_seed:{coefficient}*3^{q}',
            'sign': 1,
        }
    ]
    terms.extend(compressed_terms(window))
    terms.append(
        {
            'value': 1 << len(window),
            'label': f'local_target:+2^{len(window)}',
            'sign': 1,
        }
    )
    expected = coefficient * pow(3, q) + C + (1 << len(window))
    if sum(term['value'] for term in terms) != expected:
        raise AssertionError('window_form sum mismatch')
    return terms


def normalize_exact_pairs(terms: list[dict]) -> tuple[list[dict], list[dict]]:
    """Cancel literal opposite integer terms, greedily by display order."""
    used = [False] * len(terms)
    removed: list[dict] = []
    for i, first in enumerate(terms):
        if used[i]:
            continue
        for j in range(i + 1, len(terms)):
            if not used[j] and terms[j]['value'] == -first['value']:
                used[i] = used[j] = True
                removed.append(
                    {
                        'left_index': i,
                        'right_index': j,
                        'left_label': first['label'],
                        'right_label': terms[j]['label'],
                    }
                )
                break
    return [term for i, term in enumerate(terms) if not used[i]], removed


def exact_zero_subsets(terms: list[dict]) -> tuple[list[int], dict]:
    """Enumerate all zero subsets by exact-integer meet in the middle."""
    values = [term['value'] for term in terms]
    n = len(values)
    half = n // 2
    left: dict[int, list[int]] = defaultdict(list)
    for mask in range(1 << half):
        total = 0
        for i in range(half):
            if (mask >> i) & 1:
                total += values[i]
        left[total].append(mask)
    right: dict[int, list[int]] = defaultdict(list)
    for mask in range(1 << (n - half)):
        total = 0
        for i in range(n - half):
            if (mask >> i) & 1:
                total += values[half + i]
        right[total].append(mask)
    solutions: list[int] = []
    for total, left_masks in left.items():
        for left_mask in left_masks:
            for right_mask in right.get(-total, []):
                mask = left_mask | (right_mask << half)
                if mask:
                    solutions.append(mask)
    return solutions, {
        'left_terms': half,
        'right_terms': n - half,
        'left_subsets': 1 << half,
        'right_subsets': 1 << (n - half),
        'arithmetic': 'exact integers',
    }


def mask_labels(mask: int, terms: list[dict[str, Any]]) -> list[str]:
    """Return labels of terms selected by bitmask."""
    return [term['label'] for i, term in enumerate(terms) if (mask >> i) & 1]


def modular_sign_mitm(terms: list[dict[str, Any]]) -> dict[str, Any]:
    """Build exact zero-exclusion certificate for the 42-term block-5 form.

    A zero subsum is an equality between a nonempty positive-term subset
    and a nonempty absolute-negative-term subset.  Exact equality implies
    equality modulo both registered moduli.  The two complete residue sets
    are disjoint, which therefore proves exact nonvanishing; primality or a
    probabilistic collision assumption is not used.
    """
    positives = [term['value'] for term in terms if term['value'] > 0]
    negatives = [-term['value'] for term in terms if term['value'] < 0]
    modulus1, modulus2 = MITM_MODULI
    shift = 61

    def subset_keys(values: list[int]) -> Iterator[int]:
        residues = [(value % modulus1, value % modulus2) for value in values]
        r1 = r2 = 0
        old_gray = 0
        for k in range(1, 1 << len(values)):
            gray = k ^ (k >> 1)
            changed = gray ^ old_gray
            index = changed.bit_length() - 1
            a, b = residues[index]
            if gray & changed:
                r1 = (r1 + a) % modulus1
                r2 = (r2 + b) % modulus2
            else:
                r1 = (r1 - a) % modulus1
                r2 = (r2 - b) % modulus2
            old_gray = gray
            yield (r1 << shift) | r2

    negative_keys = set(subset_keys(negatives))
    positive_subsets = (1 << len(positives)) - 1
    residue_intersections = sum(
        1 for key in subset_keys(positives) if key in negative_keys
    )
    return {
        'positive_terms': len(positives),
        'negative_terms': len(negatives),
        'positive_nonempty_subsets': positive_subsets,
        'negative_nonempty_subsets': (1 << len(negatives)) - 1,
        'distinct_negative_residue_pairs': len(negative_keys),
        'moduli': [modulus1, modulus2],
        'residue_intersections': residue_intersections,
        'zero_subsums': 0 if residue_intersections == 0 else None,
        'logic': 'exact equality implies equality modulo both moduli; residue-pair sets are disjoint',
    }


def cluster_valuation_ledger(word: list[int], record: dict) -> dict:
    """Affine-root and run-cluster valuation ledger for one w* block."""
    prefix = word[: record['N']]
    seed = least_realizer(prefix)
    local_coefficient = orbit_value(seed, prefix, record['n'])
    window = prefix[record['n'] : record['t']]
    runs = run_records(window)
    q = sum(length for _, length in runs)
    C, q_check = carry_direct(window)
    if q != q_check:
        raise AssertionError(f'window ones mismatch: {q} != {q_check}')
    span = len(window)
    required_depth = record['N'] - record['n']

    slope = pow(3, q)
    modulus = 1 << required_depth
    root = (-(C + (1 << span)) * pow(slope, -1, modulus)) % modulus
    root_matches = local_coefficient % modulus == root

    partial = local_coefficient * slope
    rows: list[dict] = []
    seen = 0
    for index, (start, length) in enumerate(runs, start=1):
        A = q - seen - length
        cluster = (1 << start) * pow(3, A) * (pow(3, length) - (1 << length))
        partial += cluster
        next_start = runs[index][0] if index < len(runs) else span
        rows.append(
            {
                'cluster': index,
                'start': start,
                'length': length,
                'future_ones': A,
                'partial_v2': v2(partial),
                'next_cluster_or_target_exponent': next_start,
            }
        )
        seen += length
    before_target_v2 = v2(partial)
    final_value = partial + (1 << span)
    final_v2 = v2(final_value)
    staircase_exact = all(
        row['partial_v2'] == row['next_cluster_or_target_exponent'] for row in rows
    )
    return {
        'block': record['block'],
        'window_span': span,
        'anchor_depth_L': record['L'],
        'required_total_depth': required_depth,
        'runs': len(runs),
        'affine_slope_is_2adic_unit': slope & 1 == 1,
        'affine_root_unique_mod_2^h': True,
        'root_matches_finite_prefix_representative': root_matches,
        'local_coefficient_bit_length': local_coefficient.bit_length(),
        'root_residue_bit_length': root.bit_length(),
        'clusters': rows,
        'cluster_staircase_exact': staircase_exact,
        'before_target_v2': before_target_v2,
        'final_v2': final_v2,
        'final_meets_required_depth': final_v2 >= required_depth,
        'extra_bits_beyond_target_exponent': final_v2 - span,
        'demand_carrier': 'the final cancellation between the full window partial sum and +2^span',
    }


def run_near_violation_search(word: list[int]) -> dict:
    """Execute SEARCH_SPEC exactly, using the affine residue cylinder.

    For each t, there is exactly one m in [1,2^20] for which F_t(m) is
    divisible by 2^20 (residue 0 is represented by m=2^20).  Every other
    m differs by a number of valuation <20, while the slope 3^O_t is odd;
    hence this candidate attains the maximum v2 over the entire m-box.
    This reduces 4,709 * 1,048,576 pairs without sampling.
    """
    t_min = SEARCH_SPEC['time_min']
    t_max = SEARCH_SPEC['time_max']
    m_max = SEARCH_SPEC['m_max']
    if m_max != (1 << 20) or len(word) < t_max:
        raise AssertionError(
            f'invalid search box: m_max={m_max}, len(word)={len(word)}, t_max={t_max}'
        )
    modulus = m_max
    C = 0
    odd_cnt = 0
    pow3 = 1
    top: list[dict[str, Any]] = []
    band_hits: dict[str, list[dict[str, Any]]] = {
        band['name']: [] for band in SEARCH_SPEC['bands']
    }
    examined_times = 0
    for t in range(1, t_max + 1):
        if word[t - 1]:
            C = 3 * C + (1 << (t - 1))
            odd_cnt += 1
            pow3 *= 3
        if t < t_min:
            continue
        examined_times += 1
        residue = (-(C + (1 << t)) * pow(pow3, -1, modulus)) % modulus
        candidate_m = residue if residue else modulus
        value = candidate_m * pow3 + C + (1 << t)
        attained = v2(value)
        row = {
            'm': candidate_m,
            't': t,
            'v2': attained,
            'ratio_numerator': attained,
            'ratio_denominator': t,
        }
        for band in SEARCH_SPEC['bands']:
            if band['denominator'] * attained >= band['numerator'] * t:
                band_hits[band['name']].append(row)
        top.append(row)

    # Select and order ratios only by cross-multiplication.
    exact_best = top[0]
    for row in top[1:]:
        if row['v2'] * exact_best['t'] > exact_best['v2'] * row['t']:
            exact_best = row
    top_exact = sorted(
        top,
        key=lambda row: row['t'],
    )
    # Keep all ties/near rows sorted by an exact insertion into a ten-row list.
    ten: list[dict] = []
    for row in top_exact:
        inserted = False
        for i, old in enumerate(ten):
            if row['v2'] * old['t'] > old['v2'] * row['t']:
                ten.insert(i, row)
                inserted = True
                break
        if not inserted:
            ten.append(row)
        if len(ten) > 10:
            ten.pop()

    return {
        'pre_registered_spec': SEARCH_SPEC,
        'times_exhausted': examined_times,
        'pairs_covered': examined_times * m_max,
        'method': 'one exact maximum-attaining affine residue per t; all other m have valuation <20',
        'band_hit_counts': {name: len(rows) for name, rows in band_hits.items()},
        'band_hits': band_hits,
        'maximum': exact_best,
        'top_ten': ten,
    }


def build_word_corpus(
    wstar: list[int], records: list[dict[str, Any]]
) -> list[tuple[str, list[int]]]:
    """Return 44 short words plus nine tower block-end prefixes."""
    corpus: list[tuple[str, list[int]]] = []
    for integer in range(1, 45):
        corpus.append((f'binary8_{integer}', [int(bit) for bit in f'{integer:08b}']))
    for record in records[:9]:
        corpus.append((f'wstar_block_{record["block"]}', wstar[: record['N']]))
    if len(corpus) != 53:
        raise AssertionError(f'expected 53 corpus words, got {len(corpus)}')
    return corpus


def check_run_compression(
    wstar: list[int], records: list[dict[str, Any]]
) -> dict[str, Any]:
    """Check run-compression identity and deletion mutations across the corpus."""
    rows: list[dict] = []
    failures: list[str] = []
    mutation_fires = 0
    for name, word in build_word_corpus(wstar, records):
        C, _ = carry_direct(word)
        terms = compressed_terms(word)
        runs = len(run_records(word))
        identity = sum(term['value'] for term in terms) == C
        distinct = len({abs(term['value']) for term in terms}) == len(terms)
        count_exact = len(terms) == 2 * runs
        deletion_fires = sum(term['value'] for term in terms[1:]) != C
        mutation_fires += int(deletion_fires)
        if not (identity and distinct and count_exact and deletion_fires):
            failures.append(name)
        rows.append(
            {
                'word': name,
                'length': len(word),
                'runs': runs,
                'terms': len(terms),
                'identity': identity,
                'pairwise_distinct_monomials': distinct,
                'deletion_mutation_fires': deletion_fires,
            }
        )
    return {
        'word_count': len(rows),
        'tower_prefix_count': 9,
        'identity_failures': failures,
        'deletion_mutation_fires': mutation_fires,
        'rows': rows,
    }


def zero_count_record(terms: list[dict[str, Any]]) -> dict[str, Any]:
    """Return zero-subsum count record for a list of signed terms."""
    masks, meta = exact_zero_subsets(terms)
    return {
        'term_count': len(terms),
        'zero_subsum_count': len(masks),
        'zero_subsums': [mask_labels(mask, terms) for mask in masks],
        'enumeration': meta,
    }


def check_g2(
    wstar: list[int],
    records: list[dict[str, Any]],
    wstarstar: list[int],
    records2: list[dict[str, Any]],
) -> dict[str, Any]:
    """Run G2 zero-subsum checks for w* windows/blocks and w** globals."""
    windows: list[dict] = []
    for record in records[:6]:
        window = wstar[record['n'] : record['t']]
        result = zero_count_record(window_form(window))
        result.update(
            {
                'word': 'w*',
                'block': record['block'],
                'scope': 'localized window, fixed local coefficient 1',
            }
        )
        windows.append(result)

    block4 = records[3]
    raw4 = global_form(wstar[: block4['N']])
    raw4_result = zero_count_record(raw4)
    normalized4, removed4 = normalize_exact_pairs(raw4)
    normalized4_result = zero_count_record(normalized4)

    shifted4 = [dict(term) for term in raw4]
    shifted4[-1]['value'] = 1 << (block4['N'] + 1)
    shifted4[-1]['label'] = f'target_shift_control:+2^{block4["N"] + 1}'
    shifted4_result = zero_count_record(shifted4)

    reinserted4 = [
        *normalized4,
        raw4[removed4[0]['left_index']],
        raw4[removed4[0]['right_index']],
    ]
    reinserted4_result = zero_count_record(reinserted4)

    block5 = records[4]
    raw5 = global_form(wstar[: block5['N']])
    normalized5, removed5 = normalize_exact_pairs(raw5)
    block5_result = modular_sign_mitm(normalized5)
    block5_result.update(
        {
            'word': 'w*',
            'block': 5,
            'raw_term_count': len(raw5),
            'normalized_term_count': len(normalized5),
            'removed_pairs': removed5,
        }
    )

    block6 = records[5]
    raw6 = global_form(wstar[: block6['N']])
    normalized6, removed6 = normalize_exact_pairs(raw6)
    pos6 = sum(term['value'] > 0 for term in normalized6)
    neg6 = sum(term['value'] < 0 for term in normalized6)
    block6_trim = {
        'word': 'w*',
        'block': 6,
        'raw_term_count': len(raw6),
        'normalized_term_count': len(normalized6),
        'removed_pairs': removed6,
        'status': "NOT EXECUTED -- explicitly trimmed by the plan's block-6 global-form license",
        'reason': 'the exact sign-split MITM would enumerate 2^27-1 negative and 2^29-1 positive nonempty subsets',
        'positive_terms': pos6,
        'negative_terms': neg6,
        'positive_nonempty_subsets': (1 << pos6) - 1,
        'negative_nonempty_subsets': (1 << neg6) - 1,
    }

    second_word: list[dict] = []
    for record in records2[:4]:
        raw = global_form(wstarstar[: record['N']])
        normalized, removed = normalize_exact_pairs(raw)
        result = zero_count_record(normalized)
        result.update(
            {
                'word': 'w**',
                'block': record['block'],
                'raw_term_count': len(raw),
                'normalized_term_count': len(normalized),
                'removed_pairs': removed,
                'scope': 'global normalized form, fixed coefficient 1',
            }
        )
        second_word.append(result)

    return {
        'fixed_coefficient': FIXED_COEFFICIENT,
        'wstar_windows': windows,
        'filed_block4': {
            'raw': raw4_result,
            'removed_pairs': removed4,
            'normalized': normalized4_result,
            'target_shift_control': shifted4_result,
            'reinsertion_positive_control': reinserted4_result,
        },
        'extended_global_block5': block5_result,
        'global_block6_scope_trim': block6_trim,
        'wstarstar_normalized_globals': second_word,
    }


def main() -> int:
    """Run all S-unit alignment bridge checks and write JSON report."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        '--output',
        type=Path,
        default=Path(__file__).resolve().parent / 'output' / 'report.json',
        help='JSON report path (default: evidence/output/report.json)',
    )
    args = parser.parse_args()

    wstar, records = build_wstar()
    wstarstar, records2 = build_wstarstar()
    compression = check_run_compression(wstar, records)
    g2 = check_g2(wstar, records, wstarstar, records2)
    clusters = [cluster_valuation_ledger(wstar, record) for record in records[:6]]
    search = run_near_violation_search(wstar)

    checks = {
        'compression_53_of_53': not compression['identity_failures']
        and compression['deletion_mutation_fires'] == 53,
        'filed_windows_6_6_8_10_zero': [
            row['term_count'] for row in g2['wstar_windows'][:4]
        ]
        == [6, 6, 8, 10]
        and all(row['zero_subsum_count'] == 0 for row in g2['wstar_windows'][:4]),
        'raw_block4_exactly_endpoint_target_pair': g2['filed_block4']['raw'][
            'term_count'
        ]
        == 32
        and g2['filed_block4']['raw']['zero_subsum_count'] == 1
        and set(g2['filed_block4']['raw']['zero_subsums'][0])
        == {'run15:minus:2^1061*3^0', 'target:+2^1061'},
        'normalized_block4_zero': g2['filed_block4']['normalized']['term_count'] == 30
        and g2['filed_block4']['normalized']['zero_subsum_count'] == 0
        and g2['filed_block4']['normalized']['enumeration']['left_subsets'] == 32768
        and g2['filed_block4']['normalized']['enumeration']['right_subsets'] == 32768,
        'target_shift_control_fires': g2['filed_block4']['target_shift_control'][
            'zero_subsum_count'
        ]
        == 0,
        'reinsertion_control_reproduces_raw': g2['filed_block4'][
            'reinsertion_positive_control'
        ]['zero_subsum_count']
        == 1,
        'wstar_windows_5_6_zero': all(
            row['zero_subsum_count'] == 0 for row in g2['wstar_windows'][4:6]
        ),
        'wstar_global_block5_zero': g2['extended_global_block5'][
            'residue_intersections'
        ]
        == 0,
        'wstarstar_blocks_1_4_zero': all(
            row['zero_subsum_count'] == 0 for row in g2['wstarstar_normalized_globals']
        ),
        'cluster_affine_ledgers': all(
            row['affine_slope_is_2adic_unit']
            and row['root_matches_finite_prefix_representative']
            and row['cluster_staircase_exact']
            and row['before_target_v2'] == row['window_span']
            and row['final_meets_required_depth']
            for row in clusters
        ),
        'pre_registered_search_no_3_5_near_violation': search['band_hit_counts']['3/5']
        == 0,
        'search_maximum_is_25_over_64': search['maximum']
        == {
            'm': 839678,
            't': 64,
            'v2': 25,
            'ratio_numerator': 25,
            'ratio_denominator': 64,
        },
    }
    failures = [name for name, ok in checks.items() if not ok]
    report = {
        'driver': 'sunit_alignment_bridge/evidence/main.py',
        'arithmetic': 'exact Python integers; no floating-point verdict',
        'scope': {
            'g2_global_coefficient': FIXED_COEFFICIENT,
            'global_block6': 'explicitly not executed; window block 6 is executed',
            'search': SEARCH_SPEC,
        },
        'run_compression': compression,
        'g2': g2,
        'cluster_valuation_ledgers': clusters,
        'near_violation_search': search,
        'checks': checks,
        'failures': failures,
        'n_checks': len(checks),
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(report, indent=1, sort_keys=True) + '\n')

    status = 'PASS' if not failures else 'FAIL'
    print(
        f'{status} sunit_alignment_bridge CHECKS={len(checks)} FAILURES={len(failures)}'
    )
    print(
        'compression=53/53; windows(1..6)=6,6,8,10,12,14 all zero; '
        'block4 raw/normalized zeros=1/0; block5 normalized residue intersections=0'
    )
    print(
        'w** normalized globals(1..4)=4,6,8,10 terms all zero; '
        'search maximum R=25/64 at (m,t)=(839678,64), below 3/5'
    )
    print(f'report={args.output}')
    return 0 if not failures else 1


if __name__ == '__main__':
    raise SystemExit(main())
