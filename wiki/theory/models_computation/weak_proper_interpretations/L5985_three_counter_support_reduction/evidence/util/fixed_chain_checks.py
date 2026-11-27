"""Exact structure, separated-gap and dual-ceiling checks for the final chains."""

from collections import Counter
from fractions import Fraction as F
from itertools import product
import json
import random

from runtime import P

rng = random.Random(8537)
rows = json.loads((P / 'forced_pair_checks.json').read_text())['remaining']
phase_rows = json.loads((P / 'chain_phases.json').read_text())['records']
phases = {tuple(map(tuple, r['profile'])): r['phases'][0] for r in phase_rows}
chains = [r for r in rows if r['kind'] == 'rank4_relations1']
remaining = [r for r in rows if r['kind'] != 'rank4_relations1']
if (len(chains), len(remaining)) != (142, 385):
    raise RuntimeError('last-chain census')
checks = Counter()
subtypes = Counter()
for row in chains:
    Q = row['profile']
    A, M, H = phases[tuple(map(tuple, Q))]
    if A != 0 or Q[0][A] != 1 or Q[1][A] not in (1 | 1 << H, 7):
        raise RuntimeError('unexpected readout support')
    for b in (0, 1):
        if not Q[b][M] >> M & 1 or Q[b][M] & ~(1 | 1 << M):
            raise RuntimeError('middle not a forward max row')
        if not Q[b][H] >> H & 1:
            raise RuntimeError('top missing self')
    if not any(Q[b][M] & 1 for b in (0, 1)) or not any(
        Q[b][H] >> M & 1 for b in (0, 1)
    ):
        raise RuntimeError('missing required forward edge')
    all_min = Q[1][A] == 7
    subtypes['all_three' if all_min else 'self_and_top'] += 1
    W = [[[rng.randrange(-5, 6) for _ in range(3)] for _ in range(3)] for _ in range(2)]
    B = max(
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
    reset = tuple(row['word'])

    def step(x, b, weights=W):
        return [
            (min if (b, i) == (1, 0) else max)(
                x[j] + weights[b][i][j] for j in range(3) if Q[b][i] >> j & 1
            )
            for i in range(3)
        ]

    Z = [[[0] * 3 for _ in range(3)] for _ in range(2)]
    for start in product((-100, 0, 100), repeat=3):
        x = list(start)
        for b in reset:
            x = step(x, b, Z)
        if not x[A] <= x[M] <= x[H]:
            raise RuntimeError('reset did not impose full cone')
        checks['full_cone_resets'] += 1
    for n in range(1, 9):
        for word in product((0, 1), repeat=n):
            x = [0, 0, 0]
            sums = [0, 0, 0]
            E = F(0)
            g = 0
            last = None
            for k, b in enumerate(word, 1):
                old = x
                x = step(x, b)
                if old[H] - old[A] > 2 * B:
                    expected = old[A] + W[b][A][A]
                    if b == 1 and all_min:
                        expected = min(expected, old[M] + W[b][A][M])
                    if x[A] != expected:
                        raise RuntimeError('top cap did not decouple')
                    checks['top_cap_decoupling'] += 1
                for i in range(3):
                    sums[i] += W[b][i][i]
                    E = max(E, abs(sums[i] - alpha[i] * k))
                if k >= len(reset) and word[k - len(reset) : k] == reset:
                    last = k
                age = k if last is None else k - last
                g = max(g, age)
                if all_min and alpha[A] > alpha[M]:
                    bound = 64 * B * (g + len(reset) + 2) + 16 * E
                    if abs(x[A] - x[M]) > bound:
                        raise RuntimeError('lower-pair finite error bound')
                    checks['lower_pair_finite_error'] += 1
            if all_min:
                # Exact common moving-ceiling / negated zero-floor identity.
                beta = F(3, 2)
                c = F(7)
                pair = (A, M)
                ceiling = {i: -c for i in pair}
                dual = {i: F(0) for i in pair}
                for k, b in enumerate(word, 1):
                    ceiling = {
                        i: min(
                            beta * k - c,
                            (min if (b, i) == (1, 0) else max)(
                                ceiling[j] + W[b][i][j]
                                for j in pair
                                if Q[b][i] >> j & 1
                            ),
                        )
                        for i in pair
                    }
                    dual = {
                        i: max(
                            0,
                            (max if (b, i) == (1, 0) else min)(
                                dual[j] - W[b][i][j] + beta
                                for j in pair
                                if Q[b][i] >> j & 1
                            ),
                        )
                        for i in pair
                    }
                    if any(ceiling[i] != beta * k - c - dual[i] for i in pair):
                        raise RuntimeError('dual moving-ceiling identity')
                    checks['dual_ceiling_identity'] += 1
if dict(subtypes) != {'self_and_top': 70, 'all_three': 72}:
    raise RuntimeError('chain subtype count')
out = dict(
    last_chain_count=len(chains),
    subtypes=dict(subtypes),
    final_residual_count=len(remaining),
    residual_by_face=dict(Counter(r['kind'] for r in remaining)),
    exact_checks=dict(checks),
    maximum_exhaustive_word_length=8,
    excluded=chains,
    remaining=remaining,
    scope='Exact structural and weighted-interface tests; the common-rate existence proof is author-recorded separately.',
)
(P / 'fixed_chain_checks.json').write_text(json.dumps(out, indent=2) + '\n')
print(
    json.dumps(
        {k: v for k, v in out.items() if k not in ('excluded', 'remaining')}, indent=2
    )
)
