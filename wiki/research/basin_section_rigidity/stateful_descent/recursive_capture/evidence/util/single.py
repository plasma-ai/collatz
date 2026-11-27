"""Complete one-P-run inverse minima and tests of the proposed outer rank.

For a fixed positive original n and current x>0, any paying P^s V^t
has P^s(x)+1 < (n+1)^2. Hence the loop below exhausts this language
without an inverse-horizon guess or a smaller-orbit oracle.
"""
from fractions import Fraction as F
from pathlib import Path
import json

def S(n):
    return (3 * n + 1) // 2 if n % 2 else 3 * n // 4 if n % 4 == 0 else (n - 2) // 4

def query(n, x):
    if not (n > 0 and x >= 0):
        raise RuntimeError('mathematical check failed')
    if x == 0:
        return (0, 0, 0)
    y = x
    s = 0
    best = None
    while y + 1 < (n + 1) ** 2:
        q = y + 1
        t = 0
        while q % 3 == 0:
            q //= 3
            t += 1
        m = 2 ** t * q - 1
        if m < n and (best is None or m < best[0]):
            best = (m, s, t)
        y = 4 * y + 2
        s += 1
    return best

def normal(x):
    ans = query(x, x)
    return x if ans is None else ans[0]

def brute(n, x, smax, tmax):
    best = None
    y = x
    for s in range(smax + 1):
        z = y
        for t in range(tmax + 1):
            if z < n and (best is None or z < best):
                best = z
            if z % 3 != 2:
                break
            z = (2 * z - 1) // 3
        y = 4 * y + 2
    return best
comparisons = 0
for n in range(1, 101):
    for x in range(1, 151):
        ans = query(n, x)
        got = ans[0] if ans is not None else None
        if not got == brute(n, x, 15, 35):
            raise RuntimeError('mathematical check failed')
        comparisons += 1
if not (normal(3) == 3 and normal(5) == 3 and (S(3) == 5)):
    raise RuntimeError('mathematical check failed')
if not (4 * 3 // 3 == 4 and S(4) == 3):
    raise RuntimeError('mathematical check failed')
spine = []
x = 3
for i in range(5):
    spine.append(dict(time=i, x=x, answer=query(3, x)))
    x = S(x)
if not spine[-1]['answer'][0] < 3:
    raise RuntimeError('mathematical check failed')
original = 13
height = (original + 1) ** 2
seen = {original}
todo = [original]
while todo:
    x = todo.pop()
    neighbors = [S(x), 4 * x + 2]
    if x % 3 == 0:
        neighbors.append(4 * x // 3)
    if x % 3 == 2:
        neighbors.append((2 * x - 1) // 3)
    for y in neighbors:
        if y <= height and y not in seen:
            if not y >= original:
                raise RuntimeError('mathematical check failed')
            seen.add(y)
            todo.append(y)
if not len(seen) < height:
    raise RuntimeError('mathematical check failed')
x = 135135
runs = 0
previous_even = True
for i in range(117):
    if x % 2 and previous_even:
        runs += 1
    previous_even = x % 2 == 0
    x = S(x)
y = 84717
for _ in range(3):
    y = S(y)
if not (x == y == 142961 and runs == 28):
    raise RuntimeError('mathematical check failed')
families = []
for q in (12, 60):
    failures = []
    successes = []
    for r in range(1, 81):
        n = q * 8 ** r - 3
        x = n
        for _ in range(r):
            if not x % 8 == 5:
                raise RuntimeError('mathematical check failed')
            x = S(S(x))
        if not x == q * 9 ** r - 3:
            raise RuntimeError('mathematical check failed')
        ans = query(n, x)
        (successes if ans is not None else failures).append(r)
    families.append(dict(q=q, packet_exit_paid=successes, packet_exit_unpaid=failures))
result = dict(comparisons=comparisons, greedy_cycle=[3, 5, 3], original_preserving_spine=spine, closed_component=dict(original=original, height=height, vertices=sorted(seen)), packet_families=families, required_merge=dict(original=135135, forward=117, owner=84717, owner_forward=3, vertex=142961, odd_runs=runs))
print(json.dumps(result, indent=2))
