"""Exact structural and weighted-error interfaces for the feedback proofs."""

from collections import Counter
from fractions import Fraction as F
from itertools import product
import json
import random

from runtime import P

rng = random.Random(8534)
rows = json.loads((P / 'autonomous_checks.json').read_text())['remaining']
anchored, cyclic, remaining = [], [], []
cyclic_profiles = [[[1, 2, 4], [3, 6, 5]], [[1, 2, 4], [5, 3, 6]]]
for row in rows:
    Q = row['profile']
    eligible = False
    for anchor in (1, 2):
        other = 3 - anchor
        a, c = 1 << anchor, 1 << other
        if (
            all(Q[b][anchor] == a and Q[b][other] & c for b in (0, 1))
            and Q[0][0] & ~(1 | a) == 0
            and Q[1][0] & a
            and any(Q[b][other] & a for b in (0, 1))
        ):
            anchored.append({**row, 'anchor': anchor})
            eligible = True
            break
    if eligible:
        continue
    if Q in cyclic_profiles:
        cyclic.append(row)
    else:
        remaining.append(row)
if (len(anchored), len(cyclic), len(remaining)) != (18, 2, 551):
    raise RuntimeError('structural census mismatch')

Q = cyclic_profiles[0]


def step(x, b, W, floor=False):
    y = [
        (min if (b, i) == (1, 0) else max)(
            x[j] + W[b][i][j] for j in range(3) if Q[b][i] >> j & 1
        )
        for i in range(3)
    ]
    return [max(0, a) for a in y] if floor else y


checks = Counter()
for case in range(30):
    W = [[[rng.randrange(-5, 6) for _ in range(3)] for _ in range(3)] for _ in range(2)]
    M = max(
        1,
        max(
            abs(W[b][i][j])
            for b in (0, 1)
            for i in range(3)
            for j in range(3)
            if Q[b][i] >> j & 1
        ),
    )
    alpha = [F(W[0][i][i] + W[1][i][i], 2) for i in range(3)]
    for x in product((-100, 0, 100), repeat=3):
        Z = [[[0] * 3 for _ in range(3)] for _ in range(2)]
        reset = step(step(list(x), 1, Z), 1, Z)
        if reset != [min(x[0], x[1]), max(x), max(x[0], x[2])]:
            raise RuntimeError('three-level cone reset')
        checks['exact_cone_reset'] += 1
    for n in range(1, 9):
        for word in product((0, 1), repeat=n):
            h = [0, 0, 0]
            sums = [0, 0, 0]
            E = F(0)
            last = None
            g = 0
            for k, b in enumerate(word, 1):
                old = h
                h = step(h, b, W)
                if old[1] - old[0] > 2 * M:
                    if h[0] != old[0] + W[b][0][0]:
                        raise RuntimeError('min failed to decouple across gap')
                    checks['large_gap_decoupling'] += 1
                for i in range(3):
                    sums[i] += W[b][i][i]
                    E = max(E, abs(sums[i] - alpha[i] * k))
                if k >= 2 and word[k - 2 : k] == (1, 1):
                    last = k
                age = k if last is None else k - last
                g = max(g, age)
                if last is not None:
                    cone_error = 2 * M * (2 + age)
                    if h[0] > h[2] + cone_error or h[2] > h[1] + cone_error:
                        raise RuntimeError('weighted cone approximation')
                    checks['weighted_cone_order'] += 1
                if alpha[0] >= max(alpha[1:]):
                    bound = 32 * M * (g + 3) + 16 * E
                    if max(h) - min(h) > bound:
                        raise RuntimeError('finite spread bound')
                    checks['finite_spread_bound'] += 1


out = dict(
    new_anchored_count=len(anchored),
    new_cycle_count=len(cyclic),
    final_residual_count=len(remaining),
    final_residual_by_face=dict(Counter(r['kind'] for r in remaining)),
    exact_checks=dict(checks),
    random_weight_cases=30,
    maximum_exhaustive_word_length=8,
    anchored=anchored,
    cyclic=cyclic,
    remaining=remaining,
    scope='Finite exact interfaces only; universal rates and Collatz exclusion are author proofs in the accompanying text.',
)
(P / 'feedback_checks.json').write_text(json.dumps(out, indent=2) + '\n')
print(
    json.dumps(
        {
            k: v
            for k, v in out.items()
            if k not in ('anchored', 'cyclic', 'remaining', 'model_replays')
        },
        indent=2,
    )
)
