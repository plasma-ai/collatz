"""Legal-prefix BFS and a separate cyclic-inequality enumeration."""
from io_paths import ASSETS, OUT, require
from collections import deque
from fractions import Fraction as F
from itertools import product
from math import prod

def apply_l(q, m, v):
    return tuple((q[i] * v[i] - m * v[i - 1] for i in range(len(q))))

def inverse(q, m, c):
    slope, offset = (F(1), F(0))
    for qi, ci in zip(q, c):
        slope, offset = (m * slope / qi, (m * offset + ci) / qi)
    if slope >= 1:
        raise ValueError('positive-conductor hypothesis fails')
    previous = offset / (1 - slope)
    result = []
    for qi, ci in zip(q, c):
        previous = (m * previous + ci) / qi
        result.append(previous)
    return tuple(result)

def reachable(initial, q, m, cap, reverse=False):
    zero = (0,) * len(q)
    seen, todo = ({zero}, deque([zero]))
    while todo:
        v = todo.popleft()
        delta = apply_l(q, m, v)
        c = tuple((si + li if reverse else si - li for si, li in zip(initial, delta)))
        for i in range(len(q)):
            if v[i] >= cap[i]:
                continue
            source, threshold = ((i + 1) % len(q), m) if reverse else (i, q[i])
            if c[source] < threshold:
                continue
            new = list(v)
            new[i] += 1
            new = tuple(new)
            if new not in seen:
                if len(seen) >= 1000000:
                    raise RuntimeError('prefix enumeration exhausted its guard')
                seen.add(new)
                todo.append(new)
    return seen

def script_region(source, q, m, cap=None):
    """Enumerate the balance region with cyclic inequalities, not a full box."""
    bounds = [v.numerator // v.denominator for v in inverse(q, m, source)]
    if cap is not None:
        bounds = [min(a, b) for a, b in zip(bounds, cap)]
    if min(bounds) < 0:
        return set()
    answer = set()

    def visit(prefix):
        i = len(prefix)
        if i == len(q):
            if q[0] * prefix[0] - m * prefix[-1] <= source[0]:
                answer.add(tuple(prefix))
            return
        upper = bounds[i]
        if i:
            upper = min(upper, (source[i] + m * prefix[-1]) // q[i])
        for value in range(upper + 1):
            visit(prefix + [value])
    visit([])
    return answer
