"""Finite native escape classification and leaf-to-root ancestry heights.
The returned image ranks count vertices above each height threshold."""

from array import array
from collections import Counter
from .common import require

def native(a, c, x):
    return x // 2 if x % 2 == 0 else (a * x + c) // 2

def forest(a, c, Y):
    status = bytearray(Y)
    for start in range(1, Y):
        if status[start]:
            continue
        x, chain = (start, [])
        while 0 < x < Y and status[x] == 0:
            status[x] = 1
            chain.append(x)
            x = native(a, c, x)
        outcome = 3 if x >= Y or (0 < x < Y and status[x] == 3) else 2
        for v in chain:
            status[v] = outcome
    require(1 not in status, 'certificate obligation')
    deg = bytearray(Y)
    height = array('I', [0]) * Y
    deepest = array('I', [0]) * Y
    for x in range(1, Y):
        if status[x] == 3:
            y = native(a, c, x)
            if y < Y:
                deg[y] += 1
    queue = array('I', (x for x in range(1, Y) if status[x] == 3 and deg[x] == 0))
    for x in queue:
        deepest[x] = x
    pos = 0
    while pos < len(queue):
        x = queue[pos]
        pos += 1
        y = native(a, c, x)
        if y >= Y:
            continue
        if height[x] + 1 > height[y]:
            height[y] = height[x] + 1
            deepest[y] = deepest[x]
        deg[y] -= 1
        if deg[y] == 0:
            queue.append(y)
    require(len(queue) == status.count(3), 'certificate obligation')
    hist = Counter((height[x] for x in queue))
    H = 1 + max(hist, default=-1)
    ranks = [0] * (H + 1)
    for m in range(H - 1, -1, -1):
        ranks[m] = ranks[m + 1] + hist[m]
    return (status, height, deepest, queue, ranks)
