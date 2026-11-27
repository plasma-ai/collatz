"""Exact forced-block reduction and moving-floor comparison checks."""

from collections import Counter
from fractions import Fraction as F
from itertools import product
import json
import random

from runtime import P

rng = random.Random(8536)
all_rows = json.loads((P / 'feedback_checks.json').read_text())['remaining']
chains = json.loads((P / 'chain_phases.json').read_text())['records']
middle = [r for r in chains if r['phases'][0].index(0) == 1]
excluded_keys = {tuple(map(tuple, r['profile'])) for r in middle}
remaining = [
    r for r in all_rows if tuple(map(tuple, r['profile'])) not in excluded_keys
]
if (len(middle), len(remaining)) != (24, 527):
    raise RuntimeError('forced-block count')
checks = Counter()
for row in middle:
    Q = row['profile']
    low, readout, high = row['phases'][0]
    if readout != 0 or any(Q[b][low] != 1 << low for b in (0, 1)):
        raise RuntimeError('anchor not autonomous')
    if Q[0][0] != (1 | 1 << low) or Q[1][0] != (1 | 1 << high):
        raise RuntimeError('unexpected middle support')
    if not all(Q[b][high] >> high & 1 for b in (0, 1)) or not any(
        Q[b][high] & 1 for b in (0, 1)
    ):
        raise RuntimeError('missing pair self or cross edge')
    pair = (0, high)
    # All arbitrary strict orderings become A<=H after a fixed short word.
    good_word = None
    for n in range(1, 5):
        for word in product((0, 1), repeat=n):
            good = True
            for start in ((0, 1), (1, 0)):
                x = dict(zip(pair, start))
                for b in word:
                    x = {
                        i: (min if (b, i) == (1, 0) else max)(
                            x[j] for j in pair if Q[b][i] >> j & 1
                        )
                        for i in pair
                    }
                good &= x[0] <= x[high]
            if good:
                good_word = word
                break
        if good_word is not None:
            break
    if good_word is None:
        raise RuntimeError('no two-level pair reset')
    checks['exact_pair_resets'] += 1
    for case in range(2):
        W = [
            [[F(rng.randrange(-4, 5)) for _ in range(3)] for _ in range(3)]
            for _ in range(2)
        ]
        initial = [F(rng.randrange(0, 9)) for _ in range(3)]
        M = max(abs(a) for mat in W for r in mat for a in r)
        beta = max(F(0), (W[0][low][low] + W[1][low][low]) / 2)
        for n in range(1, 8):
            for word in product((0, 1), repeat=n):
                trajectory = [initial]
                for b in word:
                    old = trajectory[-1]
                    trajectory.append(
                        [
                            max(
                                0,
                                (min if (b, i) == (1, 0) else max)(
                                    old[j] + W[b][i][j]
                                    for j in range(3)
                                    if Q[b][i] >> j & 1
                                ),
                            )
                            for i in range(3)
                        ]
                    )
                E = max(abs(x[low] - beta * k) for k, x in enumerate(trajectory))
                c = E + M + max(initial)
                shifted = {i: max(initial) for i in pair}
                unforced = {i: initial[i] for i in pair}
                for k, b in enumerate(word, 1):
                    shifted = {
                        i: max(
                            0,
                            (min if (b, i) == (1, 0) else max)(
                                shifted[j] + W[b][i][j] - beta
                                for j in pair
                                if Q[b][i] >> j & 1
                            ),
                        )
                        for i in pair
                    }
                    unforced = {
                        i: max(
                            0,
                            (min if (b, i) == (1, 0) else max)(
                                unforced[j] + W[b][i][j]
                                for j in pair
                                if Q[b][i] >> j & 1
                            ),
                        )
                        for i in pair
                    }
                    if any(
                        not unforced[i] <= trajectory[k][i] <= shifted[i] + beta * k + c
                        for i in pair
                    ):
                        raise RuntimeError('moving-floor comparison')
                    checks['moving_floor_comparisons'] += 1

out = dict(
    forced_pair_count=len(middle),
    final_residual_count=len(remaining),
    residual_by_face=dict(Counter(r['kind'] for r in remaining)),
    exact_checks=dict(checks),
    maximum_exhaustive_word_length=7,
    excluded=middle,
    remaining=remaining,
    scope='Exact support and moving-floor comparisons; universal rates use the stated author rank-three and arithmetic arguments.',
)
(P / 'forced_pair_checks.json').write_text(json.dumps(out, indent=2) + '\n')
print(
    json.dumps(
        {k: v for k, v in out.items() if k not in ('excluded', 'remaining')}, indent=2
    )
)
