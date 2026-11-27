"""Exact replay of five finite fits, their counterexamples and the residual input."""

from collections import Counter
from fractions import Fraction as F
from runtime import P, ASSETS
import json

models = json.loads((ASSETS / 'failed_models.json').read_text())
if len(models) != 5:
    raise RuntimeError('model coverage')
comparisons = failures = control_edges = 0
for index, model in enumerate(models):
    S = model['supports']
    W = [[[F(x) for x in row] for row in mat] for mat in model['weights']]
    initial = list(map(F, model['initial']))
    if len(initial) != 3 or min(initial) < 0 or len(S) != 2 or len(W) != 2:
        raise RuntimeError('model dimension or initialization')
    if any(
        len(S[b]) != 3
        or len(W[b]) != 3
        or any(
            not S[b][i]
            or len(set(S[b][i])) != len(S[b][i])
            or not set(S[b][i]) <= {0, 1, 2}
            or len(W[b][i]) != 3
            for i in range(3)
        )
        for b in (0, 1)
    ):
        raise RuntimeError('support or weight domain')
    if 0 not in S[0][0] or W[0][0][0] < -1 or len(S[1][0]) < 2:
        raise RuntimeError('weak zero or genuine-min support condition')

    def state(n):
        if n < 1:
            raise RuntimeError('not a positive integer')
        x = initial
        for bit in bin(n)[3:]:
            b = int(bit)
            x = [
                max(
                    0,
                    (min if (b, i) == (1, 0) else max)(
                        x[j] + W[b][i][j] for j in S[b][i]
                    ),
                )
                for i in range(3)
            ]
        return x

    def value(n):
        return n.bit_length() - 1 + state(n)[0]

    for x, y in model['comparisons']:
        if value(x) < value(y):
            raise RuntimeError(('fitted comparison', index, x, y))
        comparisons += 1
    for failure in model['failures']:
        x, y = failure['x'], failure['y']
        if x % 2 != 1 or y != (3 * x + 1) // 2:
            raise RuntimeError('not an actual odd edge')
        slack = value(x) - value(y)
        if slack != F(failure['slack']) or slack >= 0:
            raise RuntimeError(('negative slack replay', index, x, y))
        m = x // 2
        joint = [state(n) for n in (m, 3 * m, 3 * m + 1, 3 * m + 2)]
        if joint != [list(map(F, row)) for row in failure['joint']]:
            raise RuntimeError('actual comparison tuple')
        failures += 1
    for start, stop, expected in ((3, 5, 1), (27, 445, 23), (41, 167, 25)):
        n = start
        for _ in range(expected):
            nxt = n // 2 if n % 2 == 0 else (3 * n + 1) // 2
            if value(n) < value(nxt):
                raise RuntimeError(('control edge', index, n, nxt))
            n = nxt
            control_edges += 1
        if n != stop:
            raise RuntimeError('control endpoint')
if [len(m['comparisons']) for m in models] != [49, 67, 72, 77, 82] or failures != 25:
    raise RuntimeError('witness input coverage')

cfg = json.loads((ASSETS / 'necessary_formula.json').read_text())
rows = json.loads((P / 'fixed_chain_checks.json').read_text())['remaining']
key = lambda q: tuple(map(tuple, q))
actual = {key(r['profile']) for r in rows}
retained = {key(q) for q in cfg['profiles']}
if actual != retained or len(actual) != 385 or len(cfg['profiles']) != 385:
    raise RuntimeError('retained residual list mismatch')
counts = Counter(r['kind'] for r in rows)
expected = {
    'rank4_relations0_complement': 73,
    'rank4_relations0_noncomplement': 108,
    'rank5_relations2': 204,
}
if dict(counts) != expected:
    raise RuntimeError(('residual image counts', counts))
pairs = [tuple(p) for p in cfg['config']['comparisons']]
if len(set(pairs)) != 87 or len(pairs) != 87:
    raise RuntimeError('necessary comparison coverage')
for model in models:
    if not set(map(tuple, model['comparisons'])) <= set(pairs):
        raise RuntimeError('missing fitted necessary comparison')
    if not {(f['x'], f['y']) for f in model['failures']} <= set(pairs):
        raise RuntimeError('missing counterexample comparison')
rank = json.loads((P / 'support_faces.json').read_text())
shape = json.loads((P / 'face_shapes.json').read_text())
if (
    rank['total'] != 38416
    or rank['relevant_collapsing'] != 31493
    or len(shape['remaining']) != 649
):
    raise RuntimeError('complete census totals')
if rank['minimal_rank'] != {
    'd3_rank3': 5882,
    'd2_rank3': 392,
    'd3_rank4': 427,
    'd3_rank5': 222,
}:
    raise RuntimeError(('minimum rank census', rank['minimal_rank']))
print(
    json.dumps(
        dict(
            models=5,
            comparisons=comparisons,
            failures=failures,
            control_edges=control_edges,
            residual_profiles=385,
            necessary_comparisons=87,
        )
    )
)
