"""Search an actual equal-half unit-forcing control, retaining literal cycles.

No absence assertion outside the listed finite (t,R,m,d) cells. Half words
are enumerated fully only when binomial(R-1,t-1) <= 400000.
"""
from pathlib import Path
from collections import defaultdict
from itertools import combinations
from math import comb
import json
import sys

HERE = Path(__file__).resolve().parent
OUT = HERE.parent / "output"
OUT.mkdir(exist_ok=True)
sys.path.insert(0, str(Path(__file__).resolve().parents[7]/'wiki/research/g0_cycles/nonaffine_words/native_traces/evidence/util'))
from arithmetic import carry, literal, need


def root_floor(n, k):
    lo, hi = 0, 2
    while hi**k <= n:
        hi *= 2
    while hi-lo > 1:
        mid = (lo+hi)//2
        if mid**k <= n:
            lo = mid
        else:
            hi = mid
    return lo


def comp(n, k):
    for cuts in combinations(range(1, n), k-1):
        ends = (0,)+cuts+(n,)
        yield tuple(ends[i+1]-ends[i] for i in range(k))


def main():
    cells, witnesses = [], []
    for t in range(3, 9):
        for R in range(t+1, 49):
            size = comb(R-1, t-1)
            if size > 400000:
                continue
            a = 2**R
            floor = root_floor(a, t)
            # If all cycle phases are >=1, the product identity forces
            # m < 2^(R/t) <= m+1 for +1, and m-1 <= root < m for -1.
            for d, m in ((1, floor if floor**t < a else floor-1), (-1, floor+1)):
                if m < 3 or m % 2 == 0:
                    continue
                Dh, E = a-m**t, a+m**t
                if Dh*d <= 0:
                    continue
                bucket = defaultdict(list)
                for u in comp(R, t):
                    c = carry(u, m)
                    bucket[c % E].append((c, u))
                pairs = 0
                for group in bucket.values():
                    for (cu,u), (cv,v) in combinations(group, 2):
                        pairs += 1
                        if (cu+cv) % abs(Dh):
                            continue
                        w = list(u+v)
                        if any(w == w[j:]+w[:j] for j in range(1,len(w)) if len(w)%j == 0):
                            continue
                        xs = literal(w, d, m)
                        need(min(xs) > 0, 'positive unit-forcing control')
                        witnesses.append(dict(m=m,d=d,t=t,R=R,word=w,phases=xs))
                cells.append(dict(t=t,R=R,m=m,d=d,words=size,plus_pairs=pairs))
    return dict(cells=cells,witnesses=witnesses)


if __name__ == '__main__':
    out = main()
    (OUT/'unit_half_controls.json').write_text(json.dumps(out, indent=2)+'\n')
    print('cells',len(out['cells']),'half words',sum(c['words'] for c in out['cells']),
          'witnesses',len(out['witnesses']))
    for w in out['witnesses'][:5]:
        print(w)
