"""Exact arithmetic checks for complete return cells; author evidence."""

from __future__ import annotations

from collections import deque

from .cells import canonical, ceil, cells
from .checks import require


def solve(w, ell, limit=200000):
    w, xs, ls, order, c = canonical(w)
    k, a = (len(w), sum(w))
    cs = cells(w, ls, ell)
    lo = [ceil(c)] * k
    hi = [ceil(2 * c) - 1] * k
    pp = [1] * k
    bb = [0] * k
    den = 1
    constraints = []
    for t in range(ell + 1):
        centers = [(j + t) % k for j in order]
        for i in range(k):
            lo[i] = max(lo[i], ceil((den * c + bb[i]) / pp[i]))
            hi[i] = min(hi[i], ceil((den * 2 * c + bb[i]) / pp[i]) - 1)
        for left, right in zip(centers, centers[1:]):
            constraints.append(
                (left, right, pp[left], pp[right], bb[right] - bb[left] + den)
            )
        for i in range(k):
            prev = (i - t - 1) % k
            s = (prev + 1) * a // k - prev * a // k
            pp[i] *= 2**s
            bb[i] = 2**s * bb[i] + den * 2 ** ls[prev]
        den *= 3
    out = [[] for _ in w]
    for q, (left, right, aa, dd, bb0) in enumerate(constraints):
        out[left].append(q)

    def round_up(i, x):
        r, m = cs[i]
        return r + m * ((x - r + m - 1) // m)

    values = [round_up(i, lo[i]) for i in range(k)]
    if any((values[i] > hi[i] for i in range(k))):
        return {'pass': False, 'reason': 'individual guarded cell', 'updates': 0}
    queue = deque(range(len(constraints)))
    updates = 0
    while queue:
        q = queue.popleft()
        left, right, aa, dd, b0 = constraints[q]
        bound = (aa * values[left] + b0 + dd - 1) // dd
        value = round_up(right, bound)
        if value > values[right]:
            values[right] = value
            updates += 1
            if value > hi[right]:
                return {
                    'pass': False,
                    'reason': 'joint rank constraint',
                    'updates': updates,
                    'failed_phase': right,
                    'failed_value': value,
                    'upper': hi[right],
                }
            queue.extend(out[right])
        if updates > limit:
            return {
                'pass': None,
                'reason': 'declared finite test limit',
                'updates': updates,
            }
    require(
        all(
            (aa * values[l] + b0 <= dd * values[r] for l, r, aa, dd, b0 in constraints)
        ),
        'all((aa * values[l] + b0 <= dd * values[r] for l, r, aa, dd, b0 in constraints))',
    )
    require(
        all((lo[i] <= values[i] <= hi[i] for i in range(k))),
        'all((lo[i] <= values[i] <= hi[i] for i in range(k)))',
    )
    v = values.copy()
    for t in range(ell + 1):
        require(
            [v[j] for j in order] == sorted(v) and len(set(v)) == k,
            '[v[j] for j in order] == sorted(v) and len(set(v)) == k',
        )
        require(all((c <= u < 2 * c for u in v)), 'all((c <= u < 2 * c for u in v))')
        require(
            all((u % 2 ** (l + 1) == 2**l for u, l in zip(v, ls))),
            'all((u % 2 ** (l + 1) == 2 ** l for u, l in zip(v, ls)))',
        )
        if t < ell:
            vv = []
            for j in range(k):
                s = (j + 1) * a // k - j * a // k
                num = 2**s * v[(j + 1) % k] - 2 ** ls[j]
                require(num % 3 == 0, 'num % 3 == 0')
                vv.append(num // 3)
            v = vv
    return {
        'pass': True,
        'reason': 'all finite constraints',
        'updates': updates,
        'values': values,
        'last_predecessor_values': v,
    }
