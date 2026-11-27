"""Direct Gamma intervals, separate from the residue-tree construction."""

from fractions import Fraction as F


def length(m, cap=200):
    x, lam = m, F(1)
    lower, upper = F(m + 1), F(2 * m + 5, 2)
    for n in range(1, cap + 1):
        e = x % 2
        x = (3 * x + 1) // 2 if e else x // 2
        lam *= F(3 if e else 1, 2)
        lower = max(lower, F(x + 1) / lam)
        upper = min(upper, F(2 * x + 5, 2) / lam)
        if lower >= upper:
            return n - 1
    raise RuntimeError('direct replay cap reached')


def run(small, large):
    count, maximum, violations = 0, 0, []
    for m in range(1, 2**12):
        n = length(m)
        count += n >= 12
        maximum = max(maximum, n)
        if 16 * m * m < 2**n:
            violations.append((m, n))
    if count != small['fixed_sources_followed'] or violations != small['violations']:
        raise RuntimeError('small direct/source-tree disagreement')
    if maximum != small['longest'][0][0]:
        raise RuntimeError('small maximum mismatch')
    records = large['longest'] + large['largest_QS_ratios']
    for n, m in records:
        if length(m) != n:
            raise RuntimeError(f'large direct replay fails for source {m}')
    return {
        'small_sources': 2**12 - 1,
        'depth_12_survivors': count,
        'small_maximum_length': maximum,
        'large_replays': len(records),
    }
