"""Exact finite interfaces for the autonomous-auxiliary rate proof.

No finite rate experiment or successful check proves the asymptotic theorem.
All verdict checks use explicit exceptions, so optimized Python is equivalent.
"""

from collections import Counter
from fractions import Fraction as F
from itertools import product
import json
import random

from runtime import P

rng = random.Random(8531)


def mask(Q, b, a):
    return sum(bool(s & a) << i for i, s in enumerate(Q[b]))


def rank_data(Q):
    I = frozenset(range(4))
    todo = [I]
    words = {I: ()}
    for X in todo:
        for b in (0, 1):
            Y = frozenset(mask(Q, b, a) for a in X)
            if Y not in words:
                words[Y] = words[X] + (b,)
                todo.append(Y)
    X = min(todo, key=len)
    return X, words[X]


aux_counts = Counter()
for row in product((1, 2, 3), repeat=4):
    Q = (row[:2], row[2:])
    image, w = rank_data(Q)
    aux_counts[len(image)] += 1
    if len(image) == 3:
        T = next(iter(image - {0, 3}))
        if any(mask(Q, b, T) != T for b in (0, 1)):
            raise RuntimeError(('non-invariant rank-three cut', Q, T))
        hi = 0 if T == 1 else 1
        lo = 1 - hi
        if any(Q[b][lo] != 1 << lo or not Q[b][hi] & (1 << hi) for b in (0, 1)):
            raise RuntimeError(('not triangular', Q, T))
    if len(image) == 4:
        if any(sorted(Q[b]) != [1, 2] for b in (0, 1)):
            raise RuntimeError(('not a permutation', Q))

rows = json.loads((P / 'image_geometry.json').read_text())['rows']
excluded, remaining = [], []
for row in rows:
    autonomous = all(not row['profile'][b][i] & 1 for b in (0, 1) for i in (1, 2))
    (excluded if autonomous else remaining).append(row)
if len(excluded) != 78 or len(remaining) != 571:
    raise RuntimeError('unexpected finite structural count')

checks = Counter()
witnesses = []
for case in range(40):
    self_odd = case % 4 != 0
    z, a = rng.randrange(-4, 5), rng.randrange(-4, 5)
    initial = rng.randrange(0, 15)
    l, u = F(rng.randrange(0, 9), 2), F(rng.randrange(0, 9), 2)
    alpha = F(z + a, 2)
    for n in range(1, 9):
        for word in product((0, 1), repeat=n):
            # Arbitrary nonnegative barriers: not an assumed counter output.
            lower = [F(0)] + [
                max(F(0), l * k + ((k * 3 + case) % 7 - 3)) for k in range(1, n + 1)
            ]
            upper = [F(0)] + [
                max(F(0), u * k + ((k * 5 + case) % 7 - 3)) for k in range(1, n + 1)
            ]
            error = max(
                [F(0)]
                + [
                    abs((lower if b == 0 else upper)[k] - (l if b == 0 else u) * k)
                    for k, b in enumerate(word, 1)
                ]
            )
            inc = [F(0)]
            for b in word:
                inc.append(inc[-1] + (a if b else z))
            delta_error = (
                max(abs(inc[k] - alpha * k) for k in range(n + 1)) if self_odd else F(0)
            )
            gap = run = 0
            previous = None
            for b in word:
                run = run + 1 if b == previous else 1
                gap = max(gap, run)
                previous = b
            B = max(abs(z), abs(a)) if self_odd else abs(z)
            R = max(l, u, abs(alpha)) if self_odd else max(l, u)
            bound = initial + error + 2 * delta_error + (R + B) * (gap + 1)
            value = F(initial)
            upper_comparison = F(initial)
            lower_comparison = F(initial)
            for k, b in enumerate(word, 1):
                if b == 0:
                    value = max(value + z, lower[k])
                    upper_comparison = max(upper_comparison + z, lower[k])
                    lower_comparison += z
                else:
                    old = value
                    value = min(max(0, value + a), upper[k]) if self_odd else upper[k]
                    if self_odd:
                        direct = max(0, min(old + a, upper[k]))
                        if value != direct:
                            raise RuntimeError('floor/min distribution')
                        upper_comparison = max(0, upper_comparison + a)
                        lower_comparison = min(lower_comparison + a, upper[k])
                if self_odd:
                    if not lower_comparison <= value <= upper_comparison:
                        raise RuntimeError('scalar envelope comparison')
                    # Explicit unrolling of the two comparison recurrences.
                    upper_terms = [initial + inc[k]]
                    lower_terms = [initial + inc[k]]
                    for j in range(1, k + 1):
                        if word[j - 1] == 0:
                            upper_terms.append(lower[j] + inc[k] - inc[j])
                        else:
                            upper_terms.append(inc[k] - inc[j])
                            lower_terms.append(upper[j] + inc[k] - inc[j])
                    if upper_comparison != max(upper_terms) or lower_comparison != min(
                        lower_terms
                    ):
                        raise RuntimeError('unrolling identity')
                    checks['unrolling_and_comparison'] += 1
                if l > u:
                    rate = l if b == 0 else u
                else:
                    rate = min(u, max(l, alpha)) if self_odd else u
                if abs(value - rate * k) > bound:
                    raise RuntimeError(
                        ('finite rate bound', case, word, k, value, rate, bound)
                    )
                checks['finite_rate_bound'] += 1
            if case < 8 and n == 8 and word == (0, 1) * 4:
                witnesses.append(
                    dict(
                        case=case,
                        self_odd=self_odd,
                        z=z,
                        a=a,
                        lower_rate=str(l),
                        upper_rate=str(u),
                        final=str(value),
                        bound=str(bound),
                    )
                )

out = dict(
    auxiliary_support_counts=dict(aux_counts),
    autonomous_support_count=16 * 3**4,
    newly_excluded_count=len(excluded),
    residual_count=len(remaining),
    newly_excluded_by_face=dict(Counter(r['kind'] for r in excluded)),
    exact_checks=dict(checks),
    scalar_case_count=40,
    maximum_exhaustive_word_length=8,
    finite_examples=witnesses,
    remaining=remaining,
    scope='Finite structural and exact scalar proof-interface checks; no asymptotic or Collatz proof certificate.',
)
(P / 'autonomous_checks.json').write_text(json.dumps(out, indent=2) + '\n')
print(
    json.dumps(
        {k: v for k, v in out.items() if k not in ('remaining', 'finite_examples')},
        indent=2,
    )
)
