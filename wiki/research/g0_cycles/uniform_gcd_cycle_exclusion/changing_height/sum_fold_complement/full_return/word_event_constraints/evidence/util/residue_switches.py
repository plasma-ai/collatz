"""Finite complete-word residue paths, with no forcing-one existence claim.

The 24 switches move each actual G piece past its following N piece in
both halves. Flags travel with their letters. All block clocks and signed
parities are retained; full numerator increments therefore add exactly.
"""
from collections import defaultdict
from fractions import Fraction
from math import gcd
from pathlib import Path
import json
import random
import sys

ROOT = next(p for p in Path(__file__).resolve().parents if (p / 'pyproject.toml').is_file())
BASE = ROOT / ('wiki/research/g0_cycles/uniform_gcd_cycle_exclusion/'
    'changing_height/sum_fold_complement/full_return/valuation_order/'
    'full_conductor/source_transport/repeated_rows/joint_clocks/'
    'exchange_families/compensated_words')
sys.path.insert(0, str(BASE / 'word_transport/evidence/util'))
from global_block_probe import (full_target, need, numerator, ordinary_source, period,
                                rational_source, signed_num)
from dense_transport_completion import (BASE_A, BASE_B, GEN_A, GEN_B,
    NEG_A, NEG_B, make, signed_dp)

HERE = Path(__file__).resolve().parents[1] / 'output'


def halves(mask, original_flags):
    words, flags = [], set()
    for side in range(2):
        word = list(BASE_A if side == 0 else BASE_B)
        labels = list(range(side * 326, side * 326 + len(word)))
        old_at = side * 326 + len(word)
        for j in range(24):
            g = list(GEN_A if side == 0 else GEN_B)
            n = list(NEG_A if side == 0 else NEG_B)
            ng = 3 if j % 3 == 0 else 4
            gl = list(range(old_at, old_at + len(g)))
            nl = list(range(old_at + len(g), old_at + len(g) + len(n)))
            if mask >> j & 1:
                word += n + g
                labels += nl + gl
            else:
                word += g + n
                labels += gl + nl
            old_at += len(g) + len(n)
            for _ in range(ng - 1):
                word += n
                labels += list(range(old_at, old_at + len(n)))
                old_at += len(n)
        need(len(word) == 326 and sum(word) == 517, 'unchanged half clocks')
        flags |= {side * 326 + j for j, label in enumerate(labels)
                  if label in original_flags}
        words.append(word)
    need(len(flags) == len(original_flags) == 21, 'all actual flags transported')
    need(all((words[0] + words[1])[j] > 4 for j in flags), 'physical flag heights')
    return words[0], words[1], flags


def subset_table(vectors, moduli):
    # Each exact mask occurs once. Lists preserve multiplicities of residues.
    rows = [(0, 0, 0)]
    q, r = moduli
    for j, (du, dk) in enumerate(vectors):
        rows += [((u + du) % q, (v + dk) % r, mask | (1 << j))
                 for u, v, mask in rows[:]]
    return rows


def all_solutions(vectors, moduli, target=(0, 0), retain=64):
    half = len(vectors) // 2
    left = subset_table(vectors[:half], moduli)
    right = subset_table(vectors[half:], moduli)
    bins = defaultdict(list)
    for u, v, mask in left:
        bins[u, v].append(mask)
    number, witnesses = 0, []
    q, r = moduli
    for u, v, mask in right:
        matches = bins[(target[0] - u) % q, (target[1] - v) % r]
        number += len(matches)
        if len(witnesses) < retain:
            witnesses += [m | (mask << half)
                          for m in matches[:retain - len(witnesses)]]
    return number, witnesses


def run():
    HERE.mkdir(parents=True, exist_ok=True)
    item = next(x for x in json.loads(
        (BASE / 'evidence/assets/complete_sources.json').read_text())
        if x['name'] == 'active_sum_and_difference')
    f, H = item['forcing'], 4
    reference = ordinary_source(H, item['gamma'], set(item['flags']))
    need(reference['f'] == f, 'original minimum forcing reconstructed from inverse phases')
    order = []
    for j in range(24):
        order += ['G'] + ['N'] * (3 if j % 3 == 0 else 4)
    a0, b0 = make(order)
    _, original_flags = signed_dp(a0 + b0, H, 5, 21)
    original_flags = set(original_flags)
    a, b, fs = halves(0, original_flags)
    need((a, b, fs) == (a0, b0, original_flags), 'original source reconstructed')
    old = full_target(H, a, b, {j for j in fs if j < 326},
                      {j - 326 for j in fs if j >= 326}, f)
    need(old is not None and old['period'] == 1304 and old['minimum'] > f,
         'complete primitive ordinary source at original forcing')
    X, Y, B = 1 << 517, 3**326, 1 << H
    U0 = numerator(a) + 2 * X
    K0 = signed_num(a + b, fs)
    q = (X - Y) // gcd(X - Y, f * (B + 1))
    r = (X * X + Y * Y) // gcd(X * X + Y * Y, f * (B - 1))
    need((q, r) == (7, 5) and U0 % q == K0 % r == 0, 'original actual residuals')
    vectors = []
    for j in range(24):
        a, b, fs = halves(1 << j, original_flags)
        need(numerator(b) - numerator(a) == 2 * (X + Y), 'complete plus identity')
        vectors.append((numerator(a) + 2 * X - U0,
                        signed_num(a + b, fs) - K0))
    rng = random.Random(2378)
    for mask in [0, (1 << 24) - 1] + [rng.randrange(1 << 24) for _ in range(96)]:
        a, b, fs = halves(mask, original_flags)
        need(numerator(b) - numerator(a) == 2 * (X + Y), 'plus factor retained')
        delta = [sum(v[k] for j, v in enumerate(vectors) if mask >> j & 1)
                 for k in range(2)]
        need(numerator(a) + 2 * X == U0 + delta[0], 'unsigned increments additive')
        need(signed_num(a + b, fs) == K0 + delta[1], 'signed increments additive')
    # Exhaustive finite support, not a unit-commutator inference.
    counts = {(0, 0): 1}
    layers = []
    for du, dk in vectors:
        nxt = defaultdict(int)
        for (u, v), count in counts.items():
            nxt[u, v] += count
            nxt[(u + du) % q, (v + dk) % r] += count
        counts = dict(nxt)
        layers.append(len(counts))
    number, masks = all_solutions(vectors, (q, r))
    need(number == counts[0, 0], 'independent count agrees with complete support')
    records = []
    for mask in masks:
        a, b, fs = halves(mask, original_flags)
        target = full_target(H, a, b, {j for j in fs if j < 326},
                            {j - 326 for j in fs if j >= 326}, f)
        need(target is not None, 'every inverse phase at unchanged forcing')
        need(period(a + b) == 652 and target['period'] == 1304,
             'both original primitive periods')
        records.append(dict(mask=mask, maximum=target['maximum'],
            minimum=target['minimum'], max_floor=target['maximum'] // f,
            min_floor=target['minimum'] // f,
            lower=target['maximum'] < old['maximum']))
    # Full unit-forcing test, with an affine target since this control source
    # is not itself ordinary at unit forcing.
    qu = (X - Y) // gcd(X - Y, B + 1)
    ru = (X * X + Y * Y) // gcd(X * X + Y * Y, B - 1)
    unit_count, unit_masks = all_solutions(vectors, (qu, ru), (-U0, -K0))
    unit_unsigned_count, _ = all_solutions(vectors, (qu, 1), (-U0, 0))
    unit_zero_count, _ = all_solutions(vectors, (qu, ru))
    unit_unsigned_zero_count, _ = all_solutions(vectors, (qu, 1))
    best = min(records, key=lambda x: x['maximum'])
    need(95999*f < best['maximum'] < 96000*f
         and 44*f < best['minimum'] < 45*f
         and 100736*f < old['maximum'] < 100737*f,
         'strict displayed original-rank comparison intervals')
    aa, bb, ff = halves(best['mask'], original_flags)
    # Counterexamples to a universal source-residue support claim are sought
    # separately by demanding each possible residue at the actual clocks.
    unit_left = subset_table(vectors[:12], (qu, ru))
    unit_left_support = len({(u, v) for u, v, _ in unit_left})
    out = dict(H=H, forcing=f, source_flags=sorted(original_flags),
        old_maximum=old['maximum'], old_minimum=old['minimum'],
        half_clocks=[326, 517], switches=24, total_words=1 << 24,
        actual_residuals=[q, r], support_layers=layers,
        residue_counts={f'{u},{v}': count for (u, v), count in sorted(counts.items())},
        ordinary_count=number, tested_targets=len(records),
        tested_decreases=sum(x['lower'] for x in records), records=records,
        best={**best, 'left': aa, 'right': bb, 'flags': sorted(ff)},
        unit_residuals=[qu, ru], unit_residual_bits=[qu.bit_length(), ru.bit_length()],
        unit_ordinary_count=unit_count, unit_masks=unit_masks,
        unit_unsigned_count=unit_unsigned_count,
        unit_zero_count=unit_zero_count,
        unit_unsigned_zero_count=unit_unsigned_zero_count,
        unsigned_min=U0 + sum(min(0, u) for u, _ in vectors),
        unsigned_max=U0 + sum(max(0, u) for u, _ in vectors),
        unsigned_vector_signs=sorted({(u > 0) - (u < 0) for u, _ in vectors}),
        unit_left_support=unit_left_support, vectors=vectors)
    (HERE / 'residue_switches.json').write_text(json.dumps(out, indent=2) + '\n')
    print(json.dumps({k: out[k] for k in ['switches', 'total_words',
        'actual_residuals', 'support_layers', 'ordinary_count',
        'tested_targets', 'tested_decreases', 'unit_residual_bits',
        'unit_ordinary_count', 'unit_unsigned_count', 'unit_zero_count',
        'unit_unsigned_zero_count', 'unit_left_support',
        'unsigned_vector_signs']}, indent=2))
    print(json.dumps({k: best[k] for k in ['mask', 'max_floor', 'min_floor', 'lower']}))

    return out
