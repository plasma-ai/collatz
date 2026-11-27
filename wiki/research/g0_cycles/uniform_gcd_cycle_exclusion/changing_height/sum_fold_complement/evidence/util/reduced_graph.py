"""Exact reduced-forcing graph closure; fails on a resource cap, never infers it.

No fixed-width arithmetic. Default proves the two height-35 maximal buckets.
Every seed and every permitted successor is explored; a closure with no
reversal edge excludes every odd-reversal walk for the stated (H,c).
"""
import sys

def closure(H, c, cap=8000000):
    if not (c > 0 and c % 2 and c % 3):
        raise RuntimeError('Failed obligation: c > 0 and c % 2 and c % 3')
    seen = set()
    stack = []
    eligible = []
    maxv = 0
    maxabs = 0
    for seed in range(1, (c - 1) // 3 + 1, 2):
        if not 3 * seed < c:
            raise RuntimeError('Failed obligation: 3 * seed < c')
        stack.append(seed)
        while stack:
            x = stack.pop()
            while x not in seen:
                seen.add(x)
                if len(seen) > cap:
                    raise RuntimeError('finite resource cap reached; no conclusion')
                n = 3 * x - c
                if not n:
                    raise RuntimeError('Failed obligation: n')
                v = (abs(n) & -abs(n)).bit_length() - 1
                y = n // (1 << v)
                if not y % 2:
                    raise RuntimeError('Failed obligation: y % 2')
                maxv = max(maxv, v)
                maxabs = max(maxabs, abs(x))
                if v > H:
                    eligible.append((x, v, -y))
                    stack.append(-y)
                x = y
    for x in seen:
        n = 3 * x - c
        v = (abs(n) & -abs(n)).bit_length() - 1
        y = n // (1 << v)
        if not y in seen:
            raise RuntimeError('Failed obligation: y in seen')
        if v > H:
            if not -y in seen:
                raise RuntimeError('Failed obligation: -y in seen')
    if not not eligible:
        raise RuntimeError('Failed obligation: not eligible')
    result = dict(H=H, c=c, vertices=len(seen), max_valuation=maxv, max_absolute_state=maxabs, reversal_edges=len(eligible))
    print(result, flush=True)
    return result
if __name__ == '__main__':
    jobs = [(35, 3937), (35, 122921)]
    if len(sys.argv) > 1:
        jobs = [tuple(map(int, pair.split(':'))) for pair in sys.argv[1:]]
    for H, c in jobs:
        closure(H, c)
