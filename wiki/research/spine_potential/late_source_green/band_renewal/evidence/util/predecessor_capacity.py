"""Test the positive renewal cone using only shorter backward clocks.

At the top all-odd image Y=2*3^K-1, enumerate every guarded positive
predecessor at each depth ell<K. Compare the largest fresh-band coefficient
with the original band's single source coefficient. If every candidate is
smaller, no convex combination with total cost <=1 can dominate that atom.
All predecessor decisions and counts are exact; the reported ratio is float.
"""
import json
from collections import defaultdict
from fractions import Fraction as F
from pathlib import Path
import sys

OUTPUT = Path(sys.argv[1])
OUTPUT.mkdir(parents=True, exist_ok=True)

q=.25
z=3**q
rows=[]
for K in (1,2,4,8,9,12,16,20,24,28,32):
    Y=2*3**K-1
    level=[(Y,0)]
    original=2.**(-K)*1.5**(q*K)
    best=(F(0),None,None,None)
    for ell in range(K):
        hist=defaultdict(lambda:defaultdict(int))
        for x,o in level:
            hist[x.bit_length()-1][o]+=1
        for J,counts in hist.items():
            # The proof's separation of the odd-count windows: each band
            # receives at most one count of odd steps at a fixed depth.
            if not (len(counts) == 1):
                raise AssertionError('failed: len(counts) == 1')
            o,count=next(iter(counts.items()))
            ratio4=count**4*F(2)**(4*(K-J)+K-ell)*F(3)**(o-K)
            if not (ratio4 <= F(2, 3)):
                raise AssertionError('failed: ratio4 <= F(2, 3)')
            if ratio4>best[0]: best=(ratio4,ell,J,dict(counts))
        nxt=[]
        for x,o in level:
            nxt.append((2*x,o))
            if x%3==2:
                e=(2*x-1)//3
                if not (e > 0 and e % 2 == 1 and ((3 * e + 1) // 2 == x)):
                    raise AssertionError('failed: e > 0 and e % 2 == 1 and ((3 * e + 1) // 2 == x)')
                nxt.append((e,o+1))
        level=nxt
    if not (best[0] == F(1, 24)):
        raise AssertionError('failed: best[0] == F(1, 24)')
    rows.append(dict(K=K,Y=Y,best_ratio=float(best[0])**.25,
                     best_ratio_fourth=str(best[0]),ell=best[1],J=best[2],
                     counts=best[3],depth_K_count=len(level)))
    print(json.dumps(rows[-1]),flush=True)
(OUTPUT / 'predecessor_capacity.json').write_text(json.dumps(rows,indent=2)+'\n')
