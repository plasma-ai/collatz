"""Necessary all-clock shadow-reset tests from completed integer orbits.

This is not a convergence oracle: every requested orbit is completed literally
with cycle and length checks. No unknown trajectory receives an I value.
"""
import json
from pathlib import Path


def step(x):
    if x & 1:
        return (3*x+1)//2, -1
    if x % 4 == 0:
        return 3*x//4, 0
    return (x-2)//4, 2


def main():
    max_t = 512
    need = {2**k-1 for k in range(0, 3*max_t+1)}
    need |= {2**k-3 for k in range(2, 3*max_t+1)}
    need |= {3*2**k-3 for k in range(0, 3*max_t+1)}
    cache = {0: 0}
    longest = [0, 0]

    def count(n):
        x = n
        path = []
        seen = set()
        while x not in cache:
            if x in seen or len(path) >= 200000:
                raise RuntimeError(('uncompleted', n, len(path)))
            seen.add(x)
            y, weight = step(x)
            path.append((x, weight))
            x = y
        value = cache[x]
        if len(path) > longest[1]:
            longest[:] = [n, len(path)]
        for x, weight in reversed(path):
            value += weight
            if x in need or x < 100000:
                cache[x] = value
        return value

    aa = {k: count(2**k-1)-k for k in range(0, 3*max_t+1)}
    bb = {k: count(2**k-3)-k for k in range(2, 3*max_t+1)}
    cc = {k: count(3*2**k-3)-k-2 for k in range(0, 3*max_t+1)}
    rows = []
    for t in range(1, max_t+1):
        n = 8**t-3
        target = count(n)-3*t
        A = [k for k,v in aa.items() if k < 3*t and v == target]
        B0 = [k for k,v in bb.items() if k < 3*t and v == target]
        B1 = [k for k,v in cc.items() if 3*2**k < 8**t and v == target]
        if not (A or B0 or B1):
            row = dict(t=t, I=count(n), target=target,
                       A_count=0, B0_count=0, B1_count=0)
            rows.append(row)
            print('excluded', row, flush=True)
    out = dict(max_t=max_t, excluded=rows, completed=len(need),
               longest_uncached_suffix=longest[1], cache_size=len(cache),
               A=aa, B0=bb, B1=cc)
    (Path(__file__).resolve().parents[1] / 'output' / 'terminal.json').write_text(json.dumps(out, indent=2)+'\n')
    print('done', len(rows), len(need), longest[1], flush=True)


if __name__ == '__main__':
    main()
