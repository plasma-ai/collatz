"""Exact pd windows and odd counts for the formal ramp."""
from proof_checks import require, checker
rows = []
for n in range(2, 101):
    t = 3 * n * (n - 1) // 2
    nxt = 6 - 2 * t
    starts = [6 * j - 3 * j * (j - 1) for j in range(n + 1, n + 102)]
    require(max(starts) == nxt, 'max(starts) == nxt')
    pd = []
    for i in range(3 * n):
        depth = max(2 * n - i, 0)
        B = 3 * depth - 2 * (t + i)
        if B >= nxt:
            pd.append(i)
    require(pd == list(range((6 * n - 6) // 5 + 1)), 'pd == list(range((6 * n - 6) // 5 + 1))')
    mindepth = 2 * n - max(pd)
    require(5 * mindepth >= 4 * n + 6, '5 * mindepth >= 4 * n + 6')
    O = n * (n + 1)
    T = 3 * n * (n + 1) // 2
    require(3 * O == 2 * T, '3 * O == 2 * T')
    if n in (2, 3, 10, 100):
        rows.append(dict(n=n, first_time=t, last_pd_offset=max(pd), minimum_pd_depth=mindepth, odd=O, total=T))
