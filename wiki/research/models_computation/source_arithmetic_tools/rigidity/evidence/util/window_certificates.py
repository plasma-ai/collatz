"""Retained finite checks for paid windows and native localized quotients.

Inputs are exact binary words and native charts. Integer and rational
arithmetic establishes the stated finite minima; floats are diagnostics.
No finite family supplies an eventual unchanged-source height estimate.
"""

from fractions import Fraction as F
from pathlib import Path
import json
import math

from .checks import require
from . import window_relations as wr
from . import guarded_quotient as gq
from . import unbalanced_quotient as uq
from . import native_image_lattice as ni

BASE = Path(__file__).resolve().parents[1]


def main():
    inputs = json.loads((BASE / 'assets/window_inputs.json').read_text())
    result = {
        'windows': wr.window_checks(),
        'finite_regime': wr.corrected_regime_fixture(),
        'rational_mass': wr.rational_mass_counterexample(),
        'content_and_cycles': wr.content_and_cycles(),
        'finite_regime_scan': wr.finite_native_regime_scan(),
    }
    require(result['windows']['checked_rows'] == 793, '793 complete window comparisons')
    total = sum(r['words'] for f in result['finite_regime_scan'] for r in f['counts'])
    require(total == 65532, 'complete finite native threshold domain')
    candidates = [
        r
        for f in result['finite_regime_scan']
        for row in f['counts']
        for r in row['regime_candidates']
    ]
    require(
        candidates == [{'y0': '7', 'digits': '10', 'odd': False}],
        'only the stated finite degenerate threshold example',
    )

    short = inputs['balanced_counterexample']
    balanced = gq.solve(list(map(int, short['word'])), 0, 4, verify_rectangle=True)
    require(balanced['N'] == short['N'], 'balanced unchanged original')
    require(
        balanced['guarded_to_baseline'] == short['guard_ratio'],
        'balanced exact guarded price ratio',
    )
    result['balanced_counterexample'] = balanced
    guarded_windows = []
    image_checks = []
    for family in inputs['native_families']:
        word = list(map(int, family['word']))
        ys = wr.realized(243, 128, word, (115, 251, 36))
        require(
            str(ys[0]) == family['y0']
            and str((36 * ys[0] - 251) // 115) == family['N'],
            'frozen native source fixture',
        )
        for shift in (0, 1, 3):
            for d in range(2, 10):
                if wr.parity_det(word[shift : shift + 2 * d], d):
                    item = gq.solve(word, shift, d)
                    require(
                        item['N'] == family['N'],
                        'both images optimized at the same original',
                    )
                    guarded_windows.append(item)
        for k in range(2, 9):
            found = None
            for endpoint in range(k + 1, len(word) - k):
                found = ni.check(word, k, endpoint)
                if found:
                    break
            require(found is not None, 'finite local-rank test reaches its hypotheses')
            image_checks.append(found)
    require(len(guarded_windows) == 54, '54 balanced guarded minima')
    require(
        sum(F(x['guarded_to_baseline']) > 25 for x in guarded_windows) == 5,
        'five balanced price obstructions',
    )
    require(
        len(image_checks) == 42
        and all(x['native_local_index'] == 25 for x in image_checks),
        '42 exact local index tests',
    )
    result['balanced_native_windows'] = guarded_windows
    result['native_image_lattices'] = image_checks

    result['same_source_repair'] = [
        uq.solve(list(map(int, short['word'])), 3, first, 5, guard)
        for first in (1, 0)
        for guard in (False, True)
    ]
    result['unbalanced_probe'] = []
    for word_text in inputs['guard_probe_words']:
        pair = [
            uq.solve(list(map(int, word_text)), 3, 0, 5, guard)
            for guard in (False, True)
        ]
        ratio = F(pair[1]['paid_infimum']) / F(pair[0]['paid_infimum'])
        result['unbalanced_probe'].append(
            {'word': word_text, 'ratio': str(ratio), 'results': pair}
        )
    require(
        len(result['unbalanced_probe']) == 32,
        '32 declared normal-order unbalanced inputs',
    )
    require(
        sum(F(x['ratio']) > 25 for x in result['unbalanced_probe']) == 5,
        'five extra-degree factor-25 obstructions',
    )
    target = inputs['unbalanced_counterexample']
    witness = next(x for x in result['unbalanced_probe'] if x['word'] == target['word'])
    require(
        witness['results'][0]['N'] == target['N']
        and witness['ratio'] == target['guard_ratio'],
        'exact unbalanced price witness',
    )
    require(
        F(witness['ratio']) / (1 + F(1, int(witness['results'][0]['y0']))) > 25,
        'full polynomial factor-25 obstruction',
    )

    result['same_source_windows'] = []
    family = inputs['native_families'][1]
    for k, first, endpoint in (
        (3, 1, 5),
        (3, 0, 5),
        (3, 0, 6),
        (3, 0, 8),
        (4, 0, 6),
        (4, 0, 7),
    ):
        pair = [
            uq.solve(list(map(int, family['word'])), k, first, endpoint, guard)
            for guard in (False, True)
        ]
        require(
            all(x['N'] == family['N'] for x in pair),
            'unchanged original over the six windows',
        )
        result['same_source_windows'].append(pair)

    target = inputs['nonattainment']
    edge = uq.solve(list(map(int, target['word'])), 4, 0, 6, True)
    require(
        edge['N'] == target['N'] and edge['paid_infimum'] == target['paid_infimum'],
        'exact compact nonattainment input',
    )
    require(
        edge['infimum_attained'] is False and edge['LP_optimum_unique'],
        'unique real optimum is not a native guarded lift',
    )
    require(
        edge['LP_vertex_denominator'] == '23805',
        'protected factor five in the unique optimum',
    )
    require(
        all(F(x['paid_over_infimum']) > 1 for x in edge['admissible_approximants']),
        'approaching guarded rows keep strict excess',
    )
    require(
        F(edge['admissible_approximants'][-1]['paid_over_infimum']) - 1 < F(1, 10**28),
        'exact small excess after the full content refund',
    )
    result['nonattainment'] = edge

    ys, word = wr.path(3, 2, 1, 12)
    data = uq.setup(word, 3, 0, 5, p=3, q=2, chart=(1, 0, 1))
    require(data['N'] == 1 and data['ys'] == ys, 'genuine infinite-control original')
    price, lam = data['lift_price'](1, 1)
    clearing = math.lcm(*(x.denominator for x in lam))
    row = [int(clearing * x) for x in lam]
    slope = uq.dot(row, data['slope'])
    value = 2**5 * sum(x * y for x, y in zip(row, ys))
    intercept = value - slope
    require(
        math.gcd(slope, intercept) == clearing == 8,
        'infinite-control complete affine refund',
    )
    require(
        (slope // clearing, intercept // clearing) == (1, 255),
        'infinite-control primitive conductor',
    )
    require(
        2**5 * price == 34520 > 256, 'infinite-control full price exceeds its floor'
    )
    result['infinite_control'] = {
        'N': 1,
        'word': word,
        'row': row,
        'content': clearing,
        'paid_price': str(2**5 * price),
    }

    output = BASE / 'output/window_quotients.json'
    output.parent.mkdir(exist_ok=True)
    output.write_text(json.dumps(result, indent=2) + '\n')
    print(
        'Window coverage: 793 norm/pullback rows; 65532 threshold inputs; 54 balanced and 64 unbalanced exact guarded/unrestricted prices; 42 native local indices; 12 same-source prices; nonattainment and exact controls.'
    )
    return result
