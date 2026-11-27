"""Exact debt pruning of the already tested negative endpoint -1.

No real logarithms decide a branch.  K is an odd-step bound, not a bound
on positive endpoint size.  Every live word with <=K odd inputs occurs.
"""
from pathlib import Path
import json
import sys

def search(c, k):
    stack = [(c, 0, 0, 0, '')]
    live = []
    nodes = 0
    while stack:
        y, a, b, o, w = stack.pop()
        nodes += 1
        rem = k - o
        if rem == 0 or 2 ** (a + rem) >= 3 ** (b + rem):
            continue
        stack.append((2 * y, a + 1, b, o, '0' + w))
        if y % 3 == 2:
            yy = (2 * y - 1) // 3
            aa, bb = (a + 1, b + 1)
            if 2 ** aa < 3 ** bb:
                live.append((o + 1, yy, '1' + w))
                aa, bb = (0, 0)
            stack.append((yy, aa, bb, o + 1, '1' + w))
    if not sorted((w for o, y, w in live)) == ['1' * j for j in range(1, k + 1)]:
        raise AssertionError("Exact obligation failed: sorted((w for o, y, w in live)) == ['1' * j for j in range(1, k + 1)]")
    return {'c': c, 'K': k, 'nodes': nodes, 'live': live}
