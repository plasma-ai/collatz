"""Exact phase and stationary-law inputs for the chain inversion filter."""

from collections import Counter, defaultdict
from fractions import Fraction as F
import json

from runtime import P

rows = json.loads((P / 'feedback_checks.json').read_text())['remaining']


def step(Q, b, A):
    return sum(
        (bool(s & A) if b == 0 or i != 0 else s & A == s) << i
        for i, s in enumerate(Q[b])
    )


def phase(image):
    cuts = sorted((a for a in image if a not in (0, 7)), key=int.bit_count)
    low, mid, high = 7 ^ cuts[1], cuts[1] ^ cuts[0], cuts[0]
    if sorted((low, mid, high)) != [1, 2, 4]:
        raise RuntimeError('not a three-level chain')
    return tuple(a.bit_length() - 1 for a in (low, mid, high))


def stationary(T):
    n = len(T)
    mat = []
    for j in range(n - 1):
        mat.append(
            [sum(F(t == j, 2) for t in T[i]) - F(i == j) for i in range(n)] + [F(0)]
        )
    mat.append([F(1)] * n + [F(1)])
    for c in range(n):
        pivot = next((i for i in range(c, n) if mat[i][c]), None)
        if pivot is None:
            raise RuntimeError('stationary law not uniquely solved')
        mat[c], mat[pivot] = mat[pivot], mat[c]
        div = mat[c][c]
        mat[c] = [a / div for a in mat[c]]
        for i in range(n):
            if i == c:
                continue
            a = mat[i][c]
            mat[i] = [x - a * y for x, y in zip(mat[i], mat[c])]
    pi = [row[-1] for row in mat]
    if any(a <= 0 for a in pi) or sum(pi) != 1:
        raise RuntimeError('invalid positive stationary law')
    if any(
        sum(pi[i] * sum(F(t == j, 2) for t in T[i]) for i in range(n)) != pi[j]
        for j in range(n)
    ):
        raise RuntimeError('stationarity identity')
    return pi


records = []
checks = Counter()
for row in rows:
    if row['kind'] != 'rank4_relations1':
        continue
    Q = row['profile']
    images = [tuple(a) for a in row['phase_images']]
    phases = [phase(a) for a in images]
    T = []
    for image in images:
        T.append(
            [images.index(tuple(sorted(step(Q, b, a) for a in image))) for b in (0, 1)]
        )
    for s in range(len(T)):
        q = s
        for b in row['word']:
            q = T[q][b]
        if images[q] != tuple(row['image']):
            raise RuntimeError('phase reset failed')
        checks['phase_resets'] += 1
    pi = stationary(T)
    coefficients = [defaultdict(F) for _ in range(3)]
    for s, q in enumerate(phases):
        for b in (0, 1):
            out = phases[T[s][b]]
            for r in range(3):
                i, j = out[r], q[r]
                support = {k for k in range(3) if Q[b][i] >> k & 1}
                if j not in support:
                    raise RuntimeError('missing self-lane argument')
                ranks = {q.index(k) for k in support}
                if (b, i) == (1, 0):
                    if min(ranks) < r:
                        raise RuntimeError('min cross argument below lane')
                elif max(ranks) > r:
                    raise RuntimeError('max cross argument above lane')
                coefficients[r][b, i, j] += pi[s] / 2
                checks['lane_support_rows'] += 1
    if any(sum(c.values()) != 1 for c in coefficients):
        raise RuntimeError('lane drift coefficient sum')
    records.append(
        dict(
            profile=Q,
            phases=phases,
            transitions=T,
            stationary=list(map(str, pi)),
            coefficients=[
                [
                    dict(bit=b, output=i, input=j, coefficient=str(a))
                    for (b, i, j), a in sorted(c.items())
                ]
                for c in coefficients
            ],
        )
    )
if len(records) != 166:
    raise RuntimeError('chain-profile count')
out = dict(
    profile_count=len(records),
    phase_size_counts=dict(Counter(len(r['phases']) for r in records)),
    exact_checks=dict(checks),
    records=records,
    scope='Exact finite phase and rational coefficient checks; the ordered-lane rate implication is an author proof.',
)
(P / 'chain_phases.json').write_text(json.dumps(out, indent=2) + '\n')
print(json.dumps({k: v for k, v in out.items() if k != 'records'}, indent=2))
